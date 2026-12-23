# Rev P scheduled engineering refresh — 23 December 2026, 19:18 SGT

## Current source verification
Reviewed GitHub `main` and the authoritative PCBKit root project `pvooy7m2oxmlqdp6v`. GitHub HEAD at the start of this run was `21a3d776572b7acb130d52055a327275153ba4fe`.

Fresh active-root hashes:
- PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- Schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- Project: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Fresh native check: 0 semantic errors, 4 warnings (H1–H4 intentional board-only mechanical mounting holes). KiCad DRC reports 22 warnings, zero unconnected pads; KiCad ERC reports 23 warnings. These remain custom `parts` library configuration/link warnings. The global and all eight net classes remain 0.25 mm. No copper-clearance violation was reported. SW21 remains four pads, with pads 1+3 RESET_N and pads 2+4 GND, for an external momentary switch wired between one pad from each group.

## Current public sourcing check — 23 December 2026
### Keycaps
Yuzu's current custom keycap page confirms $1.10 per 1U for orders below 45U, fully custom legends/profile, dye-sublimation and photo approval before dispatch. Twenty 1U caps therefore have a $22 base price. Current shipping guidance lists $15 to most destinations, and says Singapore deliveries are usually under a week after dispatch; exact Singapore checkout price must still be confirmed at checkout. Production is up to 9 working days. KAM profile is available on the current themed-set catalogue, but exact custom 20-key KAM selection/price and the final photo proof still need confirmation. Preferred candidate remains 20 uniform-height 1U MX-cross-stem caps with legends `0–9, A–F, R, G, S, X`. No order placed.
Sources:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping
- https://yuzukeycaps.com/keycap-sets/kam

### Display sourcing correction
Element14 Singapore currently lists exact Kingbright SC56-11EWA with 430 in stock. Listed price is S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10; GST-inclusive figures shown are S$2.8885 and S$2.3653. Eight at the single-unit tier = S$23.108 incl GST before delivery. Ten at the qty-10 tier = S$23.653 incl GST before delivery (two spares). This is a public snapshot, not a reserved stock/checkout quote. DigiKey also lists 9,748 in stock at S$3.62 ex-VAT (S$3.9458 with VAT). The JLC stock snapshot in the local factory package showed zero for its LCSC code, so the element14 exact-MPN source is a plausible hand-solder procurement route, not proof of turnkey assembly.
Sources:
- https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728

### Adapter
No exact regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID adapter was verified in this run. Do not substitute a 2.1 mm or 2.5 mm tip for the PJ-102A. Continue current-limited 8.0 V bench supply for initial bring-up.

## Manufacturing and release
The latest active-root factory package still has unresolved H1–H4 BOM parity and placement preview review; 74 of 116 placements were previously flagged for visual review. The GitHub ASA enclosure output still references an older PCB hash and cannot be treated as current fit verification. No fresh JLCPCB upload, DFM acceptance, enclosure rebase, purchase or payment occurred. The BOM, order lists, inventory checklist and workbook were intentionally not changed: no adapter SKU or approved keycap artwork/checkout total is available, and the mechanical/factory blockers remain.

## Disposition
**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

Next gates: resolve mechanical-hole representation in the schematic/BOM without treating holes as purchased electrical components; make custom KiCad libraries portable and rerun clean DRC/ERC; rebuild GitHub KiCad archive and Gerbers from the active PCBKit root; review all factory placements and external DFM; rebase/revalidate ASA enclosure; confirm keycap proof and checkout; continue exact adapter sourcing; complete first-article electrical, thermal and mechanical tests.

No orders, payments, external quote uploads, fabrication submissions or paid prints were made.
