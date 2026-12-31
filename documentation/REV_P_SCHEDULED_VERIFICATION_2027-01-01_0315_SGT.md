# Rev P scheduled verification — 1 January 2027, 03:15 SGT

## Active source and project review

Reopened PCBKit projects:
- Electrical master: `pvooy7m2oxmlqdp6v`
- Enclosure: `pd3g6keqbojt7i36j`

Active electrical source hashes remain:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

No schematic or PCB geometry was changed.

## Electrical check

Fresh PCBKit check output (saved task log):
- PCB: 1 hard `footprint_holes` error at J1; 0 PCB warnings; 41/41 enabled DRC checks evaluated.
- Schematic: 0 electrical errors and 0 warnings.
- Component-card/pinout evidence coverage remains partial with 68 unresolved items.
- VIN_PROTECTED current-dependent track-width qualification remains incomplete because the design current has not been specified.

J1's active footprint uses oval drills 1.60 × 1.00 mm, 1.60 × 1.00 mm and 1.00 × 1.60 mm. PCBKit's part-aware check reports that the PJ-202AH leads exceed these holes. The manufacturer's recommended PCB layout gives terminal positions but the drawing text does not independently specify plated-slot drill sizes. Do not enlarge drills or substitute the parts-set footprint without an authenticated CAD overlay or measured sample and a separate full-clearance trial.

## Manufacturing placement reconciliation

The active PCB has 116 footprints: 112 fitted BOM references plus four mechanical mounting holes H1–H4.

A fresh KiCad 10 native front-side CSV export was byte-identical to the existing PCBKit `manufacturing/PICKPLACE_ALL_FRONT.csv`:
- 109 top-side component placements.
- SHA-256: `4a98c0d099d240b79b279bb62a385f47a3995455df837d3393339d21eb3def0d`.

The active board has exactly three bottom-side through-hole component footprints omitted from the front file: C14, C31 and C32. A native KiCad back-side export was generated at `manufacturing/PICKPLACE_ALL_BACK.csv` and checked against pcbnew footprint coordinates and side:
- 3 bottom-side placements, all exact.
- SHA-256: `7dee706e44efe7ad123268949f3aaef1779491cbf3f20e30343cfd93c7ea8ee5`.

Thus the PCBKit project now has a 109-row front export and a 3-row back export, covering all 112 BOM references. H1–H4 are mechanical-only and excluded from component placement. The GitHub manufacturing directory did not contain the front/back placement CSVs at this audit; synchronizing these placement outputs into the GitHub release package remains a separate release-packaging task. Do not treat the old Gerber package as refreshed by this audit.

## Enclosure and procurement

The enclosure project remains PETG in its saved output manifest, with 28/28 CAD geometry checks. Its thermal model still reports U10 board hotspot 91.8 °C against an 85 °C model limit and PETG base 63 °C against a 70 °C reference. The electrical design notes describe ASA in the active case context. Material conflict and thermal risk remain unresolved; do not print.

Current public sourcing snapshot:
- AMPUL AM4262: €5.86 excluding VAT, listed in stock; 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm plug. Loaded regulation, ripple, safety evidence and Singapore landed cost are not qualified.
- Yuzu custom keycaps: US$1.10 per 1U below 45U; 20 keys calculate to US$22 before shipping/tax/import. The custom process supports profile, color and legend configuration, with photo approval before shipment and production up to 9 working days. Exact configured checkout, Singapore shipping/import charges, artwork proof and installed physical fit remain open. KAM/MX remains a candidate, not a purchase approval.

Sources checked 1 January 2027:
- Same Sky PJ-202AH datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore PJ-202AH: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom pricing/process: https://yuzukeycaps.com/custom-keycaps

## Release disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No BOM quantity, supplier order, inventory ownership, workbook cell, schematic, PCB, Gerber or enclosure geometry was changed. No orders, payments, supplier communications, factory uploads, manufacturing submissions or print jobs were made.

Next gates: resolve J1; specify VIN_PROTECTED design current; configure and rerun target-workstation KiCad library checks; close component evidence; synchronize and visually review both placement sides and Gerber package; resolve enclosure material/thermal risk; qualify the adapter and approve the exact 20-key proof/fit; reconcile the purchasing workbook and order records.
