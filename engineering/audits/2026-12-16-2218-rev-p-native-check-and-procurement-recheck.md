# Rev P engineering run — 16 Dec 2026, 22:18 SGT

## Scope and source of truth
- Re-read GitHub `main` (`REV_P_STATUS.md`, `purchasing/README.md`) and PCBKit project `pvooy7m2oxmlqdp6v` before work.
- Active PCBKit root files remain `board.kicad_sch`, `board.kicad_pcb`, and `DESIGN.md`.
- SHA-256: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; DESIGN.md `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`. No active design files changed.

## Fresh electrical and mechanical checks
- PCBKit schematic check on `board.kicad_sch`: no syntax problems; KiCad ERC reports no violations.
- PCBKit PCB check on `board.kicad_pcb`: no syntax problems; KiCad DRC reports no violations and nothing unconnected. Schematic/PCB comparator reports only four extra PCB footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm; these are the four intentional mechanical mounting holes. Electrical DRC is clean; literal schematic/PCB footprint parity is not zero-difference.
- Independent direct KiCad CLI invocation also completed, but its reports contain 23 ERC warnings and 22 DRC warnings, all classified as custom library-table warnings (`footprint_link_issues` / `lib_footprint_issues`) saying project library `parts` is not enabled in that CLI configuration. The CLI reports zero ERC errors, zero DRC errors, zero unconnected pads and zero footprint errors. Do not describe the raw CLI report as warning-free. A temporary alternate config-table attempt did not clear the warnings; no project/global configuration was modified.
- Fresh explicit enclosure check against `board.kicad_pcb`: ALL 36 checks pass. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit a 256 mm printer envelope. Ten placed parts against 135 board solids, zero overlaps; minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Eight display sightlines, ZIF lever, 1U keycap envelope, connectors/barrel plug, reset switch, four M3 inserts/screws and assembly sequence pass. CAD only: print fit, tolerances, strength, airflow and actual temperatures remain untested.

## Procurement recheck
- Power authority remains active `DESIGN.md` / schematic: regulated 8 V DC preferred, 9 V fallback only after headroom/thermal review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No newly verified Singapore SKU satisfies all requirements. Do not use 12 V or force a 5.5 x 2.1 mm plug. Adapter remains HOLD.
- U5: E-TEC LOP-624-S083-95 remains the best dimensional candidate because its manufacturer documentation recommends a 0.8 mm PCB drill for the 24-way, 15.24 mm row-spacing, 2.54 mm-pitch through-hole socket. However RS Singapore currently marks it unavailable/removal from range; Enrgtech pricing/availability is inconsistent (search results show £5.05 or £6.95 each at MOQ 18, pre-order/lead time, no confirmed Singapore landed quote). It is dimensionally promising, not an order-ready source. Preserve the 0.80 mm drill; keep U5 HOLD. The Mill-Max 115-43 candidate is rejected by the existing status record because #0501 tails require at least 0.864 mm finished holes; do not substitute it.
- Keycaps: exact 20 legends remain `0–9, A–F, R, G, S, X`, all 1U and MX-cross compatible. Krome's direct custom Cherry text product page currently indexed at £3.00 each, while its live collection listing crawled today shows £3.60 for the same Cherry text product. That implies £60–£72 for 20 before shipping, not a firm quotation. Product specs state PBT, UV-printed custom text, 1U, MX-style stems and selectable R1–R4 row height; seller's international shipping estimate is 10–14 days. Custom items are non-returnable. Obtain checkout price and proof of all 20 legends/profile before BOM promotion. Links: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap and https://www.kromekeycaps.com/collections/cyo-individual-keycaps .
- Keycap design decision is still open: choose Cherry vs OEM profile/row height and colour only after proof. No keycap BOM approval.

## Purchasing files and release consistency
- Four current PCBKit workbook copies (purchasing, release/01_manufacturing, release/04_order_pack, release/05_purchasing) are byte-identical, 31,057 bytes, SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`.
- Associated CSVs are not consistently synchronized. `purchasing/` and `release/05_purchasing/` match; `release/01_manufacturing/` and `release/04_order_pack/` have older/different BOM, inventory, Mouser and supplier-order files. For example, current purchasing Inventory_Checklist is 17,408 bytes vs 12,468 / 13,924 bytes in the two stale release folders; Other_Suppliers_Order is 5,260 bytes vs 2,862 bytes. Do not treat all release folders as interchangeable. No blind copy was made: release/01 is manufacturing scope and release/04 is a dated order pack; their intended scope and manifest need explicit reconciliation.
- Existing 9 Dec manufacturing ZIP/export is historical, not regenerated this run. It previously recorded 112 placements with 46 missing JLCPCB/LCSC codes and required manual placement/rotation review. Do not present it as turnkey assembly-ready.
- No new export was generated: the check still reports the intentional H1–H4 comparator differences and the raw CLI library warnings remain. Do not bypass the export gate.

## Prototype risks carried forward
- Prior model (not a new run): U10/ST L7805ABV dissipates about 1.13 W; PCB beneath it was modelled at 93.2 °C at 50 °C still air. Measure regulator, heatsink and case temperatures on first article.
- Prior model (not a new run): +5 V at MAX7219 U6 PDN peak 3.2 ohm at 37.6 MHz vs 1.64 ohm target; modelled 152 mA step corresponds to 487 mV. Measure 5 V ripple under full eight-display load.
- Physical clock, UART, keypad, display, EEPROM timing/readback, and enclosure fit/strength tests remain required.

## Changes made
- No schematic, PCB, enclosure source, BOM, purchasing CSV, inventory checklist or workbook was changed.
- No orders, payments or supplier commitments were made.
- This audit records verification and procurement evidence only. Disposition remains a first-prototype engineering candidate, not manufacturing-approved.
