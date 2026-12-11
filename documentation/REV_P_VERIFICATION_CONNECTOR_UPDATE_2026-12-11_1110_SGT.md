# Rev P verification and connector sourcing update — 2026-12-11 11:10 SGT

## Baseline reviewed
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest reviewed commit before this report: `d7e0dd58d70a32986075200aad9c0c1c33b70df8`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- Active design files explicitly checked: root `board.kicad_sch` and `board.kicad_pcb`; the project contains many archived board files.

## Fresh checks
- Root schematic syntax clean; KiCad ERC: zero violations.
- Root PCB syntax clean; KiCad DRC: zero violations and nothing unconnected.
- PCB/schematic comparison reports four extra PCB footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6) mm. These are the four 3.2 mm mechanical mounting holes. The check tool surfaces this comparison as a non-clean difference even though DRC itself reports no violations; retain explicit release-review acknowledgement.
- Explicit enclosure check against `board.kicad_pcb`: ALL 36 checks pass. Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; printer envelope 256 mm square; zero detected overlaps; minimum roof-to-Aavid 523002B00000G heatsink clearance 2.50 mm. Geometric CAD check only, not a physical print/strength test.

## Fresh heat and PDN analysis
- U10 L7805ABV board temperature: 93.2 °C in 50 °C still air, above the model's 85 °C reference; estimated dissipation 1.13 W. Junction temperature is not established by the board-temperature reading.
- +5 V at U6 reaches 3.2 Ω at 37.6 MHz against 1.64 Ω target (1.9×); modelled 152 mA step corresponds to 487 mV.
- Model reports C29 loop estimate 4.6 nH and distant bypass capacitors, including U13 28.4 mm, U3 13 mm, U9 10.8 mm, U1 9.39 mm, U7/U8 8.39 mm. These are model results, not measured ripple. Do not change PCB based only on this model; perform first-article thermal and oscilloscope measurements.

## Fresh fabrication export
PCBKit exported: https://pcbkit.io/api/downloads/4a94bb6c-458c-45e4-96ee-ab37170d95c1/board-fab.zip
- 2 copper layers; 240 × 200 mm; closed outline; 10 Gerber files.
- 1,012 plated holes (3 slots), 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 BOM lines.
- 46/112 parts have no JLCPCB part number; this is not turnkey assembly.
- Factory placement/rotation preview must be checked manually before any order.
- Download link is temporary, expected to last about one week.

## New connector sourcing result
PCBKit parts library lookup identified the exact board jack already specified by the design:
- CUI PJ-102A, part-library ID `cui/PJ-102A`.
- 5.5 mm outside contact, 2.0 mm inside contact; right-angle through-hole; rated 2.5 A / 24 V.
- JLCPCB extended part code `C20518877`, library stock 471, displayed unit price US$0.872.
- This confirms the PCB-mounted jack specification and a possible assembly source only. Stock and price are library snapshot values, not a live supplier checkout quote.
- It does NOT resolve the external power adapter. Adapter remains regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 × 2.0 mm plug; no 2.1 mm substitution.

## Keycaps and release disposition
- Required set remains 20 individual 1U Cherry-MX-compatible caps, 4 × 5, legends 0–9, A–F, R, G, S, X. No exact economical set, stem fit and delivered price verified in this run.
- No schematic, PCB, BOM, workbook, inventory or order-list files changed. No order/payment or irreversible action.
- Rev P remains a bare-board first-prototype candidate, not production-approved. Outstanding: exact external adapter; exact keycap set; 46 assembly part-number gaps if turnkey assembly desired; placement preview; physical regulator/heatsink/case temperature; 5 V ripple at U6; clock/UART, keypad/display and EEPROM timing/readback tests.
