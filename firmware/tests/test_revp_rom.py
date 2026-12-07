"""py65 regression tests for the integrated Rev P ROM image."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from py65.devices.mpu6502 import MPU

sys.path.insert(0, str(ROOT / "sim"))
from revp_hardware import RevPHardware


def run_steps(cpu, steps):
    for _ in range(steps):
        cpu.step()


def run_until(cpu, predicate, limit=1_500_000, label="condition"):
    for _ in range(limit):
        if predicate():
            return
        cpu.step()
    raise AssertionError(f"timed out waiting for {label}; last output={bytes(mem.tx[-300:])!r}")


def send_line(cpu, mem, line, prompt_count_before, prompt_byte=b"*"):
    mem.rx.extend(line.encode("ascii") + b"\r")
    run_until(cpu, lambda: mem.tx.count(prompt_byte[0]) > prompt_count_before,
              limit=300_000, label=f"monitor prompt after {line!r}")

rom_path = ROOT / "build" / "revp_ms_basic.bin"
rom = rom_path.read_bytes()
assert len(rom) == 32768
assert rom[:0x12] == b"\xFF" * 0x12, "I/O overlay bytes must remain erased"
assert int.from_bytes(rom[0x7FFC:0x7FFE], "little") == 0xF000

mem = RevPHardware()
mem.load_rom(rom)
cpu = MPU(memory=mem)
cpu.reset()
cpu.pc = mem[0xFFFC] | (mem[0xFFFD] << 8)

# Reset, ACIA setup, banner and monitor prompt.
run_until(cpu, lambda: b"REV P 6502 HEX MONITOR" in bytes(mem.tx) and mem.tx.count(ord('*')) >= 1,
          limit=30_000, label="monitor banner/prompt")
assert mem.control_writes[:2] == [0x03, 0x15], mem.control_writes
assert mem.control == 0x15

# Woz-style deposit and examine commands.
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "2000:AA 55", p)
assert mem[0x2000] == 0xAA and mem[0x2001] == 0x55
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "2000", p)
assert b"2000: AA 55 00 00 00 00 00 00" in bytes(mem.tx), bytes(mem.tx[-160:])

# Woz-style run command: write a tiny RAM program that returns to the monitor.
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "2000:A9 42 8D 00 21 4C 00 A0", p)
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "2000.R", p)
assert mem[0x2100] == 0x42, f"monitor R command did not execute RAM code: {mem[0x2100]:02X}"

# Last SRAM byte is writable; ordinary monitor deposits cannot reach EEPROM, and PB7 defaults to write-inhibit.
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "7FFF:5A", p)
assert mem[0x7FFF] == 0x5A
rom_c000 = mem[0xC000]
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "C000:00", p)
assert b"ROM" in bytes(mem.tx[-100:]) and mem[0xC000] == rom_c000
# Even machine code that writes into the EEPROM window cannot alter the ROM.
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "2000:A9 00 8D 00 C0 4C 00 A0", p)
p = mem.tx.count(ord('*'))
send_line(cpu, mem, "2000.R", p)
assert mem[0xC000] == rom_c000

# Enter Microsoft BASIC. It probes RAM up to (but not including) $8000.
p = mem.tx.count(ord('*'))
mem.rx.extend(b"B\r")
run_until(cpu, lambda: b"MICROSOFT BASIC 6502 V1.1" in bytes(mem.tx) and b"READY" in bytes(mem.tx),
          limit=1_200_000, label="Microsoft BASIC startup")
assert mem[0x33] == 0x00 and mem[0x34] == 0x80, "BASIC RAM probe must stop at $8000"

# Direct expression and string output.
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"PRINT 1+2\r")
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=300_000, label="direct PRINT expression")
assert b"3" in bytes(mem.tx[-160:]), bytes(mem.tx[-160:])

ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"PRINT 1.5+2.25\r")
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=300_000, label="floating-point arithmetic")
assert b"3.75" in bytes(mem.tx[-180:]), bytes(mem.tx[-180:])

ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b'A$="OK":PRINT A$\r')
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=300_000, label="string variable/PRINT")
assert b"OK" in bytes(mem.tx[-200:]), bytes(mem.tx[-200:])

ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b'IF 2>1 THEN PRINT "IFOK"\r')
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=350_000, label="IF/THEN control flow")
assert b"IFOK" in bytes(mem.tx[-200:]), bytes(mem.tx[-200:])

# Program storage, variables and FOR/NEXT control flow. Numbered lines are
# stored silently and BASIC immediately returns to its input loop; RUN is the
# direct command that returns to the READY prompt.
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"10 FOR I=1 TO 3\r20 PRINT I\r30 NEXT I\rRUN\r")
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=1_000_000, label="BASIC program storage and FOR/NEXT RUN")
out = bytes(mem.tx[-500:])
assert b"1" in out and b"2" in out and b"3" in out, out

# INPUT is a program statement (direct-mode INPUT is intentionally rejected).
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"NEW\r")
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=250_000, label="NEW before INPUT program")
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"10 INPUT A\r20 PRINT A\rRUN\r42\r")
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=800_000, label="BASIC INPUT statement in stored program")
assert b"42" in bytes(mem.tx[-240:]), bytes(mem.tx[-240:])

# GET reads one character through the BIOS compatibility entry at $FFE4.
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"NEW\r")
run_until(cpu, lambda: bytes(mem.tx).count(b"READY") > ready_count,
          limit=250_000, label="NEW before GET program")
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"10 GET A$\r20 PRINT A$\rRUN\rQ")
run_until(cpu, lambda: b"Q" in bytes(mem.tx) and bytes(mem.tx).count(b"READY") > ready_count,
          limit=900_000, label="BASIC GET serial character")

# Ctrl-C is consumed by the BIOS and routed into Microsoft's native BREAK path.
ready_count = bytes(mem.tx).count(b"READY")
mem.rx.extend(b"LIST\r\x03")
run_until(cpu, lambda: b"BREAK" in bytes(mem.tx) and bytes(mem.tx).count(b"READY") > ready_count,
          limit=500_000, label="BASIC Ctrl-C break path")

print("PASS: ROM map/vectors and write protection; ACIA $03/$15 init; Woz-style examine/deposit/run; BASIC PRINT, arithmetic, strings, IF/THEN, stored programs, FOR/NEXT, INPUT, GET and Ctrl-C BREAK")