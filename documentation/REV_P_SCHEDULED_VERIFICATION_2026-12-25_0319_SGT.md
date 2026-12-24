# Rev P scheduled verification — 25 December 2026, 03:19 SGT

**Disposition: HOLD — first-prototype engineering candidate only. No fabrication or production approval.**

## GitHub and active PCBKit source
- Reviewed GitHub `main`; latest commit at start of this run: `5f2065ea710d1c0bfd36dda6bb7e2067be4c9e8c`.
- Reopened authoritative PCBKit project `pvooy7m2oxmlqdp6v`.
- SHA-256 schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- SHA-256 PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: 0 errors; four warnings, all intentional board-only H1–H4 mounting holes; zero schematic findings.
- The check's `not_in_the_set` entries are 69 reference-level part-catalogue mappings not covered by the local parts set. They are sourcing/library coverage gaps, not electrical design errors. They do not establish that all components are commercially qualified.
- No schematic or PCB changes. Preserve SW21 external reset pads 1+3 RESET_N and 2+4 GND, and the 0.25 mm minimum-clearance requirement. Native semantic check does not replace KiCad DRC/physical validation.

## U5 socket reconciliation
- Canonical purchasing inventory `purchasing/Inventory_Checklist.csv` currently lists TruConnect/Rapid 22-1727 as “drawing qualified; procurement hold”: 0.80 mm recommended PCB hole, 15.24 mm row spacing, 2.54 mm pitch; MOQ 5, six listed in stock, £1.12 each at 5+ ex VAT. It still requires sample/body-clearance inspection and Singapore landed cost.
- `manufacturing/ASSEMBLY_SOCKET_BOM.csv` also lists 22-1727 as a candidate, and says E-TEC LOP-624-S083-95 remains preferred if genuine stock is found.
- `release/05_purchasing/README.md` instead describes E-TEC as the preferred dimensional candidate and leaves supply unconfirmed. This is a real documentary preference/status conflict. The manufacturer-drawing drill match does not prove body clearance or supply.
- Keep U5 on HOLD. Do not alter the active 0.80 mm drill, approve either supplier, or overwrite the workbook's conservative fit assessment until the sample and body envelope are checked.

## Current public accessory checks
- Yuzu's current custom page lists US$1.10 per 1U for orders below 45u: 20 one-unit keys = US$22 base. It supports configurable profile, colours and legends, made-to-order production up to nine working days, and photo approval before dispatch. Its shipping page says US$15 to most destinations; Singapore is usually under a week after dispatch, but the exact checkout cost and import charges remain destination-dependent. These pages do not constitute a completed order proof. Confirm KAM profile, MX-cross stem, 1U geometry and the exact 20 legends before approval.
  - https://yuzukeycaps.com/custom-keycaps
  - https://yuzukeycaps.com/guides/orders/shipping
- Same Sky/CUI PJ-102A is confirmed as a 5.5 mm OD / 2.00 mm ID PCB jack. Element14 Singapore lists the jack (not an external power adapter) with 940 stock and an 18-week manufacturer lead time; its displayed minimum is 10, S$0.870 each ex-GST / S$0.9483 incl GST. This does not qualify an adapter. No exact regulated 8 V DC, at least 1 A, centre-positive adapter with a 5.5 × 2.00 mm plug was established. Keep 2.1/2.5 mm alternatives rejected and use a current-limited bench supply for bring-up.
  - https://sg.element14.com/same-sky/pj-102a/dc-power-jack-r-a-2mm-2-5a-24vdc/dp/4814477
  - https://www.micro-processor.sg/parts-file/4c-pj-102a.pdf

## Manufacturing and records
- GitHub purchasing workbook, per-reference BOM, inventory checklist and supplier order lists exist; `release/05_purchasing/README.md` identifies `purchasing/` as the canonical editable source. The seven U5-related workbook differences and stale mirrored release files remain unresolved; no binary workbook or purchasing quantity was changed.
- Previously recorded active export discrepancy remains: old placement CSV has 109 entries against 112 electrical references and omits C14, C31, C32. The 116-row candidate includes four mechanical H1–H4 entries and still needs visual inspection; do not promote it as factory placement.
- Enclosure outputs remain historical because the case source board hash differs from the active PCB; no new STEP/STL was generated or qualified.
- No BOM/order/inventory/workbook quantities, Gerbers, placement files, enclosure files or electrical source changed.

## Next gates
1. Reconcile U5 preference/status across README, inventory, assembly socket BOM and workbook after physical sample/body-clearance review and Singapore landed quote.
2. Visually inspect the 116-position candidate and regenerate the assembly package only from the verified active board.
3. Rebase and validate enclosure against the active PCB hash.
4. Close component sourcing and stock gaps; obtain final Yuzu proof and exact shipping checkout.
5. Qualify the exact 8 V adapter and complete first-article electrical, thermal, clock, UART, keypad, display and memory tests.

No purchases, payments, quote uploads, fabrication submissions or paid print jobs were made.
