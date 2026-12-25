# Rev P scheduled verification — 25 December 2026, 23:11 SGT

## Scope and authoritative files
Reviewed the latest GitHub `main` history, the live PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, its saved project status, the active root KiCad files, manufacturing records and the separate enclosure project.

Active PCBKit source:
- `board.kicad_pcb` SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch` SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

## Fresh native checks
- `pcbkit check board.kicad_pcb board.kicad_sch --json`: 0 errors, 4 warnings. All four warnings are intentional PCB-only mounting-hole footprints H1–H4. The schematic has no PCBKit electrical findings. Its parts-set report identifies MPNs not represented in the local parts set; that is a sourcing/library coverage gap, not an electrical error.
- KiCad CLI 10.0.9: PCB DRC reports 22 warnings, 0 unconnected pads and 0 footprint errors. All 22 are local `parts` footprint-library configuration warnings. Schematic ERC reports 23 warnings and 0 errors; all 23 are local footprint-library configuration/link warnings. These are sandbox library-configuration warnings, not a target-workstation clean sign-off.
- Existing factory records: 2-layer board, 112 BOM references / 81 component groups, and 116 placement rows when through-hole placements are enabled. Factory library currently reports zero stock for DS1–DS8 (Kingbright SC56-11EWA, C6671987) and R3 (Yageo MFR-25FTE52-63K4, C1371014). This does not establish global unavailability; the project sourcing notes record distributor leads for the exact MPNs. Final live checkout and factory assembly eligibility remain open. Many THT positions require manual soldering and placement preview review.

## Power connector and adapter
- J1 is Same Sky PJ-202AH / JLCPCB C7435395. Pin-centre arrangement and 180° orientation match the manufacturer drawing (pin 1 right, pin 2 left, pin 3 lower). The current PCB footprint uses oval drills/lands that have not been qualified against the manufacturer's recommended elongated plated slots. Do not change or release J1 without official CAD or a physical sample and a verified hole/slot fit.
- Manufacturer datasheet (dated 24 July 2025): https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- Manufacturer mechanical drawing: https://jp.sameskydevices.com/product/resource/pj-202ah.pdf#page=2
- JLCPCB listing for C7435395: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395 — current page snapshot shows US$1.306 at quantity one and 136 listed in stock; this stock is for JLCPCB assembly and cannot be shipped separately. Price/stock can change.
- AMPUL AM4262 remains a nominal 8 V DC / 1 A / centre-positive / 5.5 × 2.1 mm adapter candidate at €5.86, but regulation tolerance, ripple, exact tip polarity/fit evidence and Singapore delivery/landed cost are not qualified. Continue current-limited 8.0 V bench-supply bring-up.

## Keycaps and workbook
- Yuzu custom 1U keycaps remain a candidate: 20 pieces estimate US$22 before shipping. Exact legends, artwork proof, profile, installed clearance and Singapore checkout/import total remain open.
- GitHub contains three workbook paths. `purchasing/6502_RevP_Order_and_Inventory.xlsx` and `release/04_order_pack/6502_RevP_Order_and_Inventory.xlsx` have the same Git blob SHA `ac51710957771ad2c7ca1d36761f1723759b03bb`. `release/01_manufacturing/6502_RevP_Order_and_Inventory.xlsx` has that same blob. `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx` differs (blob SHA `8882f71c2661d65585a533c9dae72e02d5d97286`). Workbook contents and sheet-level version differences were not inspected; do not assume which copy is canonical or edit one until reconciled. The active PCBKit manufacturing folder has no current workbook.

## Enclosure
Separate PCBKit enclosure project `pd3g6keqbojt7i36j`:
- `board.kicad_pcb` and `authoritative_board.kicad_pcb` SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- `active_board_RevP_2026-12-25.kicad_pcb` SHA-256: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- Saved manifest uses PETG and board source hash `dff3cb57...`; saved result is 28 checks passed / 0 failed. Neither board snapshot matches active PCB hash `b3192b4f...`.
- Model predicts U10 board hotspot 91.8 °C against an 85 °C model limit, MC33282 heatsink envelope 90 °C, and PETG base 63 °C against 70 °C reference. These are model estimates, not measured temperatures.
- Existing STL/3MF/STEP outputs are historical for the stale PETG source and must not be printed as current Rev P enclosure outputs. Build123d 0.15.0 is available; CadQuery and OCP are absent. No enclosure rebuild was attempted.

## GitHub source archive and disposition
- GitHub `hardware/kicad/source/README.md` says the compressed KiCad source was refreshed 8 December 2026. That predates the 25 December PJ-202AH revision and does not contain the verified active PCBKit source hash. Do not use that archive for manufacturing until regenerated and hash-verified.
- Latest GitHub `main` commit before this audit: `fb4a5d35af1f1ab60d5ea381c68e1f8782df4cf7`.
- No electrical design, footprint, BOM quantity, order quantity, Gerber, workbook or enclosure geometry was changed in this audit.

**Disposition: FABRICATION HOLD.** Remaining gates: J1 plated-slot qualification; exact active-source synchronization to GitHub; enclosure rebase and thermal/fit checks; review of all 116 THT placements and factory preview; exact adapter qualification; keycap proof and clearance; workbook reconciliation; and first-article electrical, thermal and mechanical testing. No orders, payments, factory uploads or paid print jobs were made.
