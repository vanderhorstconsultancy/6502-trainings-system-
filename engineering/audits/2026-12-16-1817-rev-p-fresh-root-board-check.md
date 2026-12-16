# Rev P fresh root-board verification — 16 Dec 2026, 18:17 SGT

## Sources and scope
- GitHub `main` was re-read before this run; observed head: `35a5ddd7ec85ec220d5bbd1957bd7d77f21a6ef8`.
- PCBKit active project: `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- The project contains 148 PCB files. All checks below explicitly selected the authoritative root `board.kicad_pcb` and `board.kicad_sch`; no archive/trial board was used.
- The PCBKit project sandbox is not a Git checkout (git status/log/remote report “not a git repository”). GitHub changes therefore use the GitHub repository API, not a local push from PCBKit.

## Fresh electrical and mechanical results
- `board.kicad_pcb`: no syntax problems; KiCad DRC reports **no violations and nothing unconnected**.
- PCBKit's cross-file comparator returns a nonzero result only for four extra PCB footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6) mm. These are the documented PCB-only mechanical mounting holes; they do not indicate an electrical net mismatch. Do not remove them to silence the comparator.
- `board.kicad_sch`: no syntax problems; KiCad ERC reports **no violations**.
- Fresh explicit enclosure check against `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Board 240.0 × 200.0 × 1.6 mm. ASA base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit 256 mm printer envelope. 10 placed parts against 135 board solids: largest overlap 0.0000 mm³; 13 near pairs: largest overlap 0.0000 mm³. Minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. ZIF lever, eight display sightlines, J3/J4/JP1 access, 18 mm 1U keycap clearance, 5.5 mm barrel-plug body/cable clearance and M3 insert/screw checks all pass. This is CAD-only, not a physical print, strength, airflow or thermal test.

## J1 pin-level inspection
- Active PCB identifies J1 as CUI PJ-102A, at (225,175) mm, rotated 180°.
- Pin 1 = VIN_RAW; pin 2 = GND; pin 3 = unused switched contact.
- Manufacturer drawing confirms 5.5 mm mating OD and Ø2.0 mm centre pin. Source: https://www.micro-processor.sg/parts-file/4c-pj-102a.pdf (CUI/Same Sky PJ-102A drawing).
- Do not treat generic 5.5 × 2.1 mm or 5.5 × 2.5 mm plugs as qualified for this jack.

## Open decisions and risks
- Adapter requirement is not safe to finalize from the repository's current records: `REV_P_STATUS.md` and earlier run notes contain conflicting 8 V and 9 V preferred-input statements for the active linear L7805ABV path. This must be reconciled against the live `DESIGN.md` and schematic by the design owner before sourcing. Do not use 12 V and do not purchase an adapter yet. The exact 5.5 × 2.0 mm plug, centre-positive polarity, regulated output, required current and Singapore compliance must all be checked on one exact SKU.
- U5 DIP-24 socket remains unqualified: exact recommended finished-hole size for the proposed Mill-Max 110-99-624-41-001000 has not been established against the active 0.80 mm drill and fabricator tolerance. No replacement promoted.
- Keycap seller listing does not prove the exact twenty 1U legends/positions: `0–9, A–F, R, G, S, X`. No substitute legends or Shift key. Require a complete proof and Singapore shipping quote.
- Existing records identify 46/112 placement codes unresolved; factory placement/rotation preview remains required. Existing thermal/PDN model risks around U10/L7805 and MAX7219 +5 V remain model results, not measurements. Measure regulator/heatsink/PCB temperatures and +5 V ripple under full display load.
- No manufacturing ZIP, BOM, supplier CSV, inventory checklist, workbook, schematic, PCB, enclosure source or release package was modified. No orders, payments or supplier commitments.

## Disposition
Fresh root schematic ERC, root PCB DRC and enclosure CAD checks are clean as described above. The four H1–H4 mechanical comparator differences remain intentional. Rev P remains a controlled first-prototype engineering candidate, not manufacturing-approved or production-ready.