# Rev P scheduled verification — 29 December 2026, 11:20 SGT

## Scope and source baseline
Reopened the PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, read its saved status, and checked the current GitHub `main` history before work. GitHub's current `main` head at the start of this run was `bb694202a8b9e8befa9883817b2340f6185299ec` (09:19 UTC); this is the authoritative repository head, rather than later hashes mentioned in earlier chat text.

Active PCBKit root source SHA-256:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

No electrical source was edited.

## Electrical checks
- PCBKit native check: **1 PCB error, 0 PCB warnings**; schematic **0 electrical errors, 0 electrical warnings**.
- The sole PCB error is J1 (Same Sky PJ-202AH). Existing drills are 1.60 × 1.00 mm, while the manufacturer lead geometry requires 3.50 × 1.00 mm for lead 1 and 3.00 × 1.00 mm for leads 2 and 3. The existing footprint description explicitly says its land pattern was retained from the PJ-102A geometry. PCBKit suggests its own `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal` footprint; that exact library footprint was not present in the local project search. Do not swap by guess: verify the manufacturer CAD/land pattern, pad numbering, board-edge/copper/mask clearances and full DRC first.
- KiCad CLI 10.0.9: 22 DRC and 23 ERC findings are local `parts` library configuration warnings; 0 unconnected pads, 0 footprint errors and 0 ERC electrical errors. This is not a configured-library workstation sign-off.

## Workbook and purchasing records
The PCBKit canonical workbook `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx` was reopened with openpyxl 3.1.5:
- Seven sheets load successfully.
- Current PCB BOM: 113 rows; Mouser Search: 55; Other Suppliers: 17; Inventory Check: 128; Assembly Socket BOM: 9; Read Me: 25; Reconciliation Log: 13.
- J1 rows in Current PCB BOM, Mouser Search and Inventory Check consistently identify Same Sky PJ-202AH, footprint `parts:BarrelJack_Pin2mm_PJ-202AH`, JLCPCB C7435395 and DigiKey CP-202AH-ND; quantity 1 and footprint HOLD are preserved.
- Workbook SHA-256 in PCBKit: `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`.
- This is the PCBKit workbook. The GitHub binary workbook was not updated or verified as synchronized in this run; do not treat repository copies as reconciled.

## Current supplier evidence
- DigiKey Singapore's PJ-202AH page shows S$1.18 ex-GST / S$1.2862 incl. GST at quantity 1, 33,477 listed stock, and 17-week manufacturer lead time. This is an unreserved public listing, not a purchase commitment. Datasheet and exact footprint remain the controlling mechanical references.
- Yuzu's current custom-keycap page confirms US$1.10 per 1u below 45u (20 × 1u = US$22 base arithmetic), made-to-order production up to 9 working days and photo approval before dispatch. The current homepage says no minimums. KAM profile and MX cross remain preferred candidates, but exact 20-legend cart, final shipping/import total, photo proof and installed clearance are not approved.
- AMPUL AM4262 remains a nominal 8 V DC / 1 A / centre-positive 5.5 × 2.1 mm adapter candidate. Public product details do not establish adequate regulation/ripple/noise performance or Singapore landed cost. Keep first bring-up on a current-limited 8.0 V bench supply.

## Enclosure and manufacturing
The separate enclosure project `pd3g6keqbojt7i36j` still contains dated `enclosure/out_active_20261227` STEP, GLB, STL and 3MF outputs. Its manifest records 28 passed / 0 failed CAD checks and PETG material. The associated check summary records a modelled U10 board hotspot of 91.8 °C at 50 °C ambient, above the stated 70 °C PETG softening reference. These are CAD/model results, not physical qualification. No print was started. Factory placement preview, H1–H4 mounting-hole classification, Y2 physical marking/output verification and thermal/fit tests remain open.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No PCB/schematic edit, BOM quantity change, order, payment, supplier contact, factory upload, manufacturing submission or printing was made. Next engineering action is a copper-aware, manufacturer-CAD-based J1 footprint redesign and full DRC; workbook binary synchronization and the remaining first-article checks follow.
