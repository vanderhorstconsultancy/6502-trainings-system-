from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from flash_eeprom import crc16_ccitt_false, make_packet

assert crc16_ccitt_false(b"123456789") == 0x29B1
page = bytes(range(64))
packet = make_packet(0x0123, page)
assert packet[:2] == b"\x01\x23"
assert packet[2:66] == page
assert int.from_bytes(packet[66:], "big") == crc16_ccitt_false(packet[:66])
for bad_page in (-1, 512):
    try:
        make_packet(bad_page, page)
    except ValueError:
        pass
    else:
        raise AssertionError(f"accepted invalid page {bad_page}")
print("PASS: CRC-16/CCITT-FALSE known vector, page framing, and bounds")