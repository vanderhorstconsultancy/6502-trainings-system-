# Rev P scheduled verification — 25 December 2026, 00:12 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state reviewed
- GitHub `main` at start: `5a3aee978147f21f099b1a037a7fb26c2ba0f537` (23:15 manufacturing audit, 24 Dec).
- Active PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Enclosure PCBKit project: `pd3g6keqbojt7i36j`.
- Existing GitHub release status and procurement addendum were read before checks.

## Active schematic and PCB
Fresh active-root hashes:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`

Native PCBKit check: **0 errors, 4 warnings**. All four are the known board-only mounting footprints H1–H4; no schematic findings. No source edits were made.

KiCad CLI 10:
- DRC: **0 unconnected pads, 0 footprint errors**; 22 reported violations are local `parts` footprint-library configuration warnings (library not enabled in the CLI configuration). This is not a clean portable-library DRC and is not a factory DFM approval.
- ERC: **0 errors, 23 warnings**, all local `parts` footprint-link configuration warnings.
- The 0.25 mm global/net-class clearance requirement and SW21 external-reset wiring remain unchanged (pads 1+3 RESET_N; pads 2+4 GND).

## Manufacturing file freshness
The active PCBKit manufacturing source remains newer than the committed export:
- `manufacturing/BOM.csv` and `manufacturing/PICKPLACE_ALL_FRONT.csv` timestamps: 20 Dec 2026.
- Active schematic and PCB timestamps: 23 Dec 2026.
- The previously verified reference comparison still applies: electrical BOM 112 references; old placement file 109 and missing C14, C31 and C32. The local fresh THT candidate has 116 rows including H1–H4, but 74 placements still need visual review. It is not promoted.
- The current factory audit reports 38 grouped BOM rows without LCSC codes. This is a grouped factory-code gap count, not 38 individual parts or a replacement for the 46/112 historical part-level count. R3 and DS1–DS8 factory-stock flags also remain unresolved.
- No BOM, placement, Gerber, order list, inventory or workbook was changed.

## Public supplier refresh (25 Dec 2026)
- Exact Kingbright SC56-11EWA remains listed by [Element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441): 430 in stock, 9-week manufacturer standard lead time; S$2.650 ex-GST (S$2.8885 incl. GST) at 1+ and S$2.170 ex-GST (S$2.3653 incl. GST) at 10+. Eight at 1+ tier = S$23.108 incl. GST; ten at 10+ tier = S$23.653 incl. GST, before delivery. This is a live public listing snapshot, not reserved stock.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) remains US$1.10/u below 45u, so 20 × 1U = US$22 base. Custom profile/legends and photo approval are supported; production is up to 9 working days. [Shipping guidance](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations and Singapore is usually under a week after dispatch, but exact Singapore checkout cost and any import charges are unconfirmed. KAM remains preferred, not approved; proof, MX-stem/physical fit and enclosure clearance remain open.
- No exact regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID adapter SKU was found. Reject 2.1 mm and 2.5 mm plugs. Continue current-limited 8.0 V bench-supply bring-up.

## Enclosure and release gates
The enclosure project PCB hash remains different from the active board hash. OCP and CadQuery are unavailable in that project sandbox; saved STEP/GLB outputs remain historical and are not qualified against the active PCB. No enclosure rebuild was attempted.

Remaining gates:
1. Visually review all 74 candidate placement positions and resolve H1–H4 treatment separately from the electrical BOM.
2. Resolve remaining factory codes and stock flags; regenerate and inspect manufacturing outputs from the active board.
3. Rebase and validate enclosure CAD against the active PCB.
4. Complete keycap proof and physical clearance check.
5. Qualify the exact adapter or retain bench supply for first bring-up.
6. Reconcile the purchasing workbook and inventory checklist only after the source quantities and purchasing choices are verified.

No purchases, payments, quote uploads, fabrication submissions or paid print jobs were made.
