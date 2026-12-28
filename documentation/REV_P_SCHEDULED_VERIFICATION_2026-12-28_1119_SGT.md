# Rev P scheduled verification — 28 December 2026, 11:19 SGT

## Source review

- GitHub `main` latest prior commit at start of run: `baf26f0cde7c5539b2402ec42e70148def03e599`.
- Reopened the saved PCBKit electrical project `pvooy7m2oxmlqdp6v` and read its saved status before running checks.
- Active root files remain `board.kicad_pcb`, `board.kicad_sch`, `DESIGN.md`. PCBKit project status records the electrical design as awaiting J1 and independent KiCad library configuration.
- Native PCBKit check re-run: PCB 1 error / 0 warnings; schematic 0 electrical errors / 0 warnings. The only PCB error is J1 lead-hole fit. Current drilled slots are 1.60 × 1.00 mm; the checker reports the three PJ-202AH lead envelopes exceed them and recommends the parts-set footprint `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. This recommendation has not yet been applied or verified in an isolated board. The root project's existing `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod` remains the footprint assigned to J1.
- KiCad CLI 10.0.9 check against the root project still reports 22 DRC and 23 ERC findings. Inspection of the reports indicates these are project-specific `parts` footprint-library configuration warnings; DRC reports 0 unconnected items. Do not describe the independent CLI checks as clean.
- No electrical source file was changed.

## Workbook reconciliation finding

Installed/used the sandbox's normal Python package environment to inspect workbook cells (no workbook file was changed). There are two materially different workbook families:

- 31,057-byte family, SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`: the Current PCB BOM, Mouser Search and Assembly Socket BOM sheets are cell-identical to the 33,430-byte family. Its Other Suppliers sheet still lists Ktechs White-on-Black as the keycap candidate; it has newer case dimensions matching the active enclosure manifest and the AMPUL AM4262 adapter candidate.
- 33,430-byte family, SHA-256 `e4e688f82ef1db0d7e41620b0cf2ab45d48dd4d7f87d260bb09c521af2ced991`: the Other Suppliers sheet contains the newer Yuzu custom-keycap candidate and newer U5 socket caution; its Inventory Check and Assembly Socket BOM contain updated U5 notes. However, its case-top dimensions are stale against the active 10:10 enclosure manifest and its adapter note still says no qualified 8 V / 1 A SKU, despite the currently listed AM4262 candidate.
- These two families are not safely interchangeable as complete workbooks. The BOM sheets match, but each family has useful updates in different sheets. Neither was declared canonical and no workbook was overwritten. The next workbook task is a controlled merge of the newer Yuzu/U5 procurement rows with the active enclosure dimensions and current adapter qualification note, followed by cross-sheet consistency checks and a versioned new workbook.

## Current public sourcing checked

- AMPUL AM4262 product page freshly opened at 11:19 SGT: EUR 5.86 excl. VAT (EUR 5.857143 excl. VAT shown), page says in stock. It specifies 8 V DC, 1 A, 5.5 × 2.1 mm, centre-positive, 100–240 V AC input, 1 m cable and IP22. The page's delivery examples are EU destinations; Singapore delivery and landed cost are not established. It provides no sufficient ripple/regulation tolerance evidence. This remains a nominal candidate, not electrically qualified.
- DigiKey Singapore PJ-202AH page: S$1.18 ex-GST / S$1.2862 incl. GST at quantity one; 33,477 stock snapshot; 17-week standard lead time. Manufacturer's actual centre pin is 2.00 mm while mating standard is 2.1 mm. This is consistent with the 5.5 × 2.1 mm adapter plug, but does not resolve the PCB plated-slot error.
- Yuzu current custom page: US$1.10 per unit below 45u; 20u arithmetic = US$22. Shipping page says US$15 to most destinations, with exact Singapore checkout and any local import charges still to confirm. Current FAQ explicitly says custom sets from 10 keys, so 20 qualifies. Custom keycaps use MX cross mounts; Cherry and KAM profiles are available. KAM remains the project's preferred uniform profile, but the older workbook's Cherry profile is inconsistent and needs the canonical workbook merge. Photo approval is required before shipping.

## Enclosure and manufacturing

Previously read active enclosure project's dated `out_active_20261227` manifest: it matches active PCB SHA and passed 28/28 CAD checks. It is a CAD result only. The prior U10 model hotspot of 91.8 °C at 50 °C ambient exceeds the stated PETG 70 °C softening limit. Physical fit and thermal tests remain open. The 69 factory placement previews remain to be reviewed. No factory upload or print was performed.

## Release disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next actions:
1. Copy the PCBKit-recommended J1 footprint into a scratch board only, then run complete DRC including copper, mask, courtyard and board-edge checks; promote only if the full result is clean and mechanical dimensions are confirmed against the datasheet.
2. Reconcile the two workbook families into a newly versioned canonical workbook; retain source copies and record provenance.
3. Update Yuzu profile consistently to KAM across BOM, order and inventory sheets; do not place an order or approve artwork.
4. Keep AMPUL AM4262 as an unqualified nominal candidate; use current-limited 8.0 V bench supply for first bring-up.
5. Verify Y2 marking and 1 MHz output, inspect all 69 factory placements, and resolve enclosure thermal/material risk.
6. Re-run full configured-library KiCad DRC/ERC and refresh manufacturing archive only after electrical gates pass.

No orders, payments, supplier contact, factory upload, manufacturing submission or printing occurred.
