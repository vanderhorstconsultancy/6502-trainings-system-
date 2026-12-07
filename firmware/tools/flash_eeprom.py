#!/usr/bin/env python3
"""Send a 32 KiB Rev P ROM image to the SRAM-resident AT28C256 updater.

Usage:
  python3 flash_eeprom.py --port /dev/ttyUSB0 revp_ms_basic.bin
  python3 flash_eeprom.py --port COM5 revp_ms_basic.bin

Before running: connect a 5 V TTL USB-UART adapter to J3 (GND/TX/RX),
set 28,800 baud, 8N1, and reset the board to its monitor prompt. This script
sends P automatically, then sends 512 page packets and waits for readback ACKs.
"""
from __future__ import annotations
import argparse
import sys
import time
from pathlib import Path

PAGE_SIZE = 64
IMAGE_SIZE = 32768
PAGE_COUNT = IMAGE_SIZE // PAGE_SIZE
BAUD = 28800


def crc16_ccitt_false(data: bytes) -> int:
    crc = 0xFFFF
    for value in data:
        crc ^= value << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def make_packet(page: int, data: bytes) -> bytes:
    if not 0 <= page < PAGE_COUNT:
        raise ValueError("page must be 0..511")
    if len(data) != PAGE_SIZE:
        raise ValueError("each page must contain exactly 64 bytes")
    header = page.to_bytes(2, "big")
    body = header + data
    return body + crc16_ccitt_false(body).to_bytes(2, "big")


def read_token(port, token: bytes, timeout: float) -> bytes:
    deadline = time.monotonic() + timeout
    received = bytearray()
    while token not in received:
        if time.monotonic() >= deadline:
            raise TimeoutError(f"timed out waiting for {token!r}; received {bytes(received[-100:])!r}")
        chunk = port.read(1)
        if chunk:
            received += chunk
    return bytes(received)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", required=True, help="USB-TTL serial port, e.g. /dev/ttyUSB0 or COM5")
    parser.add_argument("--baud", type=int, default=BAUD)
    parser.add_argument("--timeout", type=float, default=10.0, help="per-page acknowledgement timeout")
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("image", type=Path, help="exact 32768-byte ROM binary")
    args = parser.parse_args()

    image = args.image.read_bytes()
    if len(image) != IMAGE_SIZE:
        parser.error(f"ROM must be exactly {IMAGE_SIZE} bytes, got {len(image)}")
    if image[:0x12] != b"\xFF" * 0x12:
        parser.error("ROM bytes $8000-$8011 must be $FF because the board overlays these addresses with I/O")
    if args.baud != BAUD:
        parser.error(f"Rev P updater currently requires {BAUD} baud (8N1)")

    try:
        import serial
    except ImportError:
        print("Missing pyserial. Install it with: python3 -m pip install pyserial", file=sys.stderr)
        return 2

    try:
        with serial.Serial(args.port, args.baud, timeout=0.25, write_timeout=args.timeout) as port:
            print("Waiting for the monitor prompt, then starting the EEPROM updater.")
            read_token(port, b"*", 120.0)
            port.write(b"P\r")
            port.flush()
            read_token(port, b"READY\r\n", 10.0)
            print("Updater ready; sending 512 CRC-protected pages.")
            for page in range(PAGE_COUNT):
                packet = make_packet(page, image[page * PAGE_SIZE:(page + 1) * PAGE_SIZE])
                for attempt in range(args.retries + 1):
                    port.write(packet)
                    port.flush()
                    reply = port.read(1)
                    if reply == b"+":
                        print(f"Page {page:03d}/511 verified")
                        break
                    if reply == b"N" and attempt < args.retries:
                        print(f"Page {page:03d}: CRC NAK; retry {attempt + 1}/{args.retries}")
                        continue
                    if reply:
                        raise RuntimeError(f"updater returned {reply!r} at page {page}; stop and inspect the board")
                    raise TimeoutError(f"no acknowledgement for page {page}; stop and inspect the board")
            read_token(port, b"DONE", 30.0)
            print("SUCCESS: all pages programmed and read back; board is resetting.")
            return 0
    except Exception as exc:
        print(f"EEPROM update failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())