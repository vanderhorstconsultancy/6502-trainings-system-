# Rev P verification correction — 26 December 2026, 20:16 SGT

## Fresh authoritative PCBKit inspection

Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and ran:

`pcbkit check board.kicad_sch board.kicad_pcb --json --all`

Source SHA-256 values are unchanged:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Native check: **0 errors, 4 warnings**. The four warnings are H1–H4 mounting-hole footprints. The schematic report contains 68 `not_in_the_set` notices. Important correction: these notices do **not** mean 68 MPNs are missing from the BOM. Most entries explicitly contain an MPN (for example MX2A-11NW, SC56-11EWA, MC68B50CP, and passive/IC manufacturer numbers); PCBKit is reporting that the corresponding items are not in its local parts set. Y2 has no MPN/LCSC field and is documented as the user's owned 1.000 MHz oscillator. Treat local parts-set coverage and BOM MPN completeness as separate checks.

The actual active `manufacturing/BOM.csv` has 113 lines including its header (112 data rows). `manufacturing/BOM_missing_MPN.csv` is header-only. `manufacturing/PROCUREMENT_ADDENDUM.csv` has five data rows. The empty missing-MPN export is not a substitute for auditing supplier coverage, ownership, stock, or local parts-set coverage.

## Enclosure source verification

Reopened PCBKit enclosure project `pd3g6keqbojt7i36j`. Its `board.kicad_pcb` SHA-256 is `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the active PCB hash above. The alternate saved active-board snapshot is `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, also not a match. Its manifest is PETG and its saved 28/28 checks therefore apply to that stale board. Existing STEP/GLB/3MF outputs are not approved for the current PCB. Prior thermal model values (U10 board hotspot 91.8°C against 85°C reference) are simulation data, not measured temperatures.

## Sourcing / release status

Prior supplier candidates remain candidates only: PJ-202AH mechanical plated-slot geometry is unqualified; AMPUL AM4262 output regulation/ripple, safety evidence and Singapore landed cost are not established; Yuzu artwork, MX stem fit and installed clearance are pending. The BOM and addendum were inspected but no quantity or supplier records were changed. The active project root has no canonical workbook; historical workbook copies must not be treated as an order pack until reconciled.

**FABRICATION HOLD.** Next useful work is exact-MPN-to-local-parts-set mapping (without rewriting valid MPNs), official J1 land-pattern qualification, enclosure rebase against the exact active PCB, and controlled reconciliation of BOM, supplier lists, inventory and workbook. No PCB, schematic, BOM, Gerber or enclosure geometry was changed. No orders, payments, uploads to a factory, or paid printing were made.