# Rev P scheduled verification — 24 December 2026, 08:17 SGT

## Source inspected

Reopened the saved PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. The project is saved/asleep when first queried; its sandbox was awakened for this read-only inspection.

SHA-256 values of the active root files:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Fresh native command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.

Result: **0 errors; 4 warnings**, all are intentional board-only mounting footprints H1–H4. The electrical set report still lists many design MPNs absent from PCBKit's local parts set; this is a sourcing/library-data gap, not a native electrical error. Previous KiCad DRC/ERC warning counts remain recorded in release history, but a clean independent workstation/library portability run was not performed in this run.

## Decisions preserved

SW21 remains a four-pad footprint for the user's external wired reset switch. Existing verified pad-net assignment remains pads 1 and 3 = RESET_N; pads 2 and 4 = GND. Global and all eight net-class minimum clearance settings remain 0.25 mm. No electrical source was edited.

## Current public sourcing check

- Yuzu custom keycaps page currently states US$1.10 per 1U below 45u; 20 × 1U = **US$22 base**. Custom legends/profile/colors are supported and the actual keycaps are photographed for approval before shipping. Production is up to 9 working days. Shipping page states US$15 to most destinations, 4–18 days after dispatch, with exact amount at checkout and possible import charges; Singapore is usually under a week after dispatch. This is a current planning estimate, not an approved order or landed-cost quote. Links: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping.
- Exact Kingbright SC56-11EWA remains the selected display MPN in the design. Previous Element14 Singapore stock/price snapshot in the release history is not re-quoted in this run; recheck product detail at order time. Element14 explains that stock and lead times are shown on product detail pages: https://sg.element14.com/help.
- No exact regulated 8 V DC, >=1 A, centre-positive 5.5 mm OD × 2.00 mm ID supply for PJ-102A was verified in the fresh search. Do not substitute 2.1 mm or 2.5 mm plugs. Use the current-limited 8.0 V bench supply for initial bring-up.

## Manufacturing and document-control status

The previously generated factory package remains review-only: 112 BOM references / 81 groups and 116 through-hole-inclusive placement entries, with 74 entries still requiring visual review. H1–H4 need a mechanical-only BOM/schedule treatment; 46/112 references lack factory codes; R3 and DS1–DS8 were previously reported zero stock in the local factory check; SW21 orientation/pin-1 direction still needs factory-preview confirmation. No fresh factory package was promoted to release in this run.

The enclosure project still has a different PCB hash from the active board; historical STEP/STL outputs are not qualified against this active source. No enclosure rebuild was performed.

The current top-level purchasing workbook and inventory checklist were not found in the inspected active PCBKit root; the workbook previously located under the dated old-disk archive remains historical and was not promoted. No BOM quantities, supplier order list, inventory, workbook, Gerber, placement, schematic, PCB, or enclosure output was changed.

## Disposition

**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** Remaining gates: portable KiCad library verification; H1–H4 mechanical schedule; placement review and SW21 orientation confirmation; stock/code resolution; enclosure rebase/rebuild; current workbook and inventory reconstruction from reconciled source; exact adapter qualification; keycap proof and physical fit; first-article electrical, thermal and mechanical testing.

No orders, payments, quote uploads, fabrication submissions or paid print jobs were made.
