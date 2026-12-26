# Rev P scheduled verification — 26 December 2026, 17:12 SGT

## Authoritative source and fresh native check

Reopened PCBKit project “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”. Active SHA-256 values remain:

- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Reran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:

- 0 semantic errors.
- 4 warnings, all intentional board-only H1–H4 mounting-hole footprints.
- The checker returns 68 component/MPN entries not represented in the local parts set. Examples include C2/C3/C10–C20/C24–C32, DS1–DS8, SW1–SW20, U1–U16, Y1 and Y2. This is a local parts-set/factory-manifest coverage gap, not proof that the components cannot be sourced. No source BOM quantities or component identities were changed.

## Fresh public sourcing observations

- Cherry MX2A-11NW: DigiKey Singapore listing shows S$2.40 each before GST, S$2.616 with displayed VAT, 1,213 in stock and 13-week manufacturer lead time. Mouser Singapore shows S$2.30 each at quantity 1 and S$1.94 at quantity 50, with 2,295 listed in stock. For 20 switches, indicative single-unit cost is S$46.00 at Mouser or S$48.00 at DigiKey, before delivery/tax treatment; the 50-piece tier must not be applied to 20. Sources: https://www.digikey.sg/en/products/detail/cherry-americas-llc/MX2A-11NW/21738444 and https://www.mouser.sg/en/ProductDetail/CHERRY/MX2A-11NW
- Kingbright SC56-11EWA: element14 Singapore search listing now shows S$2.57 each before GST at quantity 1, S$2.05 at quantity 10, and S$1.88 at quantity 25; its exact product page currently shows 430 in stock and a different displayed S$2.65 single-unit value. Treat the category listing as a fresh indicative price, not a confirmed checkout quote. DigiKey shows S$3.62 before GST and 9,748 stock; Mouser shows S$3.45 and 1,220 stock. For eight displays, element14's 10+ tier indicates S$16.40 before GST, assuming the tier is available to the basket. Sources: https://sg.element14.com/c/optoelectronics-displays/displays/led-displays?brand=kingbright ; https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- Yuzu custom keycaps: official current tier is US$1.10 per 1u below 45u, so 20 keys = US$22 base; PBS adds US$0.10/u. Official shipping page states US$15 to most countries and Singapore usually under a week after dispatch, while actual shipping is confirmed at checkout. Production/photo approval is separate and may take up to nine working days. KAM remains a profile candidate; artwork proof, switch stem/installed clearance and final delivered total remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- AMPUL AM4262 remains dimensionally compatible with PJ-202AH (8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm mating plug), but regulation/ripple, safety evidence and Singapore landed cost remain unqualified. Continue current-limited 8.0 V bench-supply bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

## Enclosure and manufacturing

The separate saved enclosure project still uses board hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the authoritative active PCB hash above. Its saved report has 28/28 checks for that older board and PETG process. It is not a current Rev P enclosure release and must not be printed as-is. No enclosure rebase or manufacturing export was made.

## Disposition

**FABRICATION HOLD — first-prototype candidate only, not production approved.** J1 official CAD/physical slot qualification, local parts-set coverage, factory placement review, enclosure rebase, BOM/order/inventory/workbook reconciliation, adapter qualification, keycap proof/fit and first-article electrical/thermal measurements remain open.

No schematic, PCB, footprint, BOM quantity, workbook, order list, inventory quantity, Gerber, enclosure geometry or factory file was changed. No purchase, payment, factory upload or paid print was made.
