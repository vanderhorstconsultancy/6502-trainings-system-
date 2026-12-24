# Rev P scheduled verification — 24 December 2026, 19:15 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Fresh active-source check
Reopened PCBKit single-board project `pvooy7m2oxmlqdp6v` and ran:

`pcbkit check board.kicad_sch board.kicad_pcb --json --all`

Result: exit 0, **0 errors and 4 warnings**. The four warnings are only the intentional board-only mounting holes H1–H4 at (6,194), (229,194), (6,6), and (229,6) mm. The electrical parts-set report still lists 69 unmatched schematic references; these are library/sourcing coverage messages, not electrical errors.

## Y2 clarification — not a new procurement requirement
The active schematic explicitly describes Y2 as a **user-owned 1.000 MHz, 5 V TTL CPU oscillator**. Its symbol value is `1.000 MHz TTL CPU oscillator (user-owned)`; the CPU-clock notes say it drives U1 PHI0 directly, with no CPU divider. The design notes also explicitly say the user-owned Y2 oscillator drives PHI0. Therefore the blank Y2 MPN/LCSC fields should **not** be treated as a missing supplier item or a blocker to buying the BOM. Keep Y2 outside the purchase list unless the owner later asks to source a replacement. The exact physical oscillator marking and electrical output compatibility still need to be checked before fitting; no specific manufacturer/model can be inferred from the schematic. Do not invent an MPN or add a library part.

This corrects the 18:19 note's description of Y2 as a sourcing gap requiring identification for library completion. The true procurement gap count is therefore 24 distinct MPN groups plus one intentionally user-owned, unnumbered Y2 item, among 69 unmatched references.

## Adapter search refresh
Fresh public search on 24 Dec 2026 again found only unsuitable candidates:
- [Jex 8 V / 1 A](https://www.jex-electronics.com/pa8v1a.html): 5.5 × 2.1 mm, centre-positive, out of stock.
- [AMPUL 8 V / 1 A](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm): 5.5 × 2.1 mm.
Neither matches the required 5.5 × 2.00 mm plug. No compliant regulated 8 V DC, ≥1 A, centre-positive supply was qualified. Continue current-limited bench bring-up; do not force a 2.1 mm plug into the PJ-102A jack.

## Other release gates unchanged
- The exact Kingbright SC56-11EWA distributor sourcing and prices remain as recorded in `manufacturing/PROCUREMENT_ADDENDUM.csv`; no quantity or supplier change was made.
- Yuzu custom keycaps remain provisional: 20 × 1U, US$22 base, KAM preferred, with artwork/proof, MX-stem fit, physical clearance and final Singapore landed cost pending.
- Factory placement review, factory-code/stock reconciliation and enclosure rebasing remain open. The enclosure PCB hash still differs from the active PCB; historical STEP/STL are not qualified against the current board.
- No BOM, order list, inventory, workbook, schematic, PCB, Gerber, placement or enclosure output was changed.

No orders, payments, quote uploads, fabrication submissions or paid prints were made.

**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**
