# Rev P engineering audit — 16 December 2026, 04:14 SGT

## Scope and source review
Reopened GitHub `main`, the live status, assembly checklist, and PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P). The active PCBKit root files are `board.kicad_sch`, `board.kicad_pcb`, and `DESIGN.md`; older candidate/archived boards were not used.

Active root SHA-256:
- schematic: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- PCB: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- DESIGN.md: `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`

PCBKit workspace is not a Git repository. No electrical, mechanical, BOM or purchasing source files were changed in this run.

## Fresh electrical checks
- PCBKit explicit schematic check: no syntax problems; KiCad ERC reports no violations.
- PCBKit explicit `board.kicad_pcb` check: no syntax problems; KiCad DRC reports no violations and nothing unconnected.
- Cross-file parity still reports exactly four PCB-only footprints: H1–H4, the four intended mechanical mounting holes at (6,194), (229,6), (6,6), and (229,194) mm. Electrical DRC is clean; the comparator is not clean until these intentional mechanical-only items are documented/handled.
- Independent local KiCad CLI runs returned ERC 0 errors / 23 warnings and DRC 0 unconnected items / 22 warnings. The warnings are footprint-library configuration warnings because the local CLI configuration does not enable the project-local `parts` library. PCBKit's own explicit checks report no design violations. Resolve or document the local library table/configuration on the target factory/assembler KiCad installation; do not mislabel these configuration warnings as electrical faults.

## Fresh enclosure check
Explicit check of active `board.kicad_pcb`: ALL 36 checks PASS.
- Board: 240.0 x 200.0 x 1.6 mm.
- ASA base: 245.7 x 205.7 x 14.1 mm; top: 250.0 x 210.0 x 40.0 mm. Both fit a 256 x 256 x 256 mm printer envelope.
- Zero overlaps; all 135 board solids have known height.
- Minimum roof-to-Aavid 523002B00000G heatsink clearance: 2.50 mm.
- ZIF lever, eight display sight lines, connectors, barrel plug, 1U key clearance, reset access, M3 inserts/screws and assembly sequence pass CAD checks.
This is CAD evidence only; print tolerance, strength, real assembled fit, airflow and heatsink mounting remain untested.

## Fresh heat and PDN analysis
Explicit analysis of `board.kicad_pcb`, normal detail:
- U10 ST L7805ABV dissipates modelled 1.13 W; board beneath U10 reaches 93.2 °C in the 50 °C still-air case, above the solver's 85 °C board reference. Modelled Aavid heatsink outer surface reaches about 93 °C. This is a model, not junction/case measurement.
- +5 V at MAX7219 U6 peaks at 3.2 Ω at 37.6 MHz against a 1.64 Ω target (1.9×); a modelled 152 mA load step corresponds to 487 mV.
- Nearest +5 V decoupler distances flagged: U1 9.39 mm, U8 8.39 mm, U9 10.8 mm, U7 8.39 mm, U13 28.4 mm, U3 13.0 mm, U5 9.94 mm.
Keep thermal and PDN as first-article measurement risks. Measure regulator/heatsink/PCB/case temperatures and U6 rail ripple at full display load; do not infer physical pass from the model.

## Sourcing and purchasing
- Adapter requirement from active root DESIGN.md and schematic: regulated 8 V DC preferred, 9 V fallback only after loaded headroom/thermal review, at least 1 A, centre-positive, exact 5.5 mm OD x 2.0 mm ID plug for CUI PJ-102A. No exact Singapore product was qualified in this search. Fresh listings include Unicell 9 V/1 A at S$10.17 with a 5.5 x 2.5 mm plug, and Soundteoh universal unit at S$24.50 sold out with selectable 3/4.5/5/6/7.5/9/12 V (no 8 V); neither matches. Do not substitute 2.1/2.5 mm plugs or 12 V. Singapore CPSO classifies AC adaptors as controlled goods; verify the exact model's local registration/compliance evidence before purchase.
- Keycaps: fresh Ktechs collection is a Singapore keycap shop but did not prove a purchasable exact 20 x 1U configuration/legend map. Thockfactory custom YMDK SP64 listing is S$60.99, 66-key ANSI/Cherry with mixed sizes including 2U and 2.75U; not a direct fit for this all-1U keypad. No candidate promoted to the BOM. Required exact legends remain 0–9, A–F, R, G, S, X; exactly 20 x 1U; no Shift or extra legend.
- U5 DIP-24 wide through-hole socket remains HOLD: ARIES 24-6554-11 post diameter/finished-hole compatibility with existing 0.80 mm drill is not established. CNC Tech 245-24-1-06 remains rejected; do not enlarge the drill.
- Four local six-sheet purchasing workbooks rehashed byte-identical: SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`. GitHub binary workbook synchronization remains outstanding. No workbook or order-list edit was justified.

## Disposition
First-prototype engineering candidate only; not manufacturing-approved. Remaining gates include adapter, U5 socket, exact 20-keycap proof, factory Gerber/placement preview and missing factory part codes, local KiCad footprint-library configuration, thermal/ripple bench measurements, EEPROM timing/readback, and physical enclosure fit/strength. No orders, payments, supplier contact, print jobs or irreversible changes were made.
