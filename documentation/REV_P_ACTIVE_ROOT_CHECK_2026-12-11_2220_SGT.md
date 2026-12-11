# Rev P active-root verification — 11 Dec 2026, 22:20 SGT

## Scope and identity
Reviewed the current PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P), the GitHub `main` README and status file, and the active root KiCad files. The active source hashes remain:
- `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`

## Native KiCad checks
- Schematic: no syntax problems; KiCad ERC reports no violations.
- PCB: no syntax problems; KiCad DRC reports no violations and nothing unconnected.
- Schematic/PCB comparison reports four extra PCB footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These correspond to the four board mounting holes and are documented as intentional mechanical-only footprints.
- A combined shell invocation timed out after the schematic report; checks were therefore repeated through PCBKit's per-file native check. No design files were changed.

## Enclosure
Fresh check of `board.kicad_pcb`: **ALL 36 CHECKS PASS**.
- Board: 240 × 200 mm, 1.6 mm.
- ASA base: 245.7 × 205.7 × 14.1 mm; lid: 250 × 210 × 40 mm.
- Both fit the 256 × 256 × 256 mm printer envelope.
- No board/printed-part or printed-part/printed-part overlap.
- Minimum top-to-Aavid 523002B00000G heatsink clearance: 2.50 mm.
- Display sightlines, ZIF lever, external connectors, keypad clearance, M3 inserts and M3 × 8 screws pass.
- CAD checks do not certify print tolerances, material strength, or thermal performance in the assembled case.

## Fresh manufacturing export
PCBKit generated `board-fab.zip`:
https://pcbkit.io/api/downloads/a6f12c2f-7fba-429b-acc6-0387613842e7/board-fab.zip
- 2 copper layers; 240 × 200 mm; closed outline; 10 Gerbers.
- 1,012 plated holes (3 slots) and 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 BOM lines / 112 parts.
- 46/112 parts lack JLCPCB/LCSC part numbers. This is not a turnkey assembly package.
- Factory placement/rotation preview must be inspected before any order.

## Sourcing observations
- J1 remains specified for CUI PJ-102A, LCSC C20518877; PCBKit library search confirms 5.5 mm OD / 2.0 mm ID and 2.5 A rating. The current search response did not expose a live price; prior recorded US$0.872 is a historical library snapshot, not a current quote.
- The 8 V adapter remains unresolved. Search results surfaced 8 V supplies with 5.5 × 2.1 mm or other plugs, not a verified regulated ≥1 A, centre-positive, exact 5.5 × 2.0 mm unit. Do not substitute 2.1 mm.
- Keycap requirement remains 20 × 1U MX-cross keys with legends 0–9, A–F, R, G, S, X. No supplier quote confirming stem compatibility, exact quantity and delivered price has been obtained.

## Release status and remaining risks
First-prototype candidate only; **not production-approved**. Existing simulated concerns remain: regulator thermal rise and MAX7219 5 V power-distribution impedance must be measured on the first article. Physical checks remain for CPU/ACIA clocks, UART, keypad, display, EEPROM write timing/readback, 5 V ripple and regulator/case temperature. Confirm actual heatsink mounting hardware and inspect factory placement preview.

No schematic, PCB, BOM, purchasing CSV, workbook or enclosure source was modified. No order, payment or paid print job was submitted.
