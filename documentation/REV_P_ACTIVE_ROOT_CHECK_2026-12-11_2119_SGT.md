# Rev P active-root verification — 2026-12-11 21:19 SGT

## Scope and source identity
Reviewed GitHub `main` and PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P). The authoritative active files remain the project-root files, not the archived PCB experiments.

SHA-256:
- `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`

The PCBKit workspace is separate from GitHub and is not a Git checkout. No source design files were changed in this run.

## Native KiCad 10.0.8 checks
Ran KiCad CLI directly on the two explicit root files:
- `kicad-cli sch erc board.kicad_sch`: exit 0; 23 warnings; 0 errors.
- `kicad-cli pcb drc board.kicad_pcb`: exit 0; 22 warnings; 0 DRC violations; 0 unconnected pads; 0 footprint errors.
- All 23 ERC and 22 DRC warnings concern the custom `parts` footprint library not being enabled in the headless KiCad configuration. The project-local library tables exist, but the current CLI configuration does not resolve that nickname. This remains a portability/configuration cleanup item; do not report warning-free checks.

## Enclosure
Explicitly checked against `board.kicad_pcb` using PCBKit enclosure check:
- ALL 36 mechanical checks pass.
- Board 240 × 200 mm, 1.6 mm; four 3.2 mm mounting holes.
- ASA base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit the 256 × 256 × 256 mm printer envelope.
- 135 board solids with known heights; 10 enclosure parts checked; zero overlaps.
- Minimum top-to-Aavid 523002B00000G heatsink clearance 2.50 mm.
- Eight display sightlines, ZIF lever, J3/J4/JP1 access, standard 1U keycap clearance, barrel plug access, four M3 inserts and four M3 × 8 screws pass.
- CAD checks do not certify physical fit, print tolerance, strength, impact or thermal performance.

## Purchasing and manufacturing records reviewed
The PCBKit workspace contains:
- `purchasing/6502_RevP_Order_and_Inventory.xlsx`
- `purchasing/Full_BOM_with_Sourcing.csv`
- `purchasing/Inventory_Checklist.csv`
- `purchasing/Mouser_Order_Search.csv`
- `purchasing/Supplier_Order_List.csv`
- `purchasing/Other_Suppliers_Order.csv`
- `manufacturing/BOM.csv`, `Other_Suppliers_Order.csv`, `PICKPLACE_ALL_FRONT.csv` and release notes.
No BOM, inventory, supplier CSV or workbook was edited because no exact adapter or final keycap set/quote was confirmed.

## Current accessory decisions and holds
- PCB jack J1 remains CUI PJ-102A, 5.5 mm OD / 2.0 mm ID, centre-positive. Prior PCBKit library identification: JLCPCB C20518877, snapshot USD 0.872 and stock 471; recheck at order time.
- External adapter remains unselected: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 × 2.0 mm plug. Do not substitute 5.5 × 2.1 or 2.5 mm without explicit fit verification.
- Key legends fixed: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Growerks and other custom-print listings remain leads only; no confirmed twenty-piece 1U MX-cross quote, profile or delivered price is recorded. No cap purchase approved.
- 46/112 components lack LCSC/JLCPCB assembly numbers in the prior export; manual sourcing/assembly remains necessary. Factory placement/rotation preview must be inspected before any PCB order.

## Prototype risks and release disposition
The latest committed 19:19 audit records modelled U10 board temperature 93.2 °C at 50 °C still-air ambient (1.13 W dissipation) and +5 V PDN peak 3.2 Ω at U6, 37.6 MHz, against 1.64 Ω target. These are simulations, not measurements. User previously accepted evaluating the PDN concern on the first prototype. Measure +5 V ripple at U6 under full display load and regulator/heatsink/PCB/case temperatures with the intended 8 V supply. Verify CPU and ACIA clocks, UART, keypad, displays, EEPROM timing and full-image readback.

Disposition: first-prototype candidate only; not production-approved. No orders, payments or paid print jobs were made.
