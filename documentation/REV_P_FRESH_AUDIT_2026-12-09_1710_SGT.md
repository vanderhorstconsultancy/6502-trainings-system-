# Rev P fresh verification audit — 9 Dec 2026, 17:10 Singapore time

## Scope and source identity
- PCBKit project: `pvooy7m2oxmlqdp6v` — 6502 Hexadecimal Microcomputer Trainer, Single Board Rev P.
- Explicit active files checked: root `board.kicad_sch` and `board.kicad_pcb`; project contains many archived PCB trials, so the root board was named explicitly.
- PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- GitHub `main` at start of this audit: `c60ae2eac59e63697a60ffb77ccaa4b5a2969692`.

## Fresh KiCad / PCBKit checks
- Schematic syntax: PASS; ERC: zero violations.
- PCB syntax: PASS; DRC: zero violations and nothing unconnected.
- PCBKit schematic-to-PCB comparison reports four extra footprints only: H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the four intentional M3 mounting holes. This is an acknowledged mechanical-only difference, not a literal zero-difference comparison.
- Do not infer electrical net correctness solely from ERC/DRC; physical functional bring-up remains required.

## Fresh enclosure check against active root PCB
- ALL 36 checks pass.
- Board: 240.0 × 200.0 mm; base: 245.7 × 205.7 × 14.1 mm; top: 250.0 × 210.0 × 40.0 mm.
- Both closed solids fit a 256 × 256 × 256 mm printer envelope.
- No overlap among 10 placed enclosure parts and 135 board solids; no placed-part overlaps.
- Minimum listed top-to-Aavid 523002B00000G heatsink clearance: 2.50 mm.
- M3 heat-set inserts, M3 × 8 screws, access, display sight lines, ZIF lever, connectors, keycap clearance and barrel-jack cable access pass CAD checks.
- CAD fit checks do not certify FDM dimensional accuracy, minimum wall thickness over every mesh location, impact strength, drop resistance, or actual heatsink mounting.

## Fresh manufacturing export
A new KiCad fabrication export was generated from the active root PCB:
- [Download board-fab.zip](https://pcbkit.io/api/downloads/c98222b0-16c2-47f3-8e64-1c97c44a48af/board-fab.zip) — temporary PCBKit link, expected to remain available for about one week from 9 Dec 2026.
- Two copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerber files.
- Plated holes: 1,012 including three slots; non-plated holes: 64.
- 112 placements (109 top, 3 bottom); 81 grouped BOM lines; 112 parts.
- 46/112 parts lack JLCPCB/LCSC part numbers. Treat as bare-board fabrication plus manual procurement/assembly, not turnkey assembly.
- Placement rotations and component orientation still require manual review in the factory preview before any order.

## Fresh modelled power risks
PCBKit heat and PDN analyses were rerun against the active PCB:
- Thermal model: U10 (ST L7805ABV) board temperature 93.2 °C at 50 °C still-air ambient, above the model's 85 °C board limit; estimated regulator dissipation 1.13 W. The model includes the case and Aavid heatsink envelope but is not a physical temperature measurement.
- +5 V PDN model: peak 3.2 Ω at 37.6 MHz at MAX7219 U6, versus 1.64 Ω target (1.9×); a modelled 152 mA step corresponds to 487 mV. C29 is modelled resonant at 50 MHz with 4.6 nH loop inductance. Several IC decouplers are far from their loads.
- These are model-based risks, dependent on assumed load/current and parasitics. Do not describe them as measured ripple or temperature. User previously accepted evaluating the PDN concern on a first prototype; record oscilloscope ripple and regulator/heatsink temperatures under full display load.

## Accessory sourcing status
- Adapter: still unresolved. Required: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for CUI PJ-102A. Current Singapore RS listings found common 2.1 mm plugs and no confirmed exact 2.0 mm candidate. Do not substitute a 2.1 mm plug without explicit mechanical confirmation.
- Keycaps: Ktechs White-on-Black with Sublegends is listed at SGD 35 for 143 Cherry-profile PBT dye-sublimated keys; Black-on-White with Sublegends is also listed at SGD 35 for 143 keys. Product pages do not expose a complete key-by-key kit inventory, so neither proves the exact 20 required 1U legends (0–9, A–F, R, G, S, X). Keep both provisional; ask seller for a full kit contents/1U confirmation before purchase.
- 20 Cherry MX2A-11NW switches remain provisional pending confirmation of desired linear feel.

## Release disposition
First-prototype candidate only; not production-approved. No PCB, component, enclosure or paid service order was placed. No electrical design changes were made in this audit. No PCBKit project files were edited. Factory preview, exact adapter SKU, exact 20-key coverage, and physical first-article thermal/PDN/functional tests remain open.
