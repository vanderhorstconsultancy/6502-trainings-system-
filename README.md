# 6502 Hexadecimal Trainer — Rev P engineering backup

This repository is the versioned engineering backup for the integrated 6502 trainer. Current source, the latest ROM binary and Intel HEX, manufacturing notes, procurement CSVs and verification status are stored directly in this repository. The complete assembled engineering ZIP is also generated in the project workspace; its SHA-256 is recorded in `documentation/SHA256SUMS_2026-12-07.txt`.

## Current design baseline
- Single integrated 240 × 200 mm, two-layer through-hole PCB.
- Owner-supplied 1.000 MHz oscillator drives the 6502 clock directly; no divide-by-two stage.
- Separate 1.8432 MHz oscillator divided by four for the 460.8 kHz ACIA clock.
- Eight 0.56-inch displays driven by MAX7219; 4 × 5 mechanical keypad.
- 9 V DC input, fuse, TVS, series reverse-polarity diode and L7805 regulator; optional protected 5 V TTL input selected separately.
- EEPROM `/WE` is controlled by VIA PB7 with a 10 kΩ pull-up interlock.
- ASA two-piece enclosure; 36/36 mechanical checks pass; Aavid 523002B00000G 13.6 °C/W heatsink envelope is included.

## Firmware
The BIOS, monitor, Microsoft BASIC build, SRAM-resident EEPROM updater and host serial flasher are included. The latest 32 KiB ROM SHA-256 is `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`. Six firmware regression tests and Intel HEX verification pass. The updater has been tested in simulation, not on a physical EEPROM.

## Manufacturing and procurement
- Current Gerber/drill package: `release/01_manufacturing/board-fab.zip`.
- Current schematic, PCB, BOM, inventory checklist, supplier lists and workbook are in `release/`.
- Enclosure STEP, STL and 3MF files are in `release/03_enclosure/`.

## Release status — prototype only
The board is **not approved for manufacture or production ordering**. The +5 V PDN peak at the MAX7219 remains above the target (2.52 Ω at 100 MHz vs 1.64 Ω). The thermal solver still flags the board under U10 at 111 °C under its 50 °C still-air assumptions. Physical first-article checks are still required for CPU/ACIA clocks, UART, keypad, display, EEPROM page-write timing and readback, 5 V ripple and regulator/case temperatures. Review the dated status and audit before ordering.