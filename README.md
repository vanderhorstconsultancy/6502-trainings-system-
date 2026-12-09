# 6502 Hexadecimal Trainer — Rev P engineering backup

Versioned engineering backup for the integrated 6502 trainer. This repository contains the current firmware source and ROM, procurement CSVs, status/audit notes, plus manufacturing, KiCad and enclosure files in compressed multipart form.

## Current design baseline
- Single integrated 240 × 200 mm, two-layer through-hole PCB.
- Owner-supplied 1.000 MHz oscillator drives the 6502 clock directly; no divide-by-two stage.
- Separate 1.8432 MHz oscillator divided by four for the 460.8 kHz ACIA clock.
- Eight 0.56-inch displays driven by MAX7219; 4 × 5 mechanical keypad.
- Regulated 8 V DC input preferred (9 V fallback only after headroom/thermal review), fuse, TVS, series reverse-polarity diode and L7805 regulator; optional protected 5 V TTL input selected separately. J1 requires a 5.5 mm OD / 2.0 mm ID centre-positive plug; do not assume a 2.1 mm plug fits.
- EEPROM /WE is controlled by VIA PB7 with a 10 kΩ pull-up interlock.
- ASA two-piece enclosure; fresh 9 Dec 2026 check: 36/36 mechanical checks pass; Aavid 523002B00000G 13.6 °C/W heatsink envelope is included. CAD checks are not impact/drop certification.

## Where the current files are
- `firmware/`: BIOS, monitor, Microsoft BASIC, SRAM EEPROM updater, host serial flasher, regression tests, current 32 KiB ROM binary and Intel HEX.
- `hardware/kicad/source/`: compressed current KiCad PCB, schematic and DESIGN note; see its README and reassembly script.
- `manufacturing/`: current Gerber/drill ZIP split into parts; see README and reassembly script.
- `enclosure/`: current ASA base/top STL and STEP models in compressed parts; see README and reassembly script.
- `purchasing/`: current PCB BOM, inventory checklist and supplier order CSVs.
- `documentation/`: current status, release manifest, SHA-256 register and dated audit reports.

## Firmware verification
The latest 32 KiB ROM SHA-256 is `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`. Six firmware regression tests and Intel HEX verification pass. The SRAM updater has been tested in simulation: 512 CRC-checked pages, all 32,750 writable EEPROM bytes read back, PB7 write protection restored. Physical EEPROM timing is not yet verified.

## Latest fresh hardware audit — 9 Dec 2026, 17:10 SGT
See [fresh verification and sourcing audit](documentation/REV_P_FRESH_AUDIT_2026-12-09_1710_SGT.md).
- Explicit active root schematic ERC: zero violations. Active root PCB DRC: zero violations, nothing unconnected.
- Schematic/PCB comparison reports only four extra footprints H1–H4, the intentional mounting holes.
- Fresh fabrication export: 2 layers, 240 × 200 mm, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements, 81 BOM lines. 46/112 parts lack LCSC/JLCPCB codes; bare-board + manual sourcing only. Factory placement preview still requires inspection.
- Enclosure: 36/36 CAD checks pass; minimum listed roof-to-heatsink gap 2.50 mm.
- Updated thermal model: U10 board temperature 93.2 °C at 50 °C still air (model limit 85 °C; estimated regulator dissipation 1.13 W).
- Updated +5 V PDN model: 3.2 Ω peak at 37.6 MHz at U6 versus 1.64 Ω target; modelled 152 mA step corresponds to 487 mV. These are simulations, not measured results.

## Release status — first prototype only
The board is **not approved for production**. The fresh thermal and +5 V PDN models show risks that require physical first-article measurements. The adapter SKU is unresolved: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 × 2.0 mm plug required. Keycap kit coverage of all 20 required 1U legends remains unconfirmed. Inspect the factory placement preview before ordering. Physical checks still required for CPU/ACIA clocks, UART, keypad, display, EEPROM page-write timing/readback, 5 V ripple and regulator/case temperatures. No order or paid print job has been submitted.
