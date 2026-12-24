# Rev P scheduled verification — 25 December 2026, 05:13 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Source review
- Re-read GitHub main. Starting HEAD: `6fa3893525dd9f450cdf3fa4fb143fb7189de479`.
- Re-read current `manufacturing/RELEASE_STATUS.md`, purchasing release README and the 04:19 audit. The purchasing workbook and CSV checklist/order records exist under `release/05_purchasing/`; canonical editable source is `purchasing/`. The seven U5 workbook-cell differences remain unresolved.
- Reopened PCBKit authoritative single-board project `pvooy7m2oxmlqdp6v`; root device config points to `board.kicad_pcb`, with matching root `board.kicad_sch` and `board.kicad_pro`.

## Fresh active-root verification
Command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all` (exit 0).
- Errors: **0**.
- Warnings: **4**, exactly the intentional board-only H1–H4 mounting-hole footprints.
- Schematic findings: **0**.
- SHA-256 schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- SHA-256 PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- SHA-256 project: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.
- The same 69 reference-level `not_in_the_set` messages remain parts-catalogue/MPN coverage gaps, not electrical errors.

## New factory-export finding
A fresh local-only `pcbkit factory board.kicad_pcb` candidate without `--through-hole` creates the bare-board Gerbers and BOM but intentionally emits **zero placements** because this board is through-hole. This default output must not be mistaken for a complete placement export.

Regenerated correctly with `pcbkit factory board.kicad_pcb --through-hole` into `audit_20261225_0513/factory_tht/`:
- 116 placement rows (112 electrical references plus H1–H4).
- 112 parts across 81 grouped BOM lines.
- Gerber ZIP held against the active board by the factory checker.
- Factory check still exits 1 because H1–H4 are on the PCB but absent from the schematic/BOM.
- Factory placement review still requires visual inspection; the checker lists 74 non-factory-transformed positions for preview.
- No LCSC number for many THT parts means they are not factory-fitted; current stock blockers include R3 (C1371014, 0 stock) and DS1–DS8 (C6671987, 0 stock).
- No external quote, upload or submission was made. Candidate remains local-only and is not promoted to release.

## Other unresolved gates (unchanged)
- U5 socket: README and inventory candidate conflict; sample/body clearance and landed Singapore price missing. Preserve procurement hold and existing 0.80 mm footprint.
- Enclosure source board hash differs from active PCB; saved STEP/STL/GLB are not qualified against current board.
- Adapter: no exact regulated 8 V DC, >=1 A, centre-positive, 5.5 x 2.00 mm SKU qualified.
- Keycaps: US$22 base for 20 custom 1U caps is a supplier planning figure only; exact KAM profile, MX stem, legend proof, fit and Singapore checkout remain unconfirmed.
- Existing public display price/stock snapshots in prior audit are not reserved and must be rechecked at checkout.

## Changes and safety
- No schematic, PCB, BOM quantity, order list, inventory row, workbook, Gerber release, placement release or enclosure output changed.
- Fresh factory artifacts are retained only in the dated local audit folder.
- No orders, payments, external quote uploads, fabrication submissions or paid print jobs.
- Next work: inspect all 116 placements in a visual factory preview, resolve H1–H4 BOM classification, U5 sample fit, sourcing coverage and enclosure rebase before any release.
