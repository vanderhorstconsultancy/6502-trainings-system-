# Rev P scheduled verification — 24 December 2026, 15:11 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Current source and native check

Reopened the saved PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. Root source files and SHA-256 values are unchanged:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four are board-only H1–H4 mounting-hole footprints at (6,194), (229,194), (6,6), and (229,6) mm. The electrical parts-set audit still identifies 68 reference/MPN/LCSC entries absent from its local set. This is a sourcing/library coverage issue, not a native electrical-check error.

## Newly quantified manufacturing reconciliation issue

Compared the saved manufacturing CSVs against the fresh native factory export already present in `audit_20261222_1111`:
- `manufacturing/BOM.csv`: 112 rows and 112 unique references.
- `manufacturing/PICKPLACE_ALL_FRONT.csv`: 109 rows and 109 unique references; it omits C14, C31 and C32 from the 112-reference BOM.
- `audit_20261222_1111/positions_tht.csv`: 116 rows and 116 unique references. Relative to the 112-reference BOM, the only additional references are H1–H4.
- `audit_20261222_1111/bom.csv`: 81 grouped factory BOM rows. This is a grouped purchasing export, not a one-row-per-reference electrical BOM.

This establishes a concrete document-control mismatch: the saved pick-and-place CSV is not reference-complete against the saved BOM, and the fresh through-hole placement export includes four mechanical holes absent from the schematic BOM. Do not use the old pick-and-place file as a complete assembly placement list. Do not add H1–H4 as electrical BOM parts; keep them in the separate mechanical hardware schedule.

No source, BOM, placement, workbook, inventory or manufacturing file was edited in this run.

## External sourcing rechecked

Element14 Singapore currently lists the exact Kingbright SC56-11EWA at 430 stock, with 9-week manufacturer lead time. Displayed tiers include S$2.650 (S$2.8885 incl. GST) at 1+ and S$2.170 (S$2.3653 incl. GST) at 10+. DigiKey Singapore lists 9,748 and Mouser Singapore 1,220; their displayed single-unit prices are higher. These are live listing observations, not guaranteed allocation or delivered quotes.

Yuzu's current custom-keycap page confirms US$1.10 per 1U for orders under 45u, making 20 custom 1U keys US$22 before shipping. The shipping page says US$15 to most destinations and Singapore delivery is usually under a week after dispatch; actual destination pricing is calculated at checkout. Key legends, profile proof and installed clearance remain unapproved.

No qualified exact external adapter was found. The current 8 V / 1 A Jex listing is out of stock and specifies a 5.5 × 2.1 mm plug, which is incompatible with the confirmed PJ-102A 5.5 × 2.00 mm board jack. Do not substitute it. Continue current-limited bench-supply testing.

## Enclosure

The enclosure project's authoritative PCB hash remains `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, different from the active PCB hash above. OCP and CadQuery are absent in the current enclosure sandbox. Existing STEP/STL outputs remain unqualified; no rebuild was attempted.

## Release gates

1. Regenerate the complete pick-and-place output from the exact active PCB and verify all references, including C14/C31/C32 and mechanical H1–H4 treatment.
2. Reconcile the 112-reference electrical BOM, 81-row grouped factory BOM, supplier codes, order list, inventory checklist and workbook from one controlled source.
3. Resolve custom-library portability and remaining component sourcing gaps.
4. Rebase and rebuild the enclosure against the active PCB, then verify STEP/STL dimensions.
5. Qualify the exact regulated 8 V DC, ≥1 A, centre-positive, 5.5 × 2.00 mm adapter and approve keycap proof/fit.
6. Complete first-article electrical, thermal and mechanical tests.

No orders, payments, quote uploads or fabrication submissions. **HOLD — first-prototype engineering candidate only; not production-approved.**
