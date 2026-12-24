# Rev P scheduled verification — 25 December 2026, 04:19 SGT

**Disposition: HOLD — first-prototype engineering candidate only. No fabrication or production approval.**

## Source and project review
- Reviewed GitHub `main`; starting head: `db67280cf615b8d68f89060443f4eb90a43da2bf` (03:19 source/accessory verification).
- Reviewed PCBKit projects and reopened authoritative single-board Rev P project `pvooy7m2oxmlqdp6v`; saved status and files inspected.
- Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: exit 0, **0 errors**, **4 warnings**, all intentional board-only H1–H4 mounting footprints. No schematic findings.
- SHA-256 schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- SHA-256 PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- PCB and schematic are unchanged from the 03:19 audit. SW21 external reset arrangement remains documented as pads 1+3 RESET_N and 2+4 GND; 0.25 mm clearance requirement remains recorded.
- 69 `not_in_the_set` entries are parts-catalogue / MPN coverage gaps, not electrical errors. Native semantic check does not replace KiCad DRC/ERC, independent library portability, assembly preview or first-article tests.

## Current public sourcing refresh
- Exact Kingbright `SC56-11EWA` listing at Element14 Singapore currently surfaced 430 stock and 9-week manufacturer lead time. Price table: S$2.650 ex-GST / S$2.8885 incl GST at 1+; S$2.170 / S$2.3653 at 10+; S$1.980 / S$2.1582 at 25+. Planning total for 8 at 1+ tier is S$23.108 incl GST before delivery; for 10 at 10+ tier is S$23.653. DigiKey Singapore separately surfaced 9,748 stock and S$3.62 ex-VAT at 1+; Mouser Singapore surfaced 1,220 stock and S$3.45 at 1+. Availability and checkout prices can change; not reserved.
- Yuzu custom keycaps page is current and confirms configurable profile, colours and legends, $1.10 per 1U for sets below 45u, made-to-order production up to 9 working days and photo approval before dispatch. 20 × 1U = US$22 base. Shipping page says US$15 to most destinations and Singapore is usually under a week after dispatch, but exact country quote is checkout-dependent. KAM profile, MX stem, exact legend artwork and physical fit are not yet evidenced by a final proof. Keep unapproved.
- A fresh search for regulated 8 V DC, ≥1 A, centre-positive, 5.5 × 2.00 mm plug in Singapore did not establish an exact qualified adapter SKU. Do not treat 5.5 × 2.1 mm or 2.5 mm as compatible. Continue current-limited bench supply bring-up.

## Unresolved project gates
- U5 socket preference/status conflict remains: inventory and assembly socket BOM name TruConnect/Rapid 22-1727 as a drawing-qualified procurement-hold candidate; purchasing README calls E-TEC LOP-624-S083-95 preferred if genuine stock is found. No sample/body-clearance inspection or Singapore landed quote exists. Preserve HOLD and do not change the 0.80 mm footprint.
- Prior factory export discrepancy remains: old placement CSV has 109 entries vs 112 electrical references and omits C14, C31, C32. The 116-row candidate includes H1–H4 and 74 placements needing visual review. Do not promote it as factory placement.
- 69 reference-level MPN/parts-set mappings remain uncovered. No live factory quote or comprehensive stock reconciliation was run.
- Enclosure source board hash differs from active PCB; existing STEP/STL/GLB outputs remain historical and unqualified. No enclosure rebuild was attempted.
- Purchasing workbook, per-reference BOM, inventory checklist and order lists exist in the repository. The seven U5-related workbook differences and mirrored release-file reconciliation remain open; no workbook, BOM quantity, order list or inventory row was changed.

## Actions and disposition
- No schematic, PCB, BOM quantities, order lists, inventory, workbook, Gerbers, placement files or enclosure outputs changed.
- No purchases, payments, quote uploads or fabrication submissions.
- Next engineering work: resolve U5 via sample and physical body-clearance check plus landed quote; visually review all 116 placement positions; rebase enclosure to active PCB hash; close MPN/stock and accessory proof/fit gaps; then rerun full DRC/ERC and factory package checks.
- **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**
