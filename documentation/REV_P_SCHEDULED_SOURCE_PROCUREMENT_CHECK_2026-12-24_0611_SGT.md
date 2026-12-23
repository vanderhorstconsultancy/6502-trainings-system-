# Rev P scheduled source and procurement check — 24 December 2026, 06:11 SGT

## Baseline reviewed
- GitHub repository: [vanderhorstconsultancy/6502-trainings-system-](https://github.com/vanderhorstconsultancy/6502-trainings-system-) branch `main`; latest observed commit before this documentation update: `30194d77377e95c9896658aa4e52f2774b940382`.
- PCBKit authoritative active project: `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”. The separate enclosure project remains `pd3g6keqbojt7i36j` and is not treated as the electrical source.
- Active root source files exist: `board.kicad_sch`, `board.kicad_pcb`, `board.kicad_pro`.
- SHA-256: PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.

## Fresh native check
Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against the explicit active root files. Result: **0 errors, 4 warnings**. All four are H1–H4 PCB mounting-hole footprints absent from the electrical schematic. The native checker also enumerates MPN/LCSC records absent from PCBKit's local parts set, including displays, passives, switches, ICs, oscillators and connectors. This does not constitute an electrical error, but it is an assembly sourcing/library qualification gap.

Both `fp-lib-table` and `sym-lib-table` exist in the project root. The project-specific `parts` entries use `${KIPRJMOD}` paths. This is positive evidence that project-local tables exist, but it does not establish a clean workstation DRC/ERC: system library variables and standard KiCad libraries still need validation in an independent clean configuration. No library table or source file was changed.

## Purchasing/manufacturing consistency
The current project root has `manufacturing/BOM.csv`, `BOM_NOTES.md`, `PICKPLACE_ALL_FRONT.csv`, `PICKPLACE_SMD_FRONT.csv` and a procurement addendum. No current top-level purchasing workbook or inventory checklist was found. The only workbook discovered in this tree is `old-disk-2026-12-19/purchasing/6502_RevP_Order_and_Inventory.xlsx`, which is an archived copy, not evidence of a current synchronized workbook. Existing BOM and pick/place exports are dated 20 Dec, before the active source correction on 23 Dec, so they should not be treated as regenerated from the current board. Do not copy the archived workbook forward or modify purchasing quantities without reconciliation.

## Current public keycap information checked 24 Dec 2026
- Yuzu custom keycaps: US$1.10 per 1U below 45u; 20 custom 1U caps = US$22 base. The shipping guide says US$15 to most destinations, with exact shipping calculated at checkout; Singapore usually under a week after dispatch. Custom production includes a photo proof for approval. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping .
- A separate predesigned KAM set page starts at US$54 and is not equivalent to the custom 20-legend order: https://yuzukeycaps.com/keycap-sets/kam . Keep custom KAM-profile 20-key option provisional pending artwork proof, MX stem fit, installed roof/adjacent-key clearance and checkout total.

## Adapter and display sourcing
No exact regulated 8 V DC, >=1 A, centre-positive 5.5 mm OD × 2.00 mm ID adapter SKU was verified on this run. Do not substitute 2.1 mm or 2.5 mm plugs for the PJ-102A. Use current-limited 8.0 V bench supply for bring-up. The latest previous Element14 Singapore snapshot for exact Kingbright SC56-11EWA was 430 listed in stock, 9-week manufacturer lead time, S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10; this is a prior snapshot, not a newly verified live stock/price result.

## Disposition
No electrical source, BOM quantities, order lists, inventory checklist, workbook, Gerbers, placement files or enclosure outputs were changed. Enclosure remains hash-mismatched against active PCB; no fresh CAD rebuild. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quote uploads, fabrication submissions or paid print jobs.
