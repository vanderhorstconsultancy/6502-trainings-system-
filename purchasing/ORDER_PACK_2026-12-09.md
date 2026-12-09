# Rev P first-prototype order pack — reinforced enclosure edition, 9 December 2026

**Complete ZIP SHA-256:** `8d1803e5dcba5db10a73257cba06193bc634df61b9f0875056d4464a2f7e4fd3`

The refreshed ZIP contains 80 files across six sections:
1. Fresh 9 Dec PCB factory package (Gerbers, plated/non-plated drills, grouped factory BOM, CPL) and KiCad DRC/ERC reports.
2. 112-reference BOM, grouped supplier order list, MPN search list, inventory checklist, accessory order list, dated price snapshot and updated Excel workbook.
3. **Reinforced 9 Dec ASA case** ZIP, STL, STEP, 3MF plates, 36-check mechanical report, wall-thickness review and source.
4. Active PCBKit root PCB/schematic/project settings, local libraries, design notes and fresh schematic PDF.
5. Current 32 KiB ROM binary, Intel HEX, updater payload and programming instructions.
6. Updated first-article assembly and bring-up checklist.

The older full order ZIP and the 8 Dec case are superseded. Use the reinforced case files in this package.

## Verified source
- PCBKit project: `pvooy7m2oxmlqdp6v`; active root `board.kicad_pcb` and `board.kicad_sch`.
- KiCad 10.0.8 direct DRC: 0 violations, 0 unconnected pads, 0 schematic parity issues.
- KiCad 10.0.8 ERC: 0 errors, 0 warnings.
- Active schematic BOM: 112 unique references. Expanded factory BOM designators match all 112; factory CPL has 112 matching placements.
- SW17–SW20 are Key R, G, S, X. The old 1 Dec `PICKPLACE_ALL_FRONT.csv` is stale and must not be used.
- Fresh Gerber ZIP SHA-256: `fe42a054fd719f613432d3c3d848967baa3511cc2b1f5c5da59dc54cf10f8685`; ZIP integrity test passed.
- Reinforced enclosure: 36/36 CAD checks pass. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm. 2.0 mm nominal lid skirt, 2.4 mm main walls/roof, 0.45 mm PCB edge clearance and 2.50 mm heatsink clearance. Sampled STL thickness review reports isolated 1.72 mm corner/transition minima; 1% quantile is 2.019 mm. Not a certified thickness map or drop test.
- Firmware ROM SHA-256: `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.

## Before checkout
- Inspect the factory-generated Gerber preview: outline, copper, mask, silkscreen, drill alignment, slots and placement orientation.
- Treat the board as bare-board fabrication only: 46/112 components lack JLCPCB/LCSC codes.
- Confirm the exact 8 V adapter: regulated, >=1 A, centre-positive, 5.5 × 2.0 mm. No approved SKU yet.
- Confirm the 20 1U MX-cross keycaps and choose the keycap variant. The Ktechs 143-key Cherry-profile PBT set is a candidate, not a confirmed fit.
- Recheck all supplier prices, stock, package/lead pitch, GST and shipping.
- Print a small lid locating-skirt fit coupon; the top is at the 250 mm usable width of the 256 mm bed, so do not add a brim beyond the plate.

## First-article risks
Thermal model flags U10/L7805; measure regulator/heatsink temperature in the closed case. The +5 V PDN model flags U6; measure ripple at MAX7219 under full display load. Verify CPU/ACIA clocks, UART, keypad, displays, EEPROM timing and full-image readback. No case impact/drop test or mechanical FEA has been performed.

**Disposition: first-prototype candidate only, not production-approved. No purchase or payment has been made.**
