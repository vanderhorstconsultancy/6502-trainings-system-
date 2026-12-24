# Rev P scheduled verification — 24 December 2026, 16:15 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state reviewed
- GitHub `main` HEAD at start: `1775549e07438af92786c98bd59d10521ab542f2`.
- PCBKit authoritative active design: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Enclosure project: `pd3g6keqbojt7i36j`.
- The saved release status, previous audit, PCBKit progress notes and actual project files were reviewed before any export.

## Active schematic and PCB
Fresh native command `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:
- **0 errors; 4 warnings**, all four board-only mounting-hole footprints H1–H4.
- Schematic SHA-256: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- PCB SHA-256: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- Project SHA-256: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.
- SW21 and the 0.25 mm clearance policy were not changed.

## Fresh factory export and reference reconciliation
Generated fresh, local-only exports from the active board under `audit_20261224_1615/` using PCBKit native `positions --through-hole`, `bom`, and `factory --through-hole`. No `--quote` was used; no files were sent to JLCPCB.

| Artifact | Fresh result |
|---|---:|
| Electrical factory BOM | 81 grouped rows; 112 unique designators |
| Through-hole placement | 116 rows / 116 unique designators |
| SMD-only placement | 0 rows (no SMD-only placements on this board) |
| Board-only extras | H1, H2, H3, H4 |
| Factory-transformed placements | 42 |
| Positions still at KiCad footprint locations for visual review | 74 |

The fresh placement includes all 112 electrical BOM references. In particular, C14, C31 and C32 are present (the fresh positions are C14 at X225/Y−65, C31 at X193/Y−170, and C32 at X205/Y−165 mm; all bottom side, 180°). The older committed `PICKPLACE_ALL_FRONT.csv` has 109 references and omits exactly C14, C31 and C32. Therefore that saved CSV is stale and must not be used as the complete placement file.

The fresh 116-position file contains exactly four additional references H1–H4. PCBKit factory check therefore reports a blocker because those board-only holes are absent from the schematic-derived BOM. Keep them in the separate mechanical hardware schedule; do not invent electrical BOM entries. The 81-row factory BOM is grouped by component kind and is not a per-reference electrical BOM.

The fresh grouped factory BOM has 38 rows without LCSC part numbers. The factory output flags R3 (C1371014) and DS1–DS8 (C6671987) as zero-stock at the time of this check. The 74 untransformed placements still require visual review in a factory preview. No factory preview/assembly orientation approval was performed.

## Current public sourcing check
- [Element14 Singapore — Kingbright SC56-11EWA](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441): listing shows 430 in stock, 9-week manufacturer lead time, S$2.650 displayed at 1+ (S$2.8885 GST-inclusive) and S$2.170 at 10+ (S$2.3653 GST-inclusive). These are listing observations, not allocated stock or delivered quotations.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps): US$1.10 per 1U below 45u, so 20 custom 1U keys = US$22 base; custom legends/profile and photo approval are offered. [Shipping policy](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations but actual country cost is calculated at checkout. KAM profile, legend proof, exact delivered cost and installed clearance remain unapproved.
- The [PJ-102A datasheet](https://m.media-amazon.com/images/I/81ZaJNEQ5JL.pdf) confirms the PCB jack's 2.00 mm centre pin and 5.5 mm barrel interface. No exact regulated 8 V DC, ≥1 A, centre-positive external adapter SKU with a 5.5 × 2.00 mm plug was verified this run. Do not substitute 2.1 or 2.5 mm plugs; continue current-limited bench bring-up.

## Enclosure
Enclosure project status still records PCB hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, which differs from active PCB hash `4eaaace2...`. OCP and CadQuery remain unavailable in that sandbox; saved STEP/STL are not qualified against the active board. No enclosure rebuild was attempted.

## Release and document control
- Fresh candidate exports were kept under the PCBKit audit folder; they were not promoted over the committed manufacturing files.
- No BOM quantities, order quantities, supplier ownership, inventory, workbook, Gerbers, released placement CSV, schematic, PCB or enclosure outputs were changed.
- Current top-level purchasing workbook and inventory checklist remain unresolved; no archived workbook was promoted.
- Next gates: classify H1–H4 explicitly for the factory package; visually inspect all 74 untransformed placements; resolve 38 grouped BOM rows without LCSC codes and zero-stock R3/DS1–DS8; reconcile workbook and inventory from the controlled electrical BOM; rebase enclosure; qualify adapter and keycap proof/fit; complete first-article tests.

No orders, payments, quote uploads or manufacturing submissions. **HOLD — first-prototype engineering candidate only; not production-approved.**


## Supplier price correction — 24 December 2026, 16:15 SGT

A fresh, current Element14 Singapore category page was opened and its exact `SC56-11EWA` row located. It displays S$2.570 before GST (S$2.8013 including GST) at 1+ and S$2.050 before GST (S$2.2345 including GST) at 10+. This current page supersedes the older direct product-page price snapshot in this report (S$2.650 / S$2.170). Planning totals for eight at the 1+ tier are S$22.4104 including GST before delivery; ten at the 10+ tier are S$22.345 including GST before delivery. The category page did not expose a fresh numeric stock count for this exact row; the earlier 430-stock observation came from a stale direct-page snapshot and should not be treated as live confirmed stock. [Current Element14 Kingbright listing](https://sg.element14.com/c/optoelectronics-displays/displays/led-displays?brand=kingbright).
