# Rev P engineering and sourcing audit — 16 Dec 2026, 02:17 SGT

## Baseline and verification
- Reopened PCBKit project list; active project remains `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P). Root source hashes remain schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`, PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, DESIGN `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.
- PCBKit combined check failed internally. Direct KiCad CLI invocation exceeded the 20-second execution limit. Therefore this run makes **no fresh ERC/DRC pass claim**; retain the last recorded electrical verification as historical evidence only. The four H1–H4 mechanical-only comparator differences remain documented.
- Fresh heat/PDN analysis completed on `board.kicad_pcb`: U10/L7805ABV board-under-part 93.2 °C at 1.13 W in 50 °C still-air scenario (model reference 85 °C); +5 V at U6 peaks 3.2 Ω at 37.6 MHz versus 1.64 Ω target; a modelled 152 mA load step corresponds to 487 mV. Decoupling distance flags include U13 28.4 mm, U3 13 mm, U5 9.94 mm and U1 9.39 mm. These are model outputs, not measurements; keep thermal and PDN OPEN pending physical testing.
- Fresh enclosure check started but did not finish during this run. Do not claim a new enclosure pass. Last completed evidence remains the earlier 36/36 CAD check; physical print fit, strength, tolerance, airflow and heatsink attachment remain untested.
- PCBKit workspace is not a Git repository (no .git metadata). The GitHub repository is the versioned source; do not claim local PCBKit workspace changes were pushed.

## Assembly documentation correction
- Updated `documentation/ASSEMBLY_CHECKLIST.md`: corrected obsolete 9 V default to regulated 8 V preferred, at least 1 A, centre-positive and exact 5.5 × 2.0 mm plug for CUI PJ-102A. 9 V is conditional on loaded headroom and thermal review; 12 V and 2.1/2.5 mm plugs are not acceptable. First power-up wording now uses a current-limited qualified 8 V source.
- Updated `documentation/ASSEMBLY_SCOPE_2026-12-12.md`: removed CNC Tech 245-24-1-06 as an orderable U5 candidate and marked it REJECTED/HOLD. Its drawing specifies Ø1.00 mm PCB holes; active U5 drill is 0.80 mm. Do not buy, fit or enlarge the hole. No replacement U5 DIP-24 wide socket is qualified.
- Socket-only assembly instruction remains: assembler fits empty sockets, no IC chips; U3 28-pin ZIF is user-owned; Y2 DIP-14 socket is fitted but oscillator left out.

## Sourcing screen — 16 Dec 2026
- Adapter remains unresolved: no verified regulated 8 V, ≥1 A, centre-positive supply with exact 5.5 × 2.0 mm plug has been established. Do not substitute a 2.1/2.5 mm plug. Singapore's current controlled-goods guidance classifies AC adaptors as controlled goods; require applicable Singapore safety compliance/registration evidence for a locally supplied adapter. Reference: https://www.consumerproductsafety.gov.sg/suppliers/cpsr/list-of-controlled-goods/.
- Local custom keycap listing at S$4.50 per 1U (five-key bundle S$17.50; arithmetic for 20 individual caps S$90 before delivery) is marked **Reserved**; not an available purchasing source. Listing: https://www.carousell.sg/p/custom-keycap-printing-1162107184/.
- ktechs Singapore lists a Cherry-profile ABS doubleshot keycap set at S$35, but the reviewed Unit-01 item is sold out and is not an exact custom 20-key legend set: https://ktechs.store/products/unit-01-abs-keycaps.
- Thockfactory custom 64-key Cherry layout lists 12×1U in R4, 12×1U plus larger sizes in other rows, and configurable legends at S$60.99; it is a full keyboard layout, not a verified exact 20×1U set. https://thockfactory.com/sg/products/custom-keycaps-4pplet-aekiso60.
- Key legend requirement remains exactly 20 single-legend 1U keys: 0–9, A–F, R, G, S, X. No Shift key and no extra letters. No new keycap candidate promoted to approved BOM.

## Purchasing and release status
- No BOM, order-list, inventory, workbook, schematic or PCB change was made. No workbook binary sync was attempted because the active local workbook paths/copies were not re-verified in this run.
- U5 socket, exact adapter, exact 20-key set, 46/112 factory placement codes, placement/rotation review, thermal/PDN physical tests, and physical enclosure validation remain open.
- No fabrication export generated, no order, payment, supplier contact or print job initiated.
- Disposition: first-prototype engineering candidate only; not manufacturing-approved.
