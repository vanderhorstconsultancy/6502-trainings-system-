#!/usr/bin/env python3
from pathlib import Path
import hashlib, re

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
payload_path = BUILD / "revp_rom_payload.bin"
rom_path = BUILD / "revp_ms_basic.bin"
payload = payload_path.read_bytes()
assert len(payload) == 0x7FEE, f"expected 32,750 visible ROM bytes, got {len(payload)}"
rom = bytes([0xFF]) * 0x12 + payload
assert len(rom) == 0x8000
assert rom[:0x12] == bytes([0xFF]) * 0x12

# Absolute vector addresses from the linked image.
vec = [int.from_bytes(rom[o:o+2], "little") for o in (0x7FFA, 0x7FFC, 0x7FFE)]
assert vec[1] == 0xF000, f"RESET vector wrong: ${vec[1]:04X}"
assert vec[0] >= 0xF000 and vec[2] >= 0xF000
rom_path.write_bytes(rom)

map_text = (BUILD / "revp.map").read_text()
labels = (BUILD / "revp.lbl").read_text()
key = {}
for line in labels.splitlines():
    m = re.match(r"al\s+([0-9A-Fa-f]{6})\s+\.([A-Za-z_][A-Za-z0-9_]*)", line)
    if m:
        key[m.group(2)] = int(m.group(1), 16)

def segment(name):
    for line in map_text.splitlines():
        fields = line.split()
        if len(fields) >= 4 and fields[0] == name and re.fullmatch(r"[0-9A-Fa-f]{6}", fields[1]) and re.fullmatch(r"[0-9A-Fa-f]{6}", fields[2]):
            return int(fields[1], 16), int(fields[2], 16)
    raise SystemExit(f"Missing linked segment {name} in revp.map")

mon_start, mon_end = segment("MONITOR")
basic_start, basic_end = segment("CODE")
bios_init = segment("BIOS_INIT")
bios_putc = segment("BIOS_PUTC")
bios_getc = segment("BIOS_GETC")
bios_try = segment("BIOS_TRY_GETC")
bios_break = segment("BIOS_CHECK_BREAK")
bios_misc = segment("BIOS_MISC")
eeprom_bootstrap = segment("EEPROM_BOOTSTRAP")
basic_stubs = segment("BASIC_STUBS")
vectors = segment("VECTORS")
updater_load = key.get("__EEPROM_UPDATER_LOAD__")
updater_run = key.get("__EEPROM_UPDATER_RUN__")
updater_size = key.get("__EEPROM_UPDATER_SIZE__")
if None in (updater_load, updater_run, updater_size):
    raise SystemExit("EEPROM updater load/run/size symbols are missing")
updater_load_end = updater_load + updater_size - 1
updater_run_end = updater_run + updater_size - 1
init_addr = key.get("INIT")
if init_addr is None or not (basic_start <= init_addr <= basic_end):
    raise SystemExit("Microsoft BASIC INIT symbol is missing or outside CODE")

mem = [
    "Rev P ROM layout — Microsoft BASIC 6502 v1.1 + serial BIOS + clean-room Woz-style monitor",
    "",
    "CPU: Rockwell R65C02P3 at nominal 1.000 MHz; MC68B50 ACIA at 28,800 baud, 8N1.",
    "ACIA control sequence: $03 master reset, then $15 (async /16, 8 data bits, no parity, 1 stop, IRQs disabled).",
    "ROM image: 32,768 bytes; first $12 bytes are $FF because I/O overlays $8000-$8011.",
    "Visible EEPROM: $8012-$FFFF = 32,750 bytes; U3 /WE is controlled by VIA PB7 through EEPROM_WE_N and pulled high by R11.",
    "",
    "SRAM and zero page:",
    "  $0000-$008B  Microsoft BASIC zero-page workspace (140 bytes)",
    "  $008C-$008F  spare zero page",
    "  $0090-$0091  BIOS_PUTS string pointer",
    "  $0092-$0094  spare zero page",
    "  $0095        BIOS break flag",
    "  $0096        Microsoft BASIC CQSTAT reservation (unused by this build)",
    "  $0097-$0099  spare zero page",
    "  $009A        BIOS error (0=none, 1=TX timeout, 2=RX FE/OVRN/PE)",
    "  $009B        BIOS one-byte receive pushback flag",
    "  $009C        BIOS pushback character",
    "  $009D        BIOS I/O scratch / preserved accumulator",
    "  $009E-$009F  spare zero page",
    "  $00A0-$00A8  monitor parser workspace",
    "  $00B0-$00C7  SRAM updater bootstrap/CRC/page-pointer scratch (used only during monitor P command)",
    "  $0100-$01FF  hardware stack; BASIC sets SP=$FB at INIT",
    "  $0200-$02FF  BASIC input buffer at $0200",
    "  $0300-$033F  monitor command line buffer",
    "  $0400-$3FFF  BASIC program, variables, arrays and string heap",
    f"  ${updater_run:04X}-${updater_run_end:04X}  SRAM-resident EEPROM page updater, copied from ROM at entry",
    "  $4F00-$4F3F  64-byte page buffer for the serial updater",
    "  $4F40-$7FFF  remaining BASIC program/variable/heap RAM; BASIC RAM probe stops at $8000",
    "",
    "Memory-mapped I/O (EEPROM hidden at these addresses):",
    "  $8000-$800F  W65C22 VIA",
    "  $8010        MC68B50 status/control (read status, write control)",
    "  $8011        MC68B50 RX/TX data",
    "",
    "EEPROM code and reserved regions:",
    "  $8012-$9FFF  reserved / erased fill",
    f"  ${mon_start:04X}-${mon_end:04X}  clean-room Woz-style monitor",
    f"  ${mon_end+1:04X}-$BFFF  reserved / erased fill",
    f"  ${basic_start:04X}-${basic_end:04X}  Microsoft BASIC 6502 v1.1 code and tables",
    f"  ${basic_end+1:04X}-$EFFF  reserved / erased fill",
    f"  ${bios_init[0]:04X}-${bios_init[1]:04X}  reset and ACIA initialisation",
    f"  ${bios_putc[0]:04X}-${bios_putc[1]:04X}  BIOS_PUTC (also BASIC OUTCH vector)",
    f"  ${bios_getc[0]:04X}-${bios_getc[1]:04X}  BIOS_GETC (also BASIC CQINCH vector)",
    f"  ${bios_try[0]:04X}-${bios_try[1]:04X}  BIOS_TRY_GETC",
    f"  ${bios_break[0]:04X}-${bios_break[1]:04X}  BIOS_CHECK_BREAK (also BASIC ISCNTC vector)",
    f"  ${bios_misc[0]:04X}-${bios_misc[1]:04X}  BIOS_PUTS, BIOS_STATUS, NMI/IRQ RTI stubs",
    f"  ${eeprom_bootstrap[0]:04X}-${eeprom_bootstrap[1]:04X}  EEPROM updater copy-to-SRAM bootstrap (monitor P command)",
    f"  ${updater_load:04X}-${updater_load_end:04X}  EEPROM updater image; copied to ${updater_run:04X}",
    f"  ${basic_stubs[0]:04X}-${basic_stubs[1]:04X}  BASIC GET serial input and CLOSE ALL no-op",
    f"  ${vectors[0]:04X}-${vectors[1]:04X}  NMI, RESET, IRQ vectors",
    f"",
    f"Microsoft BASIC cold-start INIT entry: ${init_addr:04X}; monitor command B jumps through the linked INIT symbol.",
    "EEPROM /WE is pulled high by R11 and controlled by VIA PB7; monitor rejects ordinary deposits at $8012 and above.",
    "Monitor command P copies the updater from ROM to SRAM before programming. It receives 512 CRC-16 page packets, writes the AT28C256 in 64-byte pages, polls DQ7 and reads every writable byte back.",
    "",
    "Linker map:",
    map_text,
    "Key linked symbols:",
]
for name, addr in key.items():
    mem.append(f"  {name:<18} ${addr:04X}")
(BUILD / "memory_map.txt").write_text("\n".join(mem) + "\n")

sha = hashlib.sha256(rom).hexdigest()
manifest = [
    "Rev P firmware image",
    "Image: revp_ms_basic.bin",
    f"Size: {len(rom)} bytes",
    f"SHA256: {sha}",
    f"NMI vector: ${vec[0]:04X}",
    f"RESET vector: ${vec[1]:04X}",
    f"IRQ vector: ${vec[2]:04X}",
    "BASIC: Microsoft BASIC for 6502 Microprocessor, Version 1.1",
    "BASIC source: Microsoft/BASIC-M6502 (MIT License), adapted for Rev P serial BIOS",
    "Monitor: clean-room Woz-style command implementation; not copied Woz Monitor source",
    "BIOS: original Rev P MC68B50 polling implementation",
]
(BUILD / "build_manifest.txt").write_text("\n".join(manifest) + "\n")
(BUILD / "revp_ms_basic.sha256").write_text(f"{sha}  revp_ms_basic.bin\n")
print(f"Built {rom_path} ({len(rom)} bytes)")
print(f"SHA256: {sha}")
print("Vectors: " + ", ".join(f"${v:04X}" for v in vec))