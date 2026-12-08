# 6502 Hexadecimal Trainer — Rev P engineering backup

Versioned engineering backup for the integrated 6502 trainer. This repository now contains the current firmware source and ROM, procurement CSVs, status/audit notes, plus the current manufacturing, KiCad and enclosure files in compressed multipart form.

## Current design baseline
- Single integrated 240 × 200 mm, two-layer through-hole PCB.
- Owner-supplied 1.000 MHz oscillator drives the 6502 clock directly; no divide-by-two stage.
- Separate 1.8432 MHz oscillator divided by four for the 460.8 kHz ACIA clock.
- Eight 0.56-inch displays driven by MAX7219; 4 × 5 mechanical keypad.
- Regulated 8 V DC input preferred (9 V fallback only after headroom/thermal review), fuse, TVS, series reverse-polarity diode and L7805 regulator; optional protected 5 V TTL input selected separately. J1 requires a 5.5 mm OD / 2.0 mm ID centre-positive plug; do not assume a 2.1 mm plug fits.
- EEPROM `/WE` is controlled by VIA PB7 with a 10 kΩ pull-up interlock.
- ASA two-piece enclosure; 36/36 mechanical checks pass; Aavid 523002B00000G 13.6 °C/W heatsink envelope is included.

## Where the current files are
- `firmware/`: BIOS, monitor, Microsoft BASIC, SRAM EEPROM updater, host serial flasher, regression tests, current 32 KiB ROM binary and Intel HEX.
- `hardware/kicad/source/`: compressed current KiCad PCB, schematic and DESIGN note; see its README and reassembly script.
- `manufacturing/`: current Gerber/drill ZIP split into 44 parts; see README and reassembly script.
- `enclosure/`: current ASA base/top STL and STEP models in compressed parts; see README and reassembly script.
- `purchasing/`: current PCB BOM, inventory checklist and supplier order CSVs.
- `documentation/`: current status, release manifest and SHA-256 register.

## Firmware verification
The latest 32 KiB ROM SHA-256 is `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`. Six firmware regression tests and Intel HEX verification pass. The SRAM updater has been tested in simulation: 512 CRC-checked pages, all 32,750 writable EEPROM bytes read back, PB7 write protection restored. Physical EEPROM timing is not yet verified.

## Release status — prototype only
The board is **not approved for manufacture or production ordering**. The +5 V PDN peak at the MAX7219 remains above target (2.52 Ω at 100 MHz vs 1.64 Ω). The thermal solver flags the board under U10 at 111 °C under its 50 °C still-air assumptions. Physical first-article checks are still required for CPU/ACIA clocks, UART, keypad, display, EEPROM page-write timing/readback, 5 V ripple and regulator/case temperatures. Review `hardware/kicad/REV_P_STATUS.md` before ordering.