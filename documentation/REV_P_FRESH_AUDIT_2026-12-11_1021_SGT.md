# Rev P fresh verification and sourcing review — 2026-12-11 10:21 SGT

## Scope and baseline
Reviewed PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P) and GitHub `main`. PCBKit project directory is a separate workspace, not a Git checkout. Active files checked explicitly: `board.kicad_sch` and `board.kicad_pcb`; archived trials were not used as the active design.

Active root file SHA-256:
- `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`

## Fresh KiCad checks
- Schematic syntax: clean.
- Schematic ERC: zero violations.
- PCB syntax: clean.
- PCB DRC: zero violations; nothing unconnected.
- Schematic/PCB comparison: four extra PCB footprints only, H1–H4, at (6,194), (229,6), (6,6), (229,194) mm. These correspond to the four mechanical mounting holes; confirm they remain intentional in release review.

## Fresh enclosure check
Active board: 240.0 × 200.0 mm, 1.6 mm thick; four 3.2 mm mounting holes. ASA FDM two-piece case. All 36 checks pass:
- Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit 256 mm printer envelope.
- 135 board solids have known heights; 10 enclosure parts checked; maximum detected overlap 0.
- Minimum top-to-Aavid 523002B00000G heatsink clearance: 2.50 mm.
- 1U keycap clearance, ZIF lever access, all eight display sight lines, connectors, barrel plug, inserts and M3 × 8 screws pass CAD checks.
This is geometric CAD validation only; not a physical print, fit, strength or impact test.

## Fresh fabrication export
PCBKit exported `board-fab.zip`:
https://pcbkit.io/api/downloads/b822c7d5-0623-4dad-ba82-ec741aea4308/board-fab.zip

Export reports:
- 2 copper layers; 240.0 × 200.0 mm; closed outline; 10 Gerbers.
- 1,012 plated holes (3 slots); 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 grouped BOM lines.
- 46 of 112 parts have no JLCPCB/LCSC part number. Bare-board fabrication plus manual component sourcing only; not turnkey assembly.
- Factory placement/rotation preview still requires manual inspection before ordering.
Temporary download link; expected to remain available for about one week from export.

## Fresh thermal and PDN analysis
Thermal model:
- U10 L7805ABV board temperature 93.2 °C in 50 °C still air, above the model's 85 °C reference limit.
- U10 estimated dissipation 1.13 W; regulator junction temperature is not established by the board-temperature result.
- This is a model, not a physical measurement. Measure regulator/heatsink/case temperatures on the first article and review input-voltage/current assumptions.

PDN model:
- Summary reports +5 V peak 3.2 Ω at 37.6 MHz at U6 against 1.64 Ω target, 1.9× target; modelled 152 mA step corresponds to 487 mV.
- The returned sampled curve separately lists +5 V as 2.32 Ω at 100 MHz. These are not contradictory if the maximum is at 37.6 MHz, but the summary peak and sampled points must not be conflated.
- C29 loop estimate 4.6 nH; nearest +5 V bypass distances include U1 9.39 mm, U7/U8 8.39 mm, U9 10.8 mm, U3 13 mm, U13 28.4 mm.
- Model assumptions include lumped rail model, component power/load assumptions and no measured transient data. Validate 5 V ripple at U6 and other loads with an oscilloscope under worst-case display/keypad/serial activity.

## Procurement findings — no selection or purchase made
- Adapter requirement remains regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug. The current RS Singapore catalogue search surfaced many common 2.1 mm plug adapters, not a verified exact match. Do not substitute 2.1 mm. Adapter SKU, price and stock remain unresolved.
- Thockfactory NovelKeys NK20 custom set is listed at US$18.99, but its specified 20-key layout contains 2U keys; it is not a fit for the required 20 × 1U layout.
- Thockfactory Cherry MX 2.0S set is listed at US$103.99 but is a 109/110-key full-size set with non-1U keys; not a confirmed economical 20-key solution.
- Required key legends/layout: 20 individual 1U keys, 4 × 5 arrangement, legends 0–9, A–F, R, G, S, X. Exact product, stem compatibility and delivered price remain unverified.

## Release disposition
First-prototype candidate only; not production-approved. No PCB/schematic/BOM/workbook/order-list changes were made in this run. No order, payment or irreversible external action was made. Outstanding: exact adapter; exact 20 × 1U keycap sourcing; 46 assembly part numbers if turnkey assembly is desired; factory placement preview; physical thermal, 5 V ripple, clock/UART, keypad/display and EEPROM timing/readback tests.
