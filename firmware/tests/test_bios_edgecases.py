"""Focused BIOS edge tests using a deterministic MC68B50 model."""
from pathlib import Path
from py65.devices.mpu6502 import MPU

ROOT = Path(__file__).resolve().parents[1]
ROM = (ROOT / "build" / "revp_ms_basic.bin").read_bytes()

class ACIA_Memory(list):
    def __init__(self, tx_ready=True, rx=(), rx_errors=()):
        super().__init__([0] * 65536)
        self.tx_ready = tx_ready
        self.rx = list(rx)
        self.rx_errors = list(rx_errors) or [0] * len(self.rx)
        self.tx = []
        self.control_writes = []

    def __getitem__(self, addr):
        if isinstance(addr, slice):
            return super().__getitem__(addr)
        if addr == 0x8010:
            return (0x02 if self.tx_ready else 0) | (0x01 | self.rx_errors[0] if self.rx else 0)
        if addr == 0x8011:
            if not self.rx:
                return 0
            self.rx_errors.pop(0)
            return self.rx.pop(0)
        return super().__getitem__(addr)

    def __setitem__(self, addr, value):
        if isinstance(addr, slice):
            return super().__setitem__(addr, value)
        value &= 0xFF
        if addr == 0x8010:
            self.control_writes.append(value)
        elif addr == 0x8011:
            self.tx.append(value)
        else:
            super().__setitem__(addr, value)


def cpu_for(mem, code):
    mem[0x8000:0x10000] = ROM
    mem[0x0200:0x0200 + len(code)] = code
    cpu = MPU(memory=mem)
    cpu.sp = 0xFF
    cpu.pc = 0x0200
    return cpu


def run_to(cpu, stop_pc=0x0210, limit=10000):
    for _ in range(limit):
        if cpu.pc == stop_pc:
            return
        cpu.step()
    raise AssertionError(f"CPU did not reach ${stop_pc:04X}; PC=${cpu.pc:04X}")

# TX timeout: TDRE never appears; BIOS returns carry set and records error 1.
mem = ACIA_Memory(tx_ready=False)
code = bytes([0xA9,0x41, 0x20,0x20,0xF0, 0x08,0x68, 0x8D,0xF0,0x02, 0x4C,0x10,0x02])
cpu = cpu_for(mem, code)
run_to(cpu)
assert mem[0x9A] == 1, mem[0x9A]
assert mem[0x02F0] & 0x01, f"TX timeout must return carry set: {mem[0x02F0]:02X}"
assert not mem.tx, mem.tx

# BIOS_PUTS stops on the first TX timeout and returns carry set.
mem = ACIA_Memory(tx_ready=False)
mem[0x0300:0x0304] = b"ABC\x00"
code = bytes([0xA9,0x00, 0x85,0x90, 0xA9,0x03, 0x85,0x91,
              0x20,0x20,0xF1, 0x08,0x68, 0x8D,0xF0,0x02, 0x4C,0x10,0x02])
cpu = cpu_for(mem, code)
run_to(cpu)
assert mem[0x02F0] & 0x01, "BIOS_PUTS timeout must return carry set"
assert mem[0x9A] == 1 and not mem.tx, "BIOS_PUTS must preserve timeout status and stop after first character"

# Nonblocking receive: no RDRF returns carry set.
mem = ACIA_Memory()
code = bytes([0x20,0xA0,0xF0, 0x08,0x68, 0x8D,0xF0,0x02, 0x4C,0x10,0x02])
cpu = cpu_for(mem, code)
run_to(cpu)
assert mem[0x02F0] & 0x01, f"empty TRY_GETC must set carry: {mem[0x02F0]:02X}"

# Blocking receive discards each MC68B50 error class and returns the next valid byte.
code = bytes([0x20,0x60,0xF0, 0x8D,0xF1,0x02, 0x4C,0x10,0x02])
for error in (0x10, 0x20, 0x40, 0x70):  # FE, OVRN, PE, and all three together
    mem = ACIA_Memory(rx=[0x11,0x42], rx_errors=[error,0x00])
    cpu = cpu_for(mem, code)
    run_to(cpu)
    assert mem[0x02F1] == 0x42, f"bad RX error ${error:02X} was not discarded: {mem[0x02F1]:02X}"
    assert not mem.rx
    assert mem[0x9A] == 0, "successful receive after an error should clear BIOS_ERROR"

# Nonblocking receive discards a bad byte and reports carry set/error 2.
mem = ACIA_Memory(rx=[0x33], rx_errors=[0x20])
code = bytes([0x20,0xA0,0xF0, 0x08,0x68, 0x8D,0xF0,0x02, 0x4C,0x10,0x02])
cpu = cpu_for(mem, code)
run_to(cpu)
assert mem[0x02F0] & 0x01, "bad nonblocking RX should set carry"
assert mem[0x9A] == 2 and not mem.rx, "bad nonblocking RX should set BIOS_ERROR and consume the byte"

# Break polling must push back ordinary characters for the next GETC.
mem = ACIA_Memory(rx=[0x41])
code = bytes([0xA9,0x55, 0xA2,0x66, 0xA0,0x77, 0x20,0xE2,0xF0,
               0x8D,0xF3,0x02, 0x8E,0xF1,0x02, 0x8C,0xF2,0x02,
               0x08,0x68,0x8D,0xF0,0x02, 0x20,0x60,0xF0,
               0x8D,0xF4,0x02, 0x4C,0x10,0x02])
cpu = cpu_for(mem, code)
run_to(cpu)
assert (mem[0x02F0] & 0x01) == 0, "ordinary character should not signal break"
assert mem[0x02F1] == 0x66 and mem[0x02F2] == 0x77 and mem[0x02F3] == 0x55, "BIOS_CHECK_BREAK must preserve A/X/Y"
assert mem[0x02F4] == 0x41, f"break poll lost input byte: {mem[0x02F4]:02X}"

# Ctrl-C is consumed and reported as a break.
mem = ACIA_Memory(rx=[0x03])
code = bytes([0x20,0xE2,0xF0, 0x08,0x68,0x8D,0xF0,0x02, 0x4C,0x10,0x02])
cpu = cpu_for(mem, code)
run_to(cpu)
assert mem[0x02F0] & 0x01, "Ctrl-C should signal break"
assert not mem.rx

print("PASS: BIOS TX timeout, nonblocking empty RX, FE/OVRN/PE discard, ordinary-byte pushback and Ctrl-C break")