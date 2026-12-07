#!/usr/bin/env python3
"""Verify the Intel HEX ROM image decodes byte-for-byte to the 32 KiB BIN."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
memory = {}
upper = 0
for line_no, line in enumerate((BUILD / "revp_ms_basic_8000.hex").read_text(encoding="ascii").splitlines(), 1):
    if not line.startswith(":"):
        raise SystemExit(f"Invalid Intel HEX record at line {line_no}")
    record = bytes.fromhex(line[1:])
    count, ah, al, kind = record[:4]
    payload = record[4:4+count]
    if len(record) != count + 5 or (sum(record) & 0xFF):
        raise SystemExit(f"Length/checksum error at line {line_no}")
    address = (ah << 8) | al
    if kind == 0:
        for i, value in enumerate(payload):
            memory[upper + address + i] = value
    elif kind == 4:
        upper = ((payload[0] << 8) | payload[1]) << 16
    elif kind == 1:
        break
bin_image = (BUILD / "revp_ms_basic.bin").read_bytes()
if len(memory) != 32768:
    raise SystemExit(f"Expected 32768 data bytes, got {len(memory)}")
decoded = bytes(memory[a] for a in range(0x8000, 0x10000))
if decoded != bin_image:
    raise SystemExit("Intel HEX does not match the ROM binary")
print("PASS: Intel HEX checksums and 32 KiB image match byte-for-byte at $8000-$FFFF")