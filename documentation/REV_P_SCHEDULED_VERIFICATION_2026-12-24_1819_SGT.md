# Rev P scheduled verification — 24 December 2026, 18:19 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Source and native verification
Reopened GitHub `main` and the authoritative PCBKit single-board project `pvooy7m2oxmlqdp6v`. GitHub `main` at the start of this run was `69545397d6bc9ff2bbc7492537daa128694d362e`.

Fresh root SHA-256 values in PCBKit:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` on those explicit root files; exit 0, **0 errors and 4 warnings**. All four warnings are intentional board-only mechanical mounting holes H1–H4 at (6,194), (229,194), (6,6), and (229,6) mm. Schematic electrical findings: 0. This is a native semantic check, not independent fabrication-house DFM or physical validation.

SW21 remains a four-pad landing for the user's external wired momentary reset switch: pads 1+3 = RESET_N; pads 2+4 = GND. The 0.25 mm global/net-class clearance requirement remains in the project.

## New sourcing-gap breakdown
The native parts-set report contains **69 unmatched schematic references**, but they reduce to **25 distinct MPN groups**, including one incomplete Y2 record with no MPN or LCSC field. Most reference repetition is shared parts: 20 MX2A-11NW switches, 8 SC56-11EWA displays, 13 Vishay K104K15X7RF5TH5V capacitors, and 6 K104K10X7RF5UL2 capacitors. This is a library coverage / sourcing-data gap, not 69 electrical faults.

Exact grouped records are saved in PCBKit as `audit_20261224_1819_parts_gap.csv` (25 rows plus header; SHA-256 `68233694bf85144ea20545e2a7c6fd81a5f1211d5d3b2d21b7863c2d9027f32a`). No MPNs or schematic fields were changed. Several MPNs are already represented in the GitHub electrical BOM; the native warning means they are not represented in the PCBKit parts set, not necessarily absent from the procurement BOM. Y2 is the one clear incomplete MPN field in this report and needs a verified oscillator marking/datasheet before a library record can be completed.

## Current public procurement refresh
- Exact Kingbright SC56-11EWA at [element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441), order code 1142441: page opened 24 Dec 2026. It now shows **893 in stock**, 400 incoming, 3–4 business days (UK stock), and 9-week manufacturer standard lead time. Prices: S$2.570 ex-GST / S$2.8013 incl. GST at 1+; S$2.050 / S$2.2345 at 10+. Eight at the 1+ tier = **S$22.4104 incl. GST** before delivery; ten at the 10+ tier = **S$22.345 incl. GST** before delivery. Stock is a snapshot, not reserved.
- [DigiKey Singapore](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728) surfaced 9,748 at S$3.62 ex-VAT; [Mouser Singapore](https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA) surfaced 1,220 at S$3.45. Element14 remains the lowest surfaced price at the relevant quantities.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps): 20 × 1U at US$1.10/u = **US$22 base**. It supports custom legends/profile/colour, up to 9 working days production, and sends a photo proof before dispatch. Its [shipping page](https://yuzukeycaps.com/guides/orders/shipping) states US$15 to most destinations and that Singapore delivery is usually under a week after dispatch; exact shipping is checkout-derived and import fees may apply. KAM remains preferred, but actual artwork/proof, exact 20 legends, MX stem and physical clearance are not yet approved.
- Adapter search: [Jex 8 V / 1 A](https://www.jex-electronics.com/pa8v1a.html) is out of stock and explicitly 5.5 × 2.1 mm; [AMPUL 8 V / 1 A](https://ampul.eu/en/module/producttopdf/view?id_product=3857) is 5.5 × 2.1 mm. Both fail the exact 2.00 mm plug requirement. No compliant regulated 8 V DC, >=1 A, centre-positive 5.5 × 2.00 mm supply was qualified. Continue current-limited 8.0 V bench bring-up; do not substitute 2.1 or 2.5 mm plugs.

## Manufacturing and enclosure
The previous fresh factory export remains 112 electrical references in 81 grouped factory BOM rows and 116 THT placements including H1–H4; 74 placement positions still need visual review, and 38 grouped factory BOM rows lack LCSC codes. R3 and DS1–DS8 factory-stock flags remain unresolved. No new factory package, placement file, or JLCPCB quote was generated in this run.

The enclosure PCBKit project `pd3g6keqbojt7i36j` remains on a different PCB hash (`dff3cb57...`) from the active board (`4eaaace2...`). Its OCP/CadQuery dependencies are unavailable in the current sandbox; historical STEP/STL outputs remain unqualified against the active board. No enclosure output was changed.

## Changes made and verification
Updated only the existing `manufacturing/PROCUREMENT_ADDENDUM.csv` display sourcing row with the fresh Element14 price/stock snapshot and corrected quantity totals. No BOM quantities, schematic, PCB, order quantities, inventory ownership, workbook, Gerbers, placements or enclosure files were changed.

The 25-group parts-gap CSV is an audit artefact in the PCBKit sandbox; it was not represented as a committed GitHub file. No orders, payments, quote uploads, fabrication submissions or paid prints were made.

Next gates: identify Y2 from the actual oscillator marking/datasheet; add/verify library records only against existing MPNs and footprint evidence; complete the 74 placement visual checks and factory-code/stock reconciliation; rebase the enclosure against the active PCB; then reconcile the workbook and inventory from verified source records.

**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**
