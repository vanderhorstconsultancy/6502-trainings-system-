# Rev P scheduled verification — 25 December 2026, 02:17 SGT

**Disposition: HOLD — first-prototype engineering candidate only. No fabrication or production approval.**

## Source review
- GitHub `main` latest commit observed before this audit: `45a66b441355d78055e0da4ef770b3c0d4ab067d`.
- Authoritative PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Project reopened from saved state; root files rechecked.
- SHA-256 `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- SHA-256 `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.

## Native PCBKit check
Command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.

- Errors: **0**.
- Warnings: **4**, all board-only H1–H4 mounting-hole footprints absent from schematic.
- Schematic findings: **0**.
- The checker reports 69 reference-level part mappings not found in the parts set. This is a parts-catalogue/sourcing coverage gap, not 69 electrical design errors. It includes repeated capacitors, all eight displays, 20 keypad switches and several ICs. Do not describe these mappings as fully sourced.

The check does not independently prove physical SW21 continuity, actual switch orientation, electrical performance, thermal margins, or fabrication DFM. Preserve the established external reset arrangement (pads 1+3 RESET_N; pads 2+4 GND) and 0.25 mm minimum-clearance requirement; no board or schematic edits were made.

## Purchasing files
The GitHub purchasing workbook exists at `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx` (retrieved as binary/base64; blob SHA `8882f71c2661d65585a533c9dae72e02d5d97286`). The release README states that the PCBKit-local workbook differs in seven U5-related cells and must not be overwritten by the older GitHub copy.

A further documentary conflict needs reconciliation before changing U5 procurement status:
- `release/05_purchasing/README.md` identifies E-TEC LOP-624-S083-95 as the preferred dimensional candidate, with Singapore supply/landed price unconfirmed.
- `Inventory_Checklist.csv` identifies TruConnect/Rapid 22-1727 as a drawing-qualified candidate, MOQ 5, 6 listed in stock, £1.12 each at 5+, but says procurement hold and requires sample/body-clearance confirmation.
- The conservative U5 drill-fit hold must remain; do not select or buy either candidate until the workbook, drawing and active 0.80 mm drill evidence are reconciled.

The purchasing folder also contains the per-reference BOM, inventory checklist and supplier order CSVs. No purchasing quantities or ownership statuses were changed.

## Current public sourcing observations
- Element14 Singapore product page for Kingbright SC56-11EWA reports 430 in stock and nine-week manufacturer lead time. Listed GST-inclusive unit prices: S$2.8885 at qty 1; S$2.3653 at qty 10; S$2.1582 at qty 25. Thus eight at the qty-1 tier = S$23.108 before delivery; ten at qty-10 tier = S$23.653 before delivery. Public stock/price is a snapshot, not reserved supply. Product page: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- Yuzu custom keycaps page confirms US$1.10/u for sets below 45u; 20 x 1U = US$22 base. Shipping guidance says US$15 to most destinations and Singapore is usually under a week after dispatch, but exact Singapore checkout amount and duties remain unconfirmed. Custom page: https://yuzukeycaps.com/custom-keycaps ; shipping: https://yuzukeycaps.com/guides/orders/shipping
- The CUI PJ-102A jack is specified for a 2.00 mm centre pin. This confirms the board jack geometry, not a qualified external supply. No exact regulated 8 V DC, >=1 A, centre-positive supply with 5.5 x 2.00 mm plug was verified. Keep 2.1/2.5 mm alternatives rejected and use a current-limited bench supply for bring-up. Datasheet: https://m.media-amazon.com/images/I/81ZaJNEQ5JL.pdf

## Enclosure and manufacturing
Earlier recorded enclosure PCB hash differs from the active board hash above. The case project sandbox previously lacked OCP/CadQuery, so saved STEP/GLB outputs remain historical and are not qualified against this board. Existing 109-reference placement file is short of the 112 electrical BOM references (C14, C31, C32 missing); fresh candidate placements require visual inspection before factory release. Do not promote old placement/Gerber/STEP files as current.

## Next gates
1. Resolve U5 socket candidate discrepancy against the actual active footprint drill/body dimensions and workbook cells.
2. Visually inspect placement candidates; regenerate BOM/positions only from the verified active PCB.
3. Rebase and mechanically revalidate enclosure on active PCB hash.
4. Complete remaining factory part-code/stock checks and reconcile all purchasing workbook/CSV status cells.
5. Obtain final keycap legend/profile/fit proof and exact Singapore checkout total.
6. Qualify the exact 8 V supply plug and electrical rating; then perform first-article power, ripple, thermal, clock, UART, keypad, display and memory tests.

No purchases, payments, quote uploads, fabrication submissions or paid print jobs were made. No electrical design or purchasing quantity was changed.
