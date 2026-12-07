# Rev P 6502 firmware

The integrated ROM contains a clean-room Woz-style hexadecimal monitor, a board-specific MC68B50 serial BIOS and Microsoft 6502 BASIC v1.1. It boots to the monitor; enter `B` to start BASIC. This is Microsoft BASIC, not Apple-1 Integer BASIC.

## Build and test

Linux / WSL:

```sh
python3 firmware/build_revp.py
python3 firmware/tests/test_bios.py
python3 firmware/package_firmware.py
python3 revP_7805_candidate_ttl5v/scripts/check_decode.py
```

Windows (with Python 3 and cc65 `ca65.exe`/`ld65.exe` on PATH):

```bat
py -3 firmware\build_revp.py
py -3 firmware\tests\test_bios.py
py -3 firmware\package_firmware.py
```

The build is reproducible with the bundled cc65 Linux binaries or a cc65 installation on PATH. Install the Python simulator dependency with `python -m pip install -r firmware/requirements.txt`.

Interactive terminal emulator:

```sh
python3 firmware/sim/run_revp.py
```

## Release files

- ROM: `firmware/build/revp_ms_basic.bin` (exactly 32,768 bytes).
- SHA-256: `firmware/build/revp_ms_basic.sha256`.
- Linker map: `firmware/build/revp.map`.
- Symbol list: `firmware/build/revp.lbl`.
- Human-readable memory map: `firmware/build/memory_map.txt`.
- Build manifest: `firmware/build/build_manifest.txt`.
- Portable source/test package: `firmware/revp_firmware_simulator.zip` (recreate with `python3 firmware/package_firmware.py`).

The first 18 ROM bytes are erased because the I/O decoder overlays those addresses. EEPROM write-enable is controlled by VIA PB7 through a 10 kΩ pull-up interlock. The monitor rejects ordinary ROM deposits; command P launches the SRAM-resident page updater. See the programming guide before using it.

## Monitor commands

- `AAAA` — examine eight bytes starting at the address.
- `AAAA:DD DD ...` — deposit to RAM or memory-mapped I/O.
- `AAAA.R` — run code at an address.
- `B` — enter Microsoft BASIC.
- `?` or `H` — help.

EEPROM addresses `$8012-$FFFF` are read-only and rejected by the monitor's deposit command.

## Documentation

- `docs/HARDWARE_MAP.md` — actual Rev P address map and pin wiring.
- `docs/BIOS_API.md` — BIOS entry points and zero-page allocation.
- `docs/SIMULATOR.md` — py65 CPU and peripheral model.
- `docs/TERMINAL.md` — UART setup and example commands.
- `docs/PROGRAMMING.md` — EEPROM programming and first-boot bench procedure.
- `docs/DATASHEET_AUDIT.md` — datasheet-derived hardware settings.
- `docs/PROVENANCE.md` — Microsoft BASIC licence and clean-room monitor provenance.
- `docs/PROGRESS.md` — dated progress log.

The monitor uses Woz-style hexadecimal examine (eight bytes), deposit and run behaviour, implemented clean-room because the historical Woz listing has no clear reuse licence. The current executable monitor/BASIC console is serial-only. The VIA keypad and MAX7219 are represented and tested in the simulator's register-level model, but keypad and display drivers remain future firmware work. No physical board has been assembled or bench-tested.

## ROM outputs

Run python3 build_revp.py to assemble the ROM, generate the 32 KiB binary at build/revp_ms_basic.bin, and produce an Intel HEX image loaded at EEPROM address $8000 as build/revp_ms_basic_8000.hex. The default serial console is 28,800 baud, 8N1 (460.8 kHz ACIA clock divided by 16).