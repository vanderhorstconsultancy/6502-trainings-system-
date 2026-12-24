# Rev P scheduled verification — 24 December 2026, 21:18 SGT

## Scope and source state
Reopened the active PCBKit single-board project `pvooy7m2oxmlqdp6v` and checked the root schematic/PCB before any changes.

- Native PCBKit check: **0 errors, 4 warnings**.
- All four warnings are board-only mechanical mounting footprints H1–H4 at (6,194), (229,194), (6,6), (229,6) mm.
- `board.kicad_sch` SHA-256: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- `board.kicad_pcb` SHA-256: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- SW21 remains wired for external reset: pads 1+3 RESET_N; pads 2+4 GND. The 0.25 mm minimum-clearance requirement remains documented. No electrical source changed.

## Important Y2 record discrepancy
The schematic value explicitly says Y2 is a user-owned 1.000 MHz 5 V TTL oscillator and excludes it from procurement. The current BOM row likewise says CONFIRMED OWNED but says the exact MPN is not recorded. However, `DESIGN.md` clock-domain audit text identifies the oscillator as ECS-100A-010 and gives its TTL electrical characteristics.

This is a documentation discrepancy, not a reason to buy another oscillator. The ECS-100A-010 is a documented design identity, but the physical user's oscillator has not been inspected in this run. Do not overwrite the BOM's "exact MPN not recorded" statement until its actual can marking is checked. The native parts-set audit still lists Y2 as unmatched because it has no MPN/library entry; that warning is not an electrical error.

## Current public procurement checks
- Element14 Singapore's live SC56-11EWA product page (checked 24 Dec 2026) lists **893 in stock**, 400 incoming, and a **9-week manufacturer lead time**. Price including GST: 1+ S$2.8013 each; 10+ S$2.2345 each. Planning total: 8 at 1+ = **S$22.4104 incl GST**; 10 at 10+ = **S$22.345 incl GST**. Delivery is additional; stock is a public snapshot, not reserved. Product: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- Yuzu custom keycaps page remains current: under 45u, US$1.10/u; 20 × 1U = **US$22 base**. It supports custom profile/colour/legends and photo approval. Shipping page says US$15 to most destinations, with exact destination amount at checkout; Singapore is usually under a week after dispatch. KAM remains a profile candidate, not approved until proof and MX-stem/enclosure fit are checked. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- No exact compliant external adapter was verified in this run. Requirement remains regulated 8 V DC, ≥1 A, centre-positive, 5.5 mm OD × 2.00 mm ID to mate with PJ-102A. 2.1 mm and 2.5 mm plugs remain rejected. Use the current-limited bench supply for bring-up.

## Manufacturing and enclosure
The saved root manufacturing files remain stale relative to the active PCBKit source: BOM and placement timestamps are 20 Dec, and the committed front placement file previously omitted C14, C31 and C32. The current top-level project still has no current purchasing workbook or inventory checklist; only archived copies were previously located. Do not reconstruct purchase quantities from old files without a fresh reference-level reconciliation.

The enclosure project still contains a PCB hash different from the active board and its sandbox lacks OCP/CadQuery; existing STEP/STL files are historical and not qualified against this board. No new enclosure output was generated.

## Disposition
**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No PCB/schematic edits, BOM quantity changes, workbook/inventory promotions, purchases, payments, quote uploads or fabrication submissions were made. Next engineering work: reconcile Y2's physical marking against the ECS-100A-010 design note; regenerate and visually review placements from the active board; rebase enclosure source; then rebuild the purchasing workbook and inventory from the verified BOM.
