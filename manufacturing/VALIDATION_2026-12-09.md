# Rev P live verification — 9 December 2026

## Source reviewed
PCBKit project `pvooy7m2oxmlqdp6v`, authoritative root files `board.kicad_pcb` and `board.kicad_sch`. The project computer was reachable and both checks were run against those explicit files.

## Fresh KiCad checks
- PCB DRC: **zero violations and zero unconnected pads**.
- PCB/schematic connected-pad comparison: no net mismatches. Four PCB-only footprints are H1–H4 at the enclosure mounting locations; these are intentional mechanical holes.
- Schematic ERC: **zero violations**.
- This supersedes the older saved `board-drc.rpt` / `board-erc.rpt` configuration-warning snapshots; the live checker used the project's configured local libraries.

## Fresh fabrication export
Generated directly from the checked root PCB on 9 Dec 2026:
- 2 copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerbers.
- 1,012 plated holes (including 3 slots); 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 BOM lines.
- 46/112 parts have no JLCPCB part number. This is **bare-board fabrication only**, not turnkey assembly.
- Factory must inspect placement rotations and component previews before any assembly quote.

Download (temporary, generated 9 Dec; available for one week): https://pcbkit.io/api/downloads/2f546c05-24d7-4913-9797-f22d16e5d2dd/board-fab.zip

SHA-256 of downloaded ZIP: `fe42a054fd719f613432d3c3d848967baa3511cc2b1f5c5da59dc54cf10f8685`.

## Important stale-file warning
The older checked-in `manufacturing/PICKPLACE_ALL_FRONT.csv` is dated 1 Dec and labels SW17–SW20 as RESET/GO/STEP/EXAM. The current board and fresh factory BOM identify them as **Key R, Key G, Key S, Key X**. Do not use the older pick-and-place CSV for ordering or assembly. The new export's CPL is reference/coordinate-only and its BOM has the current key names.

The current root BOM and procurement sheets should be regenerated/reconciled from the live schematic before they are treated as a final purchasing pack. The fresh factory BOM and CPL are contained in the ZIP above; no manually edited label substitutions were made.

## Fresh physical-model risks
PCBKit heat analysis at 50 °C still air predicts 93.2 °C board temperature under U10 (L7805), above the model's 85 °C board limit. The heatsink outer surface is also predicted around 93 °C in the modeled case. This needs a measured first-board temperature test; the regulator junction will be hotter than its board pad.

The +5 V supply-impedance model peaks at 3.2 Ω near 37.6 MHz at U6, versus a 1.64 Ω target. A modeled 152 mA step corresponds to 487 mV movement. Several logic IC bypass capacitors are 8–28 mm from their loads. Measure 5 V ripple at MAX7219 U6 under full display load before deciding on any copper or decoupling revision.

## Enclosure
Existing generated outputs include base/top STL and STEP plus two 3MF plates. The prior enclosure report records 36/36 CAD checks passing and 2.50 mm minimum roof-to-heatsink clearance. This is CAD verification only; check actual heatsink, fasteners, display heights and printed ASA dimensions on the first assembly.

## Procurement still open
- Adapter: no exact verified SKU yet. Required regulated 8 V DC, 1 A minimum, centre-positive, 5.5 mm OD × 2.0 mm ID plug for CUI PJ-102A. Do not substitute 2.1 mm or 2.5 mm plugs.
- Keycaps: legend set is 0–9, A–F, R/G/S/X. A specific 20-piece 1U MX-cross-stem kit and its full contents/price are not yet verified.
- Switch feel remains provisional; CHERRY MX2A-11NW is the current candidate.
- 46/112 components lack JLCPCB part numbers; bare-board route is available, turnkey assembly is not established.

## Disposition
**First-prototype candidate only; not production-approved.** Do not order until the temporary Gerber archive has been inspected in the factory preview and the purchasing documents are reconciled. First-article tests must include regulator/heatsink temperature, +5 V ripple, CPU/ACIA clocks, UART, keypad, MAX7219 and EEPROM timing/readback.

No purchase, payment, or irreversible action was made during this verification.
