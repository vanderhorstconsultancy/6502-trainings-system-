# Rev P sourcing and verification note — 15 Dec 2026, 07:12 SGT

## Scope
Reviewed the latest `main` status file and active PCBKit project listing before work. Active project: `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P).

## Fresh public-source check: U5 DIP-24 socket
ARIES Electronics 24-6554-11 is a plausible through-hole ZIF socket lead, but it is **not qualified for the active PCB**:
- DigiKey describes 24 positions, 15.24 mm row spacing, 2.54 mm post pitch, through-hole solder termination, 1 A current rating, and 2.78 mm post length.
- DigiKey's displayed Japanese listing shows 129 in stock and ¥8,461 each (¥9,307.10 including Japanese consumption tax); this is not a Singapore landed price or a confirmed Singapore stock/lead-time quote.
- The public listing does not state the termination-post diameter or required finished PCB hole. The active U5 drill is 0.80 mm. Therefore compatibility is unproven; do not add this part to the approved BOM, buy it, or enlarge the drill.
- Mouser's available catalog PDF gives an older indicative price (US$14.14 each at quantity 1 for the gold-contact version), not a current quote. Do not treat it as a current purchasing price.

Sources checked 15 Dec 2026:
- https://www.digikey.jp/en/products/detail/aries-electronics/24-6554-11/27590
- https://eu.mouser.com/en/ProductDetail/Aries-Electronics/24-6554-11
- https://www.mouser.com/catalog/catalogusd/648/2718.pdf

## Adapter and keycaps
No newly verified SKU found for the required regulated 8 V DC (9 V fallback only after thermal/headroom review), >=1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Do not substitute 2.1/2.5 mm plugs or 12 V.
Keycap specification remains exactly twenty single-legend 1U MX-cross keys: `0–9, A–F, R, G, S, X`; no Shift key, no additional letters and no secondary legends. Growerks and keebs.sg remain enquiry/sample leads only; neither has confirmed stem, 1U dimensions and exact legend map.

## PCBKit runtime and engineering verification
The PCBKit project list responded and identified the active project. The project-shell/KiCad check call returned a transient “Your computer went away” error. The enclosure check started but had not completed at the time of this note. Accordingly, this run makes **no claim of fresh ERC, DRC or enclosure pass**. Prior dated CAD results in `REV_P_STATUS.md` remain historical evidence only.
No schematic, PCB, BOM, order list, inventory, workbook or enclosure source was changed. No fabrication export, order, payment or irreversible external action was made.

## Release disposition
First-prototype engineering candidate only; not approved for manufacture or ordering. Existing thermal and +5 V PDN simulation concerns, mounting-hole comparator differences, 46/112 missing factory part codes, placement/rotation review, workbook discrepancy and physical first-article tests remain open.
