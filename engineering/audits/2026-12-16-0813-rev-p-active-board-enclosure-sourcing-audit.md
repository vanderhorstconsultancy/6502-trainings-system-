# Rev P engineering audit — 16 Dec 2026, 08:13 SGT

## Source state reviewed
- GitHub main HEAD before this audit: `fdf2d3f0f1b90e6146ed0731a99fb728327b8d39`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, 6502 Hexadecimal Microcomputer Trainer — Single Board Rev P. Older projects and archived/alternate boards were not used.
- Active root hashes: `board.kicad_sch` SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `DESIGN.md` SHA-256 `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.

## Fresh active-board verification
- Explicit schematic check: syntax clean; KiCad ERC reports zero violations.
- Explicit PCB check: syntax clean; KiCad DRC reports zero violations and nothing unconnected. PCBKit wrapper still returns a comparator error for exactly four PCB-only mounting footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. Treat electrical DRC as clean; full schematic/PCB footprint comparator is not clean.
- Explicit enclosure check against `board.kicad_pcb`: ALL 36 checks PASS. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm envelope. Zero overlaps; minimum top-to-Aavid 523002B00000G clearance 2.50 mm; ZIF lever, eight display sight lines, connectors, barrel plug, 1U key clearance, reset pin and M3 inserts/screws pass. CAD only; print tolerance, strength, airflow and real heatsink mounting remain untested.
- Fresh heat/PDN analysis: U10/ST L7805ABV dissipates 1.13 W; board beneath U10 reaches 93.2 °C at 50 °C still-air scenario (model reference 85 °C); modelled heatsink warmest surface about 93 °C. +5V at U6/MAX7219 peaks 3.2 Ω at 37.6 MHz versus 1.64 Ω target; modelled 152 mA step corresponds to 487 mV. Nearest decoupling distances include U13 28.4 mm, U3 13.0 mm, U5 9.94 mm, U1 9.39 mm. Simulation only; physical thermal and full-display-load ripple measurements remain release blockers.

## Purchasing consistency
- Four current six-sheet workbooks were rehashed and opened with openpyxl. All byte-identical SHA-256: `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`. Paths: `purchasing/6502_RevP_Order_and_Inventory.xlsx`, `release/01_manufacturing/6502_RevP_Order_and_Inventory.xlsx`, `release/04_order_pack/6502_RevP_Order_and_Inventory.xlsx`, `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx`. Each contains six sheets: Current PCB BOM, Mouser Search, Other Suppliers, Inventory Check, Read Me, Assembly Socket BOM. GitHub binary workbook sync remains outstanding.
- U5 remains HOLD. E-TEC LOP-624-S083-95 is the best technical candidate documented so far (24-way THT, 15.24 mm row spacing, 2.54 mm pitch, manufacturer-recommended 0.8 mm drill), but Enrgtech's tube MOQ is 18 at £5.05 each (£90.90 before VAT); RS Singapore unavailable/removal. Do not buy MOQ without owner acceptance or find a one-piece source. CNC Tech 245-24-1-06 remains rejected; do not enlarge the 0.80 mm drill.
- Keycaps: a more economical Krome custom OEM text-only listing currently shows £3 per 1U PBT key, Cherry MX-style compatible, R1–R4 selectable, UV-printed custom text. Arithmetic for 20 keys is £60 before shipping/tax. This is a candidate, not approved: obtain a 20-legend proof, confirm chosen row/profile matches the case/switch geometry, and get Singapore landed cost. The separate image/design builder lists £9.60 each (£192/20), so use the text-only SKU for price comparison, not the image builder. Required legends remain exactly `0–9, A–F, R, G, S, X`; exactly 20 x 1U; no Shift key or extra legends.
- Adapter remains unresolved: active design specifies regulated 8 V DC preferred, 9 V only after loaded headroom/thermal review, at least 1 A, centre-positive, exact 5.5 mm OD x 2.0 mm ID plug for CUI PJ-102A. Fresh RS Singapore and 7-Star catalogue results show common 2.1 mm plug models, not a fully verified match. Do not use 12 V or force a 2.1/2.5 mm plug. Confirm Singapore controlled-goods compliance for the exact adapter SKU before purchase.

## Documentation synchronization
- Local PCBKit `documentation/ASSEMBLY_CHECKLIST.md` was stale: it instructed normal 9 V operation and a 9 V first power-up. Corrected only those two lines to match the authoritative root `DESIGN.md` and GitHub checklist: regulated 8 V preferred, >=1 A, centre-positive, exact PJ-102A 5.5 x 2.0 mm plug; 9 V fallback only after headroom/thermal review; no 12 V or 2.1/2.5 mm plug. First power-up uses current-limited qualified 8 V. Verified file SHA-256: `9ecd8c1b3aaa4751de600bfe1d18aa29995c9e7ee2f2dab618264528cd55def6`.
- GitHub `documentation/ASSEMBLY_CHECKLIST.md` already contained the correct 8 V instructions at this run; no GitHub checklist edit was necessary.
- Root `DESIGN.md` current summary and README state 8 V preferred / 9 V conditional fallback. Historical dated notes include an older 9 V instruction; treat that line as historical, not the active input requirement.

## Still open / release disposition
- Resolve U10 thermal performance and +5V PDN; physical measurements required.
- Resolve the four intended PCB-only mounting-hole comparator differences or explicitly document comparator policy, without deleting mounting holes.
- Resolve project-local footprint-library warnings on the target KiCad installation (prior local CLI had 23 ERC / 22 DRC configuration warnings even though PCBKit's current explicit checks report zero violations).
- Qualify U5 one-piece procurement; qualify exact adapter and keycap proof/landed price.
- 46 of 112 factory placements still lack factory part codes; placement/rotation preview and refreshed manufacturing export remain outstanding.
- Print and physically inspect the ASA enclosure; perform first-article clocks, UART, keypad, display, EEPROM timing/readback, rail ripple and thermal tests.
- No BOM, inventory, order-list or workbook data was changed because no candidate passed all qualification gates. No fabrication export, orders, payments, supplier contact or print job was initiated.

**Disposition: first-prototype engineering candidate only; not approved for manufacture or ordering.**
