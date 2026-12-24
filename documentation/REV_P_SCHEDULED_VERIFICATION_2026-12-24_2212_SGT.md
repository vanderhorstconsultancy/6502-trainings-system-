# Rev P scheduled verification — 2026-12-24 22:12 SGT

## Active PCBKit source
Project: [Single Board Rev P](https://pcbkit.io/p/pvooy7m2oxmlqdp6v)

Fresh native check on the active root files:
- `board.kicad_sch` SHA-256: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb` SHA-256: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- PCBKit semantic errors: **0**.
- PCB warnings: **4**, all intentional board-only mounting footprints H1–H4 at (6,194), (229,194), (6,6), (229,6) mm.
- Schematic semantic findings: **0**.
- SW21 external reset wiring remains preserved in the existing design; no electrical source was changed. Required global/net-class clearance remains 0.25 mm per the previously recorded source configuration; this run did not claim independent DRC portability.

## Manufacturing reconciliation
Re-read the current committed root manufacturing files:
- `manufacturing/BOM.csv`: 112 unique electrical references.
- `manufacturing/PICKPLACE_ALL_FRONT.csv`: 109 rows and 109 unique references.
- The placement file omits **C14, C31 and C32**. No other placement-only references or duplicate references were found.
- `manufacturing/BOM_missing_MPN.csv` is empty, but this does not mean factory sourcing is complete: PCBKit's active parts-set audit still lists 69 reference-level sourcing/library coverage notices (including the user-owned Y2 with no MPN in its parts-set record). These are not native electrical errors.
- Do not use the 109-row placement file as a complete current assembly placement list. The previously generated 116-row THT candidate includes 112 electrical refs plus H1–H4, but 74 placements still need visual review and factory BOM/H1–H4 treatment remains unresolved. No candidate was promoted.

## Public procurement refresh
Checked 24 Dec 2026:
- Exact Kingbright SC56-11EWA at [Element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441): 430 shown in stock; 9-week manufacturer lead time; S$2.650 before GST / S$2.8885 including GST at 1+, and S$2.170 / S$2.3653 including GST at 10+. Eight at 1+ = S$23.108 including GST; ten at 10+ = S$23.653 including GST, before delivery. Stock and price are a public snapshot, not reserved.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps): previous verified base quote remains US$1.10 per 1U below 45 units (20 = US$22); final KAM profile, 20 legends, proof, physical clearance and exact Singapore checkout/shipping total remain unapproved.
- Adapter remains unqualified: no exact regulated 8 V DC, at least 1 A, centre-positive supply with 5.5 × 2.00 mm plug confirmed. Continue current-limited bench-supply bring-up; do not substitute 2.1 or 2.5 mm plugs.

## Enclosure and release
The enclosure project remains on a different PCB hash from the active board; its saved STEP/STL outputs are historical and not qualified against this source. OCP/CadQuery remain unavailable in that sandbox, so no rebuild was verified. Current purchasing workbook and inventory checklist are not present in the active single-board project root. No design, BOM quantities, order records, workbook, inventory, Gerbers, placements or enclosure outputs were modified.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quote uploads or manufacturing submissions.
