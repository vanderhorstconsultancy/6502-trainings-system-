# Rev P fresh hardware verification — 11 Dec 2026, 08:20 SGT

## Scope and exact active project
- PCBKit project: `pvooy7m2oxmlqdp6v` — 6502 Hexadecimal Microcomputer Trainer, Single Board Rev P.
- Active root files checked: `board.kicad_sch` and `board.kicad_pcb`; not archived board trials.
- GitHub backup branch: `main`. This audit records the PCBKit workspace result; it does not claim that the PCBKit files were copied into GitHub.

## KiCad checks
- Schematic syntax: no problems; ERC: no violations.
- PCB syntax: no problems; DRC: no violations; nothing unconnected.
- Schematic/PCB comparison reports four extra PCB footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the four intentional mounting-hole footprints. No other differences were reported.
- KiCad custom-library configuration warnings are not electrical/clearance violations; retain the project's local `parts` library configuration when opening elsewhere.

## Enclosure
- Explicit active-board enclosure check: ALL 36 CHECKS PASS.
- Board: 240 × 200 × 1.6 mm; four 3.2 mm mounting holes.
- ASA base: 245.7 × 205.7 × 14.1 mm; ASA top: 250 × 210 × 40 mm; both fit 256 × 256 × 256 mm build envelope and are closed solids.
- Largest overlap: 0.0000 mm³. Minimum listed clearance: 2.50 mm, top to Aavid 523002B00000G heatsink.
- Keycaps: clearance check is for standard 18 mm 1U caps. CAD checks do not certify print strength, tolerances, or physical heatsink mounting.

## Fabrication export
- Fresh KiCad export: [board-fab.zip](https://pcbkit.io/api/downloads/26f5c86d-15a5-4b39-8535-7480664c007e/board-fab.zip) (temporary link, expected to expire after about one week).
- Two copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerber files.
- 1,012 plated holes (including 3 slots), 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 BOM lines / 112 schematic parts.
- 46/112 parts lack JLCPCB/LCSC part numbers. This export is suitable for bare-board quotation/review, not turnkey assembly. Inspect factory placement preview before any order.

## Thermal and power-integrity models
- Heat model: U10 L7805ABV board temperature 93.2 °C at 50 °C still-air ambient; model limit 85 °C; estimated U10 dissipation 1.13 W. Modelled heatsink exterior maximum is about 93 °C. Junction temperature is not established by the board-temperature result.
- PDN model: +5 V peak 3.2 Ω at 37.6 MHz at U6 versus 1.64 Ω target (1.9×). Modelled 152 mA load step corresponds to 487 mV. C29 loop estimate 4.6 nH; several bypass capacitors are distant from loads (e.g. U13 28.4 mm, U3 13 mm).
- These are model outputs, not measured behaviour. User previously accepted the PDN concern for first-prototype evaluation; measure +5 V ripple at U6 under full display load and record it. Measure regulator/heatsink/case temperatures under representative load. Do not treat this as production sign-off.

## Procurement and release
- Keypad legend/layout remains 4 × 5: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`; all 20 caps must be 1U and MX-cross compatible. Exact set/profile/price not verified.
- J1 is CUI PJ-102A, requiring 5.5 mm OD / 2.0 mm ID, centre-positive plug. External adapter SKU remains unresolved: regulated 8 V DC, at least 1 A preferred; 9 V only after headroom/thermal review. Do not substitute 5.5 × 2.1 mm without confirming fit.
- No fresh supplier price snapshot was obtained in this run; do not present old prices as current.
- Disposition: first-prototype bare-board candidate only; not approved for production. No orders or payments were made.
