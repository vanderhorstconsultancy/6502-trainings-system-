# Rev P fresh verification and procurement review — 11 Dec 2026, 09:13 SGT

## Scope
- PCBKit active project: `pvooy7m2oxmlqdp6v`.
- Explicit root files: `board.kicad_sch` and `board.kicad_pcb`; archived trials were not checked.
- GitHub branch: `main`. This report records the PCBKit workspace and does not claim that its binary design files were synchronised to GitHub.

## Fresh KiCad checks
- Schematic syntax: clean; ERC: zero violations.
- PCB syntax: clean; DRC: zero violations; zero unconnected pads.
- Schematic/PCB comparator reports only four extra PCB footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6) mm. These are the four intentional mounting-hole footprints.

## Fresh enclosure check
- Active-board enclosure check: all 36 checks pass.
- Board: 240 x 200 x 1.6 mm; four 3.2 mm mounting holes.
- ASA base: 245.7 x 205.7 x 14.1 mm; ASA top: 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm build envelope and are closed solids.
- Largest overlap: 0.0000 mm3. Minimum clearance: 2.50 mm from top to Aavid 523002B00000G heatsink.
- Standard 18 mm 1U cap clearance passes. Physical print strength, dimensional tolerance, insert retention and heatsink attachment remain untested.

## Fresh fabrication export
- [board-fab.zip](https://pcbkit.io/api/downloads/c18df041-9a6a-4aff-951a-219ea0e87f2b/board-fab.zip) — temporary link, expected to remain available about one week.
- Two copper layers, 240.0 x 200.0 mm, closed outline, 10 Gerber files.
- 1,012 plated holes (including 3 slots), 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 BOM lines / 112 schematic parts.
- 46/112 parts lack JLCPCB/LCSC part numbers. Bare-board quotation/review only; not turnkey assembly. Inspect factory placement and drill preview before any order.

## Fresh thermal and PDN models
- Heat model: U10 ST L7805ABV board temperature 93.2 C at 50 C still-air ambient, above the model's 85 C reference limit; estimated U10 dissipation 1.13 W. The model says the regulator junction is hotter than the board beneath it; junction temperature is not established. Heatsink exterior model maximum is about 93 C.
- PDN model: +5 V peak 3.2 ohm at 37.6 MHz at U6 versus 1.64 ohm target (1.9x). A modelled 152 mA U6 step corresponds to 487 mV. C29 loop estimate 4.6 nH; U13 nearest +5 V bypass is 28.4 mm away, U3 13 mm, U9 10.8 mm, U1 9.39 mm.
- These are model outputs, not physical measurements. User has previously accepted the 5 V distribution concern for first-prototype evaluation. Measure +5 V ripple at U6 under full display load and record it; measure regulator, heatsink and case temperatures under representative load. Do not treat this as production sign-off.

## Procurement review
- DC input requirement remains regulated 8 V DC, at least 1 A preferred, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A J1. A fresh Singapore supplier search did not verify an exact adapter SKU. Common 5.5 x 2.1 mm offerings are not substitutes without plug-fit verification. 9 V remains a fallback only after thermal/headroom review.
- Keypad is 4 x 5, twenty 1U Cherry-MX-cross caps with legends `0–9, A–F, R, G, S, X`. Thockfactory's custom Cherry MX 2.0S kit is listed at SGD-equivalent checkout selection price US$103.99 for 109 caps and allows custom legends, but is not a cost-effective confirmed 20-cap kit; Diykeycap advertises custom PBT Cherry-profile dye-sublimated caps but no verified 20-piece quote was available. No exact set is selected.
- The 7 Dec price snapshot is stale for current checkout decisions. No supplier prices were copied into the BOM or workbook because no new exact-MPN quote was verified.

## Disposition
- Fresh ERC, DRC, enclosure and fabrication export checks pass for the active PCBKit root files.
- Bare-board first-prototype candidate only; not production-approved and not turnkey assembly-ready.
- Open purchasing items: exact regulated adapter SKU and exact 20-cap 1U set/price. Open physical validation: regulator thermal margin, +5 V ripple, actual case/heatsink fit and full functional bring-up.
- No orders, payments or external purchases were made.
