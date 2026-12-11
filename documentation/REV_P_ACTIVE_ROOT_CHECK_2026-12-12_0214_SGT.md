# Rev P active-root verification — 12 December 2026, 02:14 SGT

## Scope and source identity

PCBKit project: `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P).

Active files inspected:
- `board.kicad_sch` SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- `board.kicad_pcb` SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`

These hashes match the previously recorded active-root baseline. PCBKit contains 148 board files; checks and export in this run explicitly targeted root `board.kicad_pcb`, not an archive.

## Fresh KiCad checks

- Schematic syntax: no problems.
- Schematic ERC: no violations.
- PCB syntax: no problems.
- PCB DRC: no violations; nothing unconnected.
- Schematic/PCB comparison reports four extra PCB footprints: H1–H4 at (6,194), (229,6), (6,6), and (229,194) mm. These are the four mounting holes and are mechanical-only. They remain a documented comparison difference, not a silently ignored electrical mismatch.

## Fresh enclosure check

PCBKit enclosure check against root `board.kicad_pcb`: **36 checks passed, 0 failed**.

- Board: 240 × 200 mm, 1.6 mm.
- ASA base: 245.7 × 205.7 × 14.1 mm.
- ASA top: 250 × 210 × 40 mm.
- Both shells fit the 256 × 256 × 256 mm printer envelope and are closed solids.
- Largest reported overlap: 0.0000 mm³.
- Minimum reported clearance: 2.50 mm, top shell to Aavid 523002B00000G TO-220 heatsink.
- Eight display sight lines, EEPROM ZIF service access, J3/J4/JP1 access, 20 standard 1U keycap envelopes, J1 barrel-plug approach, SW21 pin, and four M3 insert/screw assemblies all passed CAD checks.

These are geometric checks only; printed fit, strength, heat and assembly tolerance still require a physical article.

## Fresh fabrication export

PCBKit generated a new `board-fab.zip` from the active root PCB:
https://pcbkit.io/api/downloads/279155fe-4a99-4ef9-957b-9cd7e1305b51/board-fab.zip

- Two copper layers; 240 × 200 mm; closed outline; 10 Gerber files.
- Plated holes: 1,012, including three slots.
- Non-plated holes: 64.
- Placement list: 112 components (109 top, 3 bottom).
- BOM: 81 grouped lines for 112 parts.
- 46/112 components have no JLCPCB/LCSC part number and therefore cannot be treated as turnkey assembly-ready.
- Factory placement/rotation preview remains mandatory.

The ZIP is a bare-board fabrication package with placement/BOM data; it is not an approved assembled-PCB order.

## Procurement and release blockers retained

The purchasing README specifies the input adapter target as regulated 8 V DC, 1 A minimum, centre-positive, 5.5 mm outer / 2.0 mm inner barrel plug for the CUI PJ-102A. No exact adapter SKU is approved. The 20 keycaps must be standard 1U Cherry-MX cross-stem caps with legends `0–9, A–F, R, G, S, X`; supplier/profile/fit confirmation remains open.

The existing 7 December special-parts price snapshot is historical, not live-verified. Its keycap legend text is stale (it spells out RESET/GO/STEP/EXAM); use the confirmed single-character legends above. Do not silently use that price sheet as current quotation evidence.

Electrical prototype risks remain: prior board analysis modelled U10 at 93.2°C at 50°C ambient and a 3.2 Ω MAX7219 PDN peak at 37.6 MHz (target 1.64 Ω). These are simulation results, not measurements. First-article testing must measure regulator/heatsink temperature and 5 V ripple.

## Disposition

Active schematic and PCB were not modified. BOM, order CSVs, inventory checklist and workbook were not modified because no newly verified supplier SKU/price or component decision was available. No purchase, payment or irreversible action was taken.

Status: **first-prototype candidate; not production-approved and not yet turnkey-assembly-ready**.
