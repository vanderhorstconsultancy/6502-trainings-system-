# 6502 Hexadecimal Trainer — Rev P engineering backup

Versioned engineering backup for the integrated 6502 trainer. This repository contains the current firmware source and ROM, procurement CSVs, status/audit notes, plus manufacturing, KiCad and enclosure files in compressed multipart form.

## Current design baseline
- Single integrated 240 × 200 mm, two-layer through-hole PCB.
- Owner-supplied 1.000 MHz oscillator drives the 6502 clock directly; no divide-by-two stage.
- Separate 1.8432 MHz oscillator divided by four for the 460.8 kHz ACIA clock.
- Eight 0.56-inch displays driven by MAX7219; 4 × 5 mechanical keypad.
- Power: the active PCB schematic and DESIGN.md specify regulated 8 V DC preferred, 9 V fallback, centre-positive, at least 1 A, with the exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. The legacy scripts/design.py is not the active board generator and contains a stale 9–12 V note; do not use it to set the supply specification. The ST L7805ABV linear regulator remains thermally flagged in simulation. Do not use 12 V. No exact adapter SKU has been qualified.
- EEPROM /WE is controlled by VIA PB7 with a 10 kΩ pull-up interlock.
- ASA two-piece enclosure; fresh active-root check 11 Dec 2026: 36/36 mechanical checks pass; Aavid 523002B00000G 13.6 °C/W heatsink envelope is included. CAD checks are not impact/drop certification.

## Where the current files are
- `firmware/`: BIOS, monitor, Microsoft BASIC, SRAM EEPROM updater, host serial flasher, regression tests, current 32 KiB ROM binary and Intel HEX.
- `hardware/kicad/source/`: compressed current KiCad PCB, schematic and DESIGN note; see its README and reassembly script.
- `manufacturing/`: current Gerber/drill ZIP split into parts; see README and reassembly script.
- `enclosure/`: current ASA base/top STL and STEP models in compressed parts; see README and reassembly script.
- `purchasing/`: current PCB BOM, inventory checklist and supplier order CSVs.
- `documentation/`: current status, release manifest, SHA-256 register and dated audit reports.

## Firmware verification
The latest 32 KiB ROM SHA-256 is `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`. Six firmware regression tests and Intel HEX verification pass. The SRAM updater has been tested in simulation: 512 CRC-checked pages, all 32,750 writable EEPROM bytes read back, PB7 write protection restored. Physical EEPROM timing is not yet verified.

## Latest active-root hardware audit — 11 Dec 2026, 19:19 SGT
See [fresh active-root verification](documentation/REV_P_FRESH_ACTIVE_ROOT_AUDIT_2026-12-11_1919_SGT.md).
- Explicit PCBKit checks on root `board.kicad_sch` and `board.kicad_pcb`: no syntax problems, zero ERC violations, zero DRC violations and nothing unconnected. The board/schematic comparison reports only four extra PCB footprints H1–H4, the intentional mounting holes at the board corners.
- Fresh active-root enclosure check: all 36 mechanical checks pass. Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; 256 × 256 mm printer envelope; zero overlaps; minimum roof-to-heatsink gap 2.50 mm. Physical print tolerance/strength is not certified.
- Fresh thermal model: U10 board temperature 93.2 °C at 50 °C still-air assumption, with 1.13 W regulator dissipation (model reference 85 °C). Fresh +5 V PDN peak at MAX7219 U6 is 3.2 Ω at 37.6 MHz versus 1.64 Ω target; sampled 100 MHz value is 2.32 Ω. These are simulations, not measurements.
- Fresh fabrication export: 2 layers, 240 × 200 mm, closed outline, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements and 81 BOM lines. 46/112 parts lack LCSC/JLCPCB codes; bare-board plus manual sourcing only. Inspect factory placement/rotation preview before any order.

## Release status — first prototype only
The board is **not approved for production**. The thermal and +5 V PDN models require physical first-article measurements. The adapter SKU remains unresolved: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 × 2.0 mm plug required. Keycap legends are fixed at 0–9, A–F, R, G, S, X; the exact 20 × 1U MX-cross keycap product/profile and delivered price are not yet confirmed. Physical checks still required for CPU/ACIA clocks, UART, keypad, display, EEPROM page-write timing/readback, 5 V ripple and regulator/case temperatures. No order or paid print job has been submitted.

## Latest scheduled review — 22 Dec 2026, 01:14 SGT
The fresh active-root native check supersedes the 11 Dec zero-error result. It found **3 errors**: two SW21 schematic joined-pin errors and one SW21 footprint-land mapping error. It also found four intentional H1–H4 board-only mounting-hole warnings and eleven stacked-track warnings. No electrical or purchasing files were changed. The local factory candidate has 112 BOM parts across 81 kinds but zero factory placements; 116 through-hole parts remain for hand soldering. The package is blocked by SW21 and the H1–H4 BOM exceptions. See [22 Dec active-root audit](documentation/REV_P_ACTIVE_ROOT_AUDIT_2026-12-22_0114_SGT.md).

The separate saved PCBKit enclosure remains an older PETG build with 28/28 checks for its own board copy. Do not print it as the current case; rebuild and recheck from the authoritative board and ASA source. Krome's current individual 1U OEM PBT/MX-compatible keycap listing is £9.60 each (£192 for 20 before shipping), while exact 20-key legend proof and Singapore delivery remain unconfirmed. No compliant 8 V, centre-positive, 5.5 × 2.0 mm adapter SKU has been verified. U5 socket dimensional match remains known, but Singapore supply and landed price are not confirmed.

No orders, payments, quote uploads or irreversible actions were made. Release remains **first-prototype candidate only**, not production-approved.


## Fresh review — 22 Dec 2026, 06:12 SGT
See [fresh sourcing and enclosure review](documentation/REV_P_FRESH_REVIEW_2026-12-22_0612_SGT.md). The live PCBKit active-root check still reports 3 SW21 errors, 4 H1–H4 mounting-hole warnings and 11 stacked-track warnings. The separate enclosure source/manifest/print notes are all still PETG, not the current ASA baseline; its 28/28 check applies only to that PETG build.

**Keycap clarification:** Omron's official B32 datasheet explicitly lists B3F-1000 as compatible, so a B32 cap is a possible accessory for reset switch SW21. It is not a replacement for the 20 MX-cross keypad caps. RS Singapore lists B32-1000 in a pack of five at S$2.70 incl. GST; DigiKey Singapore lists B32-1000 at S$0.53 before VAT. For SW1–SW20, Yuzu's custom MX-cross 1U caps are now the lower-cost candidate: US$1.10 each below 45U, so 20 indicate US$22 plus US$15 standard shipping, subject to final proof and checkout/import charges. Krome remains £9.60 each before shipping. No keycap purchase was made.

The active DESIGN.md directs first bring-up from a current-limited bench supply, so the unqualified 8 V adapter is not a blocker for initial bench evaluation. Exact regulated 8 V, ≥1 A, centre-positive, 5.5 × 2.0 mm adapter sourcing remains open for later use; 5.5 × 2.1 mm examples remain rejected. No hardware, BOM, workbook, inventory or order-list files were changed. Release remains first-prototype candidate only, not production-approved.
