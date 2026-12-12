# Rev P active-root verification — 12 Dec 2026, 13:18 SGT

## Source identity
- Active PCBKit project: `pvooy7m2oxmlqdp6v`.
- Explicit root source files: `board.kicad_sch` SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Project contains 148 PCB files; all checks and export in this audit explicitly targeted root `board.kicad_pcb`, not an archived trial.

## Fresh checks
- PCBKit schematic check: no syntax problems; zero ERC violations.
- PCBKit PCB check: no syntax problems, zero DRC violations and nothing unconnected. Netlist parity reports only H1–H4 as extra PCB footprints; these are the four intentional mounting holes at (6,6), (229,6), (6,194), (229,194) mm.
- Active-board enclosure check: 36/36 pass. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both within 256 mm printer envelope. Zero overlaps; minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. This remains CAD-only evidence, not print fit, strength or thermal certification.

## Fresh physical model
- Thermal model: U10 L7805 board temperature 93.2 °C at 50 °C still-air scenario, 1.13 W dissipated; model threshold 85 °C. The heatsink exterior model also reaches approximately 93 °C. This is a significant first-article risk; verify regulator case/tab and nearby PCB temperatures under actual load before extended use.
- +5 V PDN: U6 MAX7219 peak 3.2 Ω at 37.6 MHz versus 1.64 Ω target (1.9×); estimated 152 mA step produces 487 mV. C29 resonates near 50 MHz; several logic-device bypass capacitors are 8–28 mm away. This is a model, not measured ripple. User previously accepted evaluating this on the first prototype; measure ripple directly at U6 with all display segments lit.

## Fresh manufacturing export
- PCBKit generated `board-fab.zip`: https://pcbkit.io/api/downloads/415becbe-a49d-4701-9178-73fd56ea0b76/board-fab.zip (temporary one-week link from 12 Dec 2026).
- 2 copper layers; 240 × 200 mm; closed outline; 10 Gerbers.
- 1,012 plated holes including 3 slots; 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 BOM lines.
- 46/112 components lack JLCPCB/LCSC part numbers. This is a bare-board fabrication package with manual component sourcing, not a turnkey assembly package.
- JLCPCB placement/rotation preview remains mandatory before any order. Export generation is not a factory acceptance or order.

## Procurement audit
- Workbook `purchasing/6502_RevP_Order_and_Inventory.xlsx` has six sheets: Current PCB BOM, Mouser Search, Other Suppliers, Inventory Check, Read Me, Assembly Socket BOM. Current BOM and sourcing CSVs each contain 112 component rows plus header; assembly socket BOM has eight line entries including owner-supplied U3 ZIF. No workbook or BOM quantities were changed because no new exact compatible part/price was proven.
- Keycap listing: Ktechs White on Black with Sublegends is listed at S$35, 143 keys, Cherry profile, PBT dye-sublimation, and Korean/Japanese/Arabic sublegend variants. This supports it as a candidate full set, but the listing does not expose a key-by-key 1U legend/kit map in the retrieved product data. Required English legends are 0–9, A–F, R, G, S, X. Exact variant and all 20 1U keys still require confirmation; do not mark approved or buy.
- Adapter remains unresolved. Requirement is regulated 8 V DC, ≥1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for CUI PJ-102A. Searches returned no verified exact SKU. 5.5 × 2.1 mm or 2.5 mm plugs are not approved substitutes.
- U5 remains CNC Tech 245-24-1-06 / DigiKey 1175-1480-ND candidate; pitch and row spacing match, but termination post diameter has not been verified against 0.8 mm PCB drill. Do not approve until drawing confirms it.

## Disposition
First-prototype candidate only; not production-approved and not turnkey-assembly-ready. No PCB/schematic geometry, BOM quantities, purchasing workbook, or order list was changed. No purchase, payment, or external irreversible action was made. Physical first-article checks remain required for clocks, UART, keypad, display, EEPROM timing/readback, 5 V ripple and regulator/heatsink temperature.
