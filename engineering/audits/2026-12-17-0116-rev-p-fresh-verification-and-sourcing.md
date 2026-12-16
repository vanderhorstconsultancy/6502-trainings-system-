# Rev P engineering verification — 17 December 2026, 01:16 SGT

## Source review
- GitHub `main` head before this note: `8f156762769c41cec35a4a8ab4f2c957e7339902`.
- PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- PCBKit project inventory lists 148 board files. All checks below explicitly target the active root `board.kicad_pcb`, not an archive.
- The PCBKit working directory is not a Git checkout; do not infer it is byte-identical to repository files.

## Fresh PCBKit checks
- `board.kicad_pcb`: syntax clean; KiCad DRC reports no violations and nothing unconnected.
- Schematic/PCB comparison reports exactly four extra footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the four intended mechanical mounting holes; retain/document them.
- `board.kicad_sch`: syntax clean; KiCad ERC reports no violations.
- Explicit enclosure check against `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Active board 240 × 200 × 1.6 mm. Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit 256 mm printer envelope. Zero overlaps (largest 0.0000 mm³), minimum top-to-heatsink clearance 2.50 mm. ZIF lever, all eight display sightlines, J3/J4/JP1 access, 1U keycap clearance, barrel plug, SW21 and M3 hardware/assembly checks pass. CAD only; physical print, fit and strength not tested.

## Fresh heat and PDN analysis
- U10 L7805ABV: modelled **board temperature beneath U10 is 93.2 °C** at 50 °C still-air ambient; the board limit is 85 °C. Estimated dissipation is 1.13 W. The model explicitly says junction temperature is higher than the board by power × junction-to-board thermal resistance. Do not describe 93.2 °C as measured regulator or heatsink temperature.
- +5 V at U6 MAX7219: modelled impedance peak 3.2 Ω at 37.6 MHz versus 1.64 Ω target (1.9×); a modelled 152 mA step corresponds to 487 mV. C29 loop is 4.6 nH and resonates around 50 MHz.
- Additional modelled bypass distances: U13 28.4 mm, U3 13 mm, U9 10.8 mm, U5 9.94 mm, U1 9.39 mm, U7/U8 8.39 mm. The analysis assumes component loads and a lumped rail model; these are not oscilloscope or thermocouple measurements.
- No PCB copper, components or routing changed. First-article thermal and ripple measurements remain mandatory. If corroborated, make a reviewed power/decoupling revision rather than patching this board without full reroute and recheck.

## Current sourcing review (web checked 17 Dec 2026)
### Keycaps
- Krome direct Cherry text product page shows £3.00 each: 1U PBT, Cherry MX-style stem, UV-printed text, selectable R1–R4. Twenty at the direct displayed price = £60 before shipping/tax/import. It states mock-up in 1–3 working days, then production/dispatch aim 5–7 working days after approval; custom designs are non-returnable.
- Krome collection currently shows the same Cherry text product at £3.60; price discrepancy unresolved. Do not enter £60 as a landed or confirmed order price.
- Direct page: https://www.kromekeycaps.com/products/create-your-own-custom-cherry-text-keycap
- Collection: https://www.kromekeycaps.com/collections/cyo-individual-keycaps
- Uniform R3 across all 20 is a proposed proof request only, not user-approved. Required 4 × 5 legends exactly: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Obtain artwork proof before order.
### Adapter
- Requirement remains regulated 8 V DC, ≥1 A, centre-positive, 5.5 mm OD × 2.00 mm ID for unchanged CUI PJ-102A. 9 V is fallback only after headroom/thermal review.
- New search found 8 V/1 A units with 5.5 × 2.1 mm plugs (AMPUL AM4262 and SLLEA), so they are explicitly incompatible; no exact 2.0 mm Singapore-stocked SKU qualified.
- AMPUL example: https://ampul.eu/en/adapter-power-supply/3857-power-supply-socket-8v-1a-55x21mm
- Keep adapter procurement HOLD; do not use a 2.1/2.5 mm plug or alter J1.
### U5 socket
- E-TEC LOP-624-S083-95 datasheet/catalog specifies standard Ø0.8 mm PCB holes; 24 contacts, 2.54 mm pitch, 15.24 mm row spacing. Enrgtech listing is a tube of 18 at £5.05 each (£90.90 ex VAT), pre-order, no Singapore landed quote. Dimensionally promising, not a single-quantity/landed-cost solution.
- Datasheet: https://www.e-tec.cn/documents/catalogs/IC-10.pdf#page=19
- Enrgtech listing: https://enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
- Keep existing 0.80 mm drill; no hole enlargement and no unqualified socket substitution.

## Release / purchasing disposition
- Electrical CAD checks and enclosure CAD checks pass for the active PCBKit root files.
- Bare-board export recorded in prior audit; factory assembly remains incomplete (46/112 placement codes missing) and factory placement/rotation preview remains outstanding.
- Purchasing workbook/BOM/order lists are not modified: adapter, U5 landed cost and keycap proof/price are unresolved. Preserve dated historical order-pack files until a controlled reconciliation is possible.
- Thermal/PDN simulation risks, physical thermal/ripple, clock/UART/EEPROM functional tests and enclosure print/fit/strength tests remain open.
- **Disposition: controlled first-prototype candidate only; not order-ready for turnkey assembly and not approved for manufacture.** No orders, payments or irreversible external actions.
