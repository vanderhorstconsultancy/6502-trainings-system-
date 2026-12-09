# Rev P first-prototype order pack — 9 December 2026

**Package SHA-256:** `6e41ce7e71aa8dedea43920c95f197b602ca38929175b3d080cacb569ba50564`

The generated ZIP contains 75 files across six sections:
1. Fresh 9 Dec PCB factory package (Gerbers, plated/non-plated drills, grouped factory BOM, CPL) and KiCad DRC/ERC reports.
2. 112-reference BOM, grouped supplier order list, MPN search list, inventory checklist, accessory order list, dated price snapshot and updated Excel workbook.
3. 8 Dec ASA case ZIP, STL, STEP, 3MF plates and mechanical report/manifest.
4. Active PCBKit root PCB/schematic/project settings, local libraries, design notes and fresh schematic PDF.
5. Current 32 KiB ROM binary, Intel HEX, updater payload and programming instructions.
6. Updated first-article assembly and bring-up checklist.

## Verified source
- PCBKit project: `pvooy7m2oxmlqdp6v`; active root `board.kicad_pcb` and `board.kicad_sch`.
- KiCad 10.0.8 direct DRC rerun 9 Dec 2026 10:20 Singapore: 0 violations, 0 unconnected pads, 0 schematic parity issues.
- KiCad 10.0.8 ERC rerun 9 Dec 2026 10:20 Singapore: 0 errors, 0 warnings.
- Active schematic BOM: 112 unique references. Expanded factory BOM designators match all 112; factory CPL has 112 matching placements.
- SW17–SW20 are Key R, G, S, X. The old 1 Dec `PICKPLACE_ALL_FRONT.csv` is stale and must not be used.
- Fresh Gerber ZIP SHA-256: `fe42a054fd719f613432d3c3d848967baa3511cc2b1f5c5da59dc54cf10f8685`; ZIP integrity test passed.
- Enclosure check rerun 9 Dec 2026: all 36 CAD checks pass; 2.50 mm roof-to-heatsink gap accepted for prototype. Physical first-article fit remains necessary.
- Firmware ROM SHA-256: `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.

## Before checkout
- Inspect the factory-generated Gerber preview: outline, copper, mask, silkscreen, drill alignment, slots and placement orientation.
- Treat the board as bare-board fabrication only: 46/112 components lack JLCPCB/LCSC codes.
- Confirm the exact 8 V adapter: regulated, >=1 A, centre-positive, 5.5 × 2.0 mm. No approved SKU yet.
- Confirm the 20 1U MX-cross keycaps and choose the keycap variant. The Ktechs 143-key Cherry-profile PBT set is a candidate, not a confirmed fit.
- Recheck all supplier prices, stock, package/lead pitch, GST and shipping.

## First-article risks
Thermal model flags U10/L7805; measure regulator/heatsink temperature in the closed case. The +5 V PDN model flags U6; measure ripple at MAX7219 under full display load. Verify CPU/ACIA clocks, UART, keypad, displays, EEPROM timing and full-image readback.

**Disposition: first-prototype candidate only, not production-approved. No purchase or payment has been made.**
