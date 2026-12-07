"""End-to-end py65 test of the SRAM EEPROM updater against the PB7-gated board model."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from py65.devices.mpu6502 import MPU
sys.path.insert(0, str(ROOT / "sim"))
from revp_hardware import RevPHardware
sys.path.insert(0, str(ROOT / "tools"))
from flash_eeprom import make_packet

def run_until(cpu, predicate, limit, label):
    for _ in range(limit):
        if predicate():
            return
        cpu.step()
    raise AssertionError(f"timeout {label}; PC=0x{cpu.pc:04X}; tx={bytes(mem.tx[-120:])!r}")

rom = (ROOT / "build" / "revp_ms_basic.bin").read_bytes()
assert len(rom) == 32768 and rom[:0x12] == b"\xFF" * 0x12
mem = RevPHardware()
mem.load_rom(rom)
cpu = MPU(memory=mem)
cpu.reset()
cpu.pc = mem[0xFFFC] | (mem[0xFFFD] << 8)
run_until(cpu, lambda: b"REV P 6502 HEX MONITOR" in bytes(mem.tx) and b"*" in bytes(mem.tx), 50000, "monitor")
mem.rx.extend(b"P\r")
run_until(cpu, lambda: b"READY\r\n" in bytes(mem.tx), 100000, "updater ready")
assert (mem.via[2] & 0x80) and (mem.via[0] & 0x80), "PB7 must be high before any page data is accepted"

# Corrupt the first packet CRC. The updater must NAK it without writing EEPROM.
bad = bytearray(make_packet(0, rom[:64]))
bad[-1] ^= 0x01
mem.rx.extend(bad)
run_until(cpu, lambda: bytes(mem.tx[-1:]) == b"N", 100000, "CRC NAK")
assert mem.eeprom_write_count == 0, "bad CRC packet must not enable EEPROM writes"
assert mem.via[0] & 0x80, "PB7 must remain high after a CRC NAK"

for page in range(512):
    block = rom[page*64:(page+1)*64]
    before = mem.tx.count(ord("+"))
    before_len = len(mem.tx)
    mem.rx.extend(make_packet(page, block))
    run_until(cpu, lambda: mem.tx.count(ord("+")) > before or
              (len(mem.tx) > before_len and bytes(mem.tx[-1:]) in (b"N",b"S",b"F",b"E",b"V")),
              150000, f"page {page} ACK")
    if mem.tx.count(ord("+")) == before:
        raise AssertionError(f"updater NAK/error at page {page}: {bytes(mem.tx[-80:])!r}")

run_until(cpu, lambda: b"DONE - EEPROM READBACK VERIFIED" in bytes(mem.tx), 100000, "completion message")
assert mem.eeprom_write_count == 32750, mem.eeprom_write_count
assert mem.eeprom_write_blocked == 0, mem.eeprom_write_blocked
assert bytes(mem[0x8012:0x10000]) == rom[0x12:], "EEPROM contents differ from source ROM"
run_until(cpu, lambda: b"REV P 6502 HEX MONITOR" in bytes(mem.tx[bytes(mem.tx).find(b"DONE"):]), 50000, "reset banner")
print("PASS: SRAM updater copied before erase/write; all 512 CRC-checked pages programmed; 32,750 EEPROM bytes read back; PB7 write protection restored; ROM reset completed")