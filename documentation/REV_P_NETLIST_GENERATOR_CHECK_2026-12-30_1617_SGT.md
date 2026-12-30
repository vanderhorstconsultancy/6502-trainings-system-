# Rev P netlist-to-generator discrepancy check — 30 December 2026, 16:17 SGT

## Scope

Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, read its saved status and reran the native full check on the active root schematic and PCB. Re-exported the KiCad schematic netlist to a temporary file and inspected the actual J1 and SW21 nodes. No project hardware or purchasing file was changed.

Active source hashes remain:
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `DESIGN.md`: `036c46386195f6e0afb2dc232386fb27476c93253f3a159695f1c8ee35f003a6`

## Fresh active design findings

The native `pcbkit check board.kicad_sch board.kicad_pcb --json --all` still reports:
- PCB: one hard J1 plated-slot geometry error, no warnings; 41/41 enabled checks evaluated.
- Schematic: zero semantic errors and zero warnings.
- VIN_PROTECTED track-width analysis remains partial because the design current is unspecified.
- 68 component-card checks remain unresolved because the required component cards are absent from the set.

### SW21 discrepancy is confirmed, not hypothetical

The KiCad-exported active schematic netlist places:
- SW21 pin 1 and pin 3 on `RESET_N`.
- SW21 pin 2 and pin 4 on `GND`.

The stale `scripts/design.py` model instead assigns pins 1/2 to `RESET_N` and pins 3/4 to `GND`. This is a real generator-model error. It does not indicate an active schematic ERC error. Do not run `scripts/export_bom.py` against canonical files until the model is corrected and the generated output is compared row-by-row to the active netlist and PCB.

### J1 discrepancy also remains in the generator

The active PCB footprint is named `parts:BarrelJack_Pin2mm_PJ-202AH`, and its value/MPN identify Same Sky PJ-202AH. The stale generator still describes PJ-102A, assigns the old footprint and has a PJ-102A BOM entry and note. The native PCB checker requires the correct PJ-202AH terminal-slot geometry. Do not change the active footprint by guess; qualify a manufacturer-derived footprint or physical sample on a separate board, including pad mapping, copper/mask clearance and full-board DRC.

## Current public sourcing checks

- Same Sky's PJ-202AH datasheet, revision dated 24 July 2025, describes a 5.5 mm OD / 2.0 mm centre-pin right-angle THT jack rated 5 A and 24 V. Its page 2 contains the recommended PCB layout and terminal numbering: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore currently shows PJ-202AH at S$1.18 each for quantity one (before applicable tax/shipping) and lists a 17-week manufacturer standard lead time; displayed stock was 33,477 on the retrieved page: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- Yuzu's current official custom-keycap tier is US$1.10 per unit for sets below 45u, so 20u = US$22 base price. The official FAQ says custom sets can be made from 10 keys, use standard MX cross mounts and take up to 9 working days to produce; custom sets receive photo approval. Shipping and Singapore landed cost remain unverified: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/faq
- AMPUL AM4262 remains a candidate in the existing procurement addendum, but this run did not obtain a fresh authoritative supplier result for its price, Singapore delivery or electrical regulation/ripple. Keep its cost and electrical qualification provisional.

## Release disposition

No BOM, BOM-missing-MPN file, procurement addendum, order list, inventory checklist, Excel workbook, active schematic, active PCB, enclosure output or Gerber was changed. No purchases or manufacturing submissions were made.

Next: correct J1 and SW21 only in an isolated generator copy; prove the model's pin/net map against the active KiCad netlist; run a temporary BOM export and compare all references, footprints, MPNs and quantities; only then consider updating canonical purchasing files. J1 mechanical qualification, adapter electrical/landed-cost qualification, keycap artwork and fit, enclosure thermal/material validation and manufacturing-package reconciliation remain open.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**
