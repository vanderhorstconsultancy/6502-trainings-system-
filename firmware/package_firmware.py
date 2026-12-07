#!/usr/bin/env python3
"""Create the portable Rev P firmware source/build/test package."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "revp_firmware_simulator.zip"
FILES = [
    "README.md", "build.py", "build_revp.py", "build_rom.py", "build_rom.sh", "package_firmware.py",
    "build_rom.bat", "prepare_msbasic.py", "revp.cfg", "requirements.txt",
    "src/bios.s", "src/monitor.s", "src/basic_stubs.s", "src/msbasic_revp.s", "src/eeprom_updater.s",
    "sim/revp_hardware.py", "sim/run_revp.py",
    "tests/test_bios.py", "tests/test_bios_edgecases.py", "tests/test_io_peripherals.py", "tests/test_revp_rom.py",
    "tests/test_eeprom_updater.py", "tests/test_flash_protocol.py",
    "docs/BIOS_API.md", "docs/DATASHEET_AUDIT.md", "docs/HARDWARE_MAP.md",
    "docs/PROGRESS.md", "docs/PROVENANCE.md", "docs/PROGRAMMING.md",
    "docs/SIMULATOR.md", "docs/TERMINAL.md",
    "tools/package_rom.py", "tools/bin_to_ihex.py", "tools/verify_ihex.py", "tools/flash_eeprom.py", "tools/build_cc65.sh", "tools/cc65/LICENSE",
    "tools/cc65/bin/ca65", "tools/cc65/bin/ld65",
    "third_party/BASIC-M6502/m6502.asm", "third_party/BASIC-M6502/LICENSE",
    "third_party/BASIC-M6502/README.md",
    "third_party/BASIC-M6502-CC65/m6502-min.s", "third_party/BASIC-M6502-CC65/LICENSE",
    "third_party/BASIC-M6502-CC65/README.md",
    "build/basic_stubs.lst", "build/bios.lst", "build/monitor.lst", "build/eeprom_updater.lst", "build/msbasic.lst",
    "build/revp.map", "build/revp.lbl", "build/revp.dbg", "build/memory_map.txt",
    "build/build_manifest.txt", "build/revp_rom_payload.bin", "build/revp_ms_basic.bin",
    "build/revp_ms_basic.sha256", "build/revp_ms_basic_8000.hex",
    "archive/monitor_pre_8byte_examine_20261202.s", "archive/bios_pre_puts_timeout_20261202.s",
]
missing = [name for name in FILES if not (ROOT / name).is_file()]
if missing:
    raise SystemExit("Missing package files:\n" + "\n".join(missing))
with ZipFile(OUT, "w", ZIP_DEFLATED, compresslevel=9) as z:
    for name in FILES:
        z.write(ROOT / name, arcname=name)
print(f"Wrote {OUT} with {len(FILES)} files ({OUT.stat().st_size:,} bytes)")