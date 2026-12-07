#!/usr/bin/env python3
"""Convert the 32 KiB Rev P ROM image to Intel HEX at EEPROM address $8000."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
source = BUILD / "revp_ms_basic.bin"
target = BUILD / "revp_ms_basic_8000.hex"
data = source.read_bytes()
if len(data) != 0x8000:
    raise SystemExit(f"Expected 32768-byte ROM, got {len(data)}")

def record(address, kind, payload):
    body = bytes([len(payload), (address >> 8) & 0xFF, address & 0xFF, kind]) + payload
    checksum = (-sum(body)) & 0xFF
    return ":" + body.hex().upper() + f"{checksum:02X}"

lines=[]
for offset in range(0, len(data), 16):
    lines.append(record(0x8000 + offset, 0, data[offset:offset+16]))
lines.append(record(0, 1, b""))
target.write_text("\n".join(lines) + "\n", encoding="ascii")
print(f"Wrote {target} ({target.stat().st_size} bytes, load address $8000)")