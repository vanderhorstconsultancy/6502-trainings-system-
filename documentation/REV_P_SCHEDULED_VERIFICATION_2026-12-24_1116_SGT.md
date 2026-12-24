# Rev P scheduled verification — 24 December 2026, 11:16 SGT

## Repository and project review
- Re-read GitHub `main`; latest commit at start of this run: `0fa484fbfcbcea547ac6a43cf53bf10725b55869`.
- Reopened the authoritative PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`; the separate enclosure project remains `pd3g6keqbojt7i36j`.
- Active source SHA-256: schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`; PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.

## Fresh native and KiCad checks
- `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. The four warnings are board-only mounting footprints H1–H4 at (6,194), (229,194), (6,6), (229,6) mm.
- KiCad CLI 10 DRC: **22 warnings**, all reported as the custom `parts` footprint library not enabled in the current CLI configuration; **0 unconnected pads and 0 footprint errors**.
- KiCad CLI ERC: **23 warnings, 0 errors**, all custom `parts` footprint-library configuration/link warnings.
- The project does contain `parts.pretty` (15 custom footprint files), `parts.kicad_sym` (57,860 bytes), and project-local `fp-lib-table`/`sym-lib-table` entries using `${KIPRJMOD}`. The warnings therefore indicate the library is not being loaded by this CLI configuration; they do not prove the library files are absent. A clean independent workstation/open-project portability test remains outstanding. No library files or source tables were changed.
- SW21 mapping remains pad 1/3 = RESET_N and pad 2/4 = GND. No schematic/PCB edit was made.

## Current public sourcing snapshot (24 Dec)
- Exact Kingbright SC56-11EWA at [Element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441): page reports 430 in stock and 9-week manufacturer lead time. Displayed price at qty 1 is S$2.650 (S$2.8885 incl GST); at qty 10 it is S$2.170 (S$2.3653 incl GST). Planning totals: 8 units S$23.108 incl GST before delivery; 10 units S$23.653 incl GST before delivery. These are public listing snapshots, not reserved stock. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728) lists 9,748 and S$3.62 before VAT; [Mouser Singapore](https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA) lists 1,220 and S$3.45.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) confirms US$1.10 per 1U below 45u; 20 × 1U = US$22 base. The page supports custom legends/profile/colors, up to 9 working days production and photo approval before dispatch. [Shipping policy](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations, but exact destination charge is calculated at checkout; Singapore transit is usually under a week after dispatch. Treat US$37 as an indicative base-plus-typical-shipping estimate only, not a confirmed Singapore landed cost. KAM profile, the user's exact 20 legends, photo proof and physical clearance remain unapproved.
- The current adapter search did not establish a matching purchasable SKU. Required input remains regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID for PJ-102A. Do not substitute 2.1 mm or 2.5 mm plugs. Continue current-limited 8.0 V bench-supply bring-up.

## Enclosure and manufacturing
- The enclosure project's saved board hash remains `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, different from active PCB hash `4eaaace2...`. Saved STEP/STL outputs remain unqualified against the active board; no rebuild was performed.
- Previously generated factory package remains blocked by H1–H4 BOM treatment, missing factory codes, visual review of placement entries, stock issues for R3 and DS1–DS8, and SW21 placement/orientation review. No new Gerbers, BOM, placement file, order list, inventory checklist or workbook was generated or altered.
- Current active project still needs a controlled reconciliation of component sourcing records and a current purchasing workbook/inventory checklist. No old workbook was promoted.

## Disposition
**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quote uploads, fabrication submissions or paid prints were made.
