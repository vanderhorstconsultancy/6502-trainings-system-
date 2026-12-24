# Rev P scheduled verification — 24 December 2026, 17:12 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Source reviewed
Reopened the active PCBKit project `pvooy7m2oxmlqdp6v` and inspected its project status and saved manufacturing audit. The root project manifest selects `board.kicad_pcb`; the root schematic is `board.kicad_sch`.

Fresh SHA-256:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

## Fresh native check
Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against the root files; exit status 0.
- Native errors: **0**.
- Native warnings: **4**, all intentional board-only mechanical mounting holes H1–H4.
- Schematic electrical findings: 0.
- Parts-set sourcing/library gaps: **69** schematic references currently not matched to a part in the PCBKit set. This is a coverage result, not 69 electrical faults.
- SW21 remains the four-pad external reset landing: pads 1+3 RESET_N; pads 2+4 GND. Preserve the external wired switch.
- The project’s stated 0.25 mm minimum clearance remains a design requirement; this native semantic check is not a substitute for independent KiCad DRC or fabrication-house DFM.

## Current public sourcing observations
- Exact display Kingbright SC56-11EWA: Element14 Singapore listing shows 430 in stock, nine-week manufacturer lead time, and tier prices S$2.8885 incl. GST at qty 1 and S$2.3653 incl. GST at qty 10. Eight at the single-unit tier = **S$23.108 incl. GST**; ten at the qty-10 tier = **S$23.653 incl. GST**, both before delivery. Stock is a public snapshot and not reserved. Source: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- Yuzu custom keycaps: current page prices orders below 45u at US$1.10/u; 20 × 1u = **US$22 base**. Current shipping guidance says US$15 to most destinations; Singapore usually under a week after dispatch, but exact checkout price remains subject to country/address checkout. Made-to-order production can take up to nine working days and custom keys receive a photo proof before shipping. Profile, exact 20 legends and physical clearance still require final proof/fit review. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- No exact compliant external supply was verified in this run: regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID. Do not substitute 2.1 or 2.5 mm plugs. Continue current-limited bench-supply bring-up.

## Manufacturing and enclosure
The previous 16:15 audit records 116 placements (112 electrical references plus H1–H4), 81 grouped factory BOM rows, 42 factory-transformed positions and 74 positions requiring visual review. It also records 38 grouped BOM rows without LCSC codes and stock flags for R3 and DS1–DS8. No fresh placement visual review, factory quote, or enclosure rebuild was completed in this run. The enclosure project remains on a different PCB hash and its CAD environment lacks OCP/CadQuery; existing STEP/STL outputs remain unqualified against the active board.

## Changes and release
No electrical design, BOM quantities, order list, inventory, workbook, Gerbers, placement file or enclosure output was changed. A fresh audit record only is being added. No order, payment, quote upload, fabrication submission or paid print was made.

Next useful work: resolve the 69 exact parts-set mapping gaps from verified MPN/datasheet data; then regenerate and visually qualify all placements and reconcile factory BOM/order/inventory/workbook from the same board revision. Rebase and revalidate the enclosure against the active PCB before using its outputs.
