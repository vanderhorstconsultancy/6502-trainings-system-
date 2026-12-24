# Rev P scheduled verification — 24 December 2026, 10:12 SGT

## Source review
- GitHub main before this run: `f747a77fb7f593fbed1c4eef51b4ceca15a8566b`.
- Active electrical PCBKit project: [Single Board Rev P](https://pcbkit.io/p/pvooy7m2oxmlqdp6v).
- Newest enclosure PCBKit project: [Rev P with 3D-Printed Case](https://pcbkit.io/p/pd3g6keqbojt7i36j).
- The separate TTL 0.20 mm release-candidate project remains a distinct project; it was not treated as the active board.

## Native electrical check
Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` in the active single-board project. Result: **0 errors, 4 warnings**. All four warnings are intentional board-only H1–H4 mounting-hole footprints at (6,194), (229,194), (6,6), (229,6) mm. The electrical parts-set audit reports 68 references whose MPN/LCSC entries are absent from PCBKit's local parts set. That is a sourcing/library coverage issue, not a native electrical error. No schematic or PCB edits were made. The last recorded KiCad DRC/ERC library-warning counts and 0.25 mm clearance settings were not independently rerun in this run; no new claim is made about them.

## Enclosure comparison
The enclosure project's `board.kicad_pcb` and `authoritative_board.kicad_pcb` both have SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`. The active single-board PCB hash remains `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`. Saved enclosure outputs exist (STEP and STL), but current sandbox imports show both OCP and CadQuery missing. No rebuild was possible in this environment; the saved outputs remain historical and are not qualified against the active PCB.

## Current sourcing snapshot
- Exact Kingbright `SC56-11EWA`: [Element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441) shows 430 stock, 9-week manufacturer lead time, S$2.650 (S$2.8885 incl GST) at qty 1 and S$2.170 (S$2.3653 incl GST) at qty 10. Eight at the single-unit tier = S$23.108 incl GST before delivery; ten at 10+ = S$23.653 incl GST before delivery. [DigiKey](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728) lists 9,748 at S$3.62 ex VAT; [Mouser](https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA) lists 1,220 at S$3.45.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps): below 45u, US$1.10 per 1U; 20 × 1U = US$22 base. [Shipping policy](https://yuzukeycaps.com/guides/orders/shipping): US$15 to most destinations, exact price calculated at checkout, Singapore usually under a week after dispatch, possible import fees. Indicative US$37 subtotal is not a confirmed landed cost. KAM proof, legends and physical clearance remain pending.
- No exact adapter qualified. [Desertcart 9 V / 1 A, 5.5 × 2.1 mm](https://www.desertcart.sg/products/379526680-multibao-9v-1a-1000ma-power-supply-ac-to-dc-power) is wrong voltage and plug; [AMPUL 8 V / 1 A, 5.5 × 2.1 mm](https://ampul.eu/en/module/producttopdf/view?id_product=3857) is wrong plug. Required PJ-102A input remains regulated 8 V DC, ≥1 A, centre-positive, 5.5 × 2.00 mm. Continue current-limited 8.0 V bench-supply bring-up.

## Disposition
No electrical source, BOM quantities, order list, inventory checklist, workbook, Gerbers, placement outputs or enclosure files were changed. No order, payment, quote upload or fabrication submission. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**
