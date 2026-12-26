# Rev P engineering run — 27 December 2026, 07:16 SGT

## Baseline and source identity

- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Verified starting branch head: `e7125b04c6cb77bdf1542be9f22656985d0b0a9b`.
- Active PCBKit electrical project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Enclosure project: `pd3g6keqbojt7i36j`.
- Active root source hashes, independently recomputed in PCBKit:
  - `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- No electrical source files were modified in this run.

## J1 manufacturer evidence — important clarification

The current active J1 is Same Sky PJ-202AH. The official datasheet, revision 1.05 dated 24 July 2025, explicitly specifies a **2.0 mm centre pin**, 5.5 mm nominal mating plug outer diameter, 5 A / 24 V rating, right-angle through-hole construction, and a recommended PCB layout. The datasheet is at:

https://www.sameskydevices.com/product/resource/pj-202ah.pdf

The active PCB footprint `parts:BarrelJack_Pin2mm_PJ-202AH` was inspected directly. Its pad centres are local (0,0), (6.0,0), and (3.0,-4.7) mm, matching the published layout's 6.0 mm terminal span and 4.7 mm third-terminal offset. Current plated oval drills are:
- Pad 1: 1.6 × 1.0 mm
- Pad 2: 1.6 × 1.0 mm
- Pad 3: 1.0 × 1.6 mm

This is a stronger centre-position comparison than the earlier reports, but it is **not a full manufacturer-CAD overlay**. The PDF's raster drawing was not available for precise extraction in this run, and no physical sample was measured. Therefore retain the current footprint; do not enlarge drills or claim complete mechanical qualification.

The nominal 5.5 × 2.1 mm plug language in the footprint value should be understood as the common plug designation mating to a 2.0 mm centre pin; the datasheet calls the jack centre pin Ø2.0 mm. Confirm the adapter plug physically before purchase.

## Electrical checks and library configuration

- KiCad CLI version: 10.0.9.
- A fresh DRC run reported 22 issues, all `lib_footprint_issues` warnings stating that the project-local `parts` footprint library is not enabled.
- A fresh ERC run reported 23 issues: 22 project-local `parts` footprint-link warnings and one unresolved empty-library footprint-link warning.
- DRC reported **0 unconnected items**.
- The project-local `fp-lib-table`, `sym-lib-table`, `parts.pretty` and `parts.kicad_sym` exist. Supplying standard KiCad library paths, `KIPRJMOD`, and an isolated KiCad config did not make the CLI recognise the project-local library. This is a tooling/configuration issue still to resolve, not grounds to dismiss the warnings.
- No clean configured-library DRC/ERC sign-off is claimed.

## Current purchasing and release files

The GitHub tree contains current purchasing records under `purchasing/` and multiple historical/release workbook copies. The current root purchasing workbook is not present as a directly usable current `.xlsx` in the tree; the dated 7 Dec workbook is split into XZ parts and other release copies have differing blob hashes. Do not assume all workbook copies are canonical or byte-identical without materialising and comparing their contents.

The current public price check file is `purchasing/PRICE_CHECK_2026-12-27.md`; this run did not replace its historic prices with unverified checkout values. The current active BOM and supplier CSVs were not changed.

## Adapter and keycaps

- Adapter remains provisional. The active jack is PJ-202AH and the datasheet's 2.0 mm centre-pin specification is now explicitly recorded; a seller's generic “5.5 × 2.1 mm” plug label alone is not physical fit proof. Voltage, polarity, regulation, ripple, safety approvals and Singapore delivered cost must be qualified against the active board's actual power design before ordering.
- Keycaps remain unapproved. A new Singapore keycap search found local catalogues and generic custom-print listings, but none proves the exact required 20 × 1U legends, MX cross fit and chosen KAM profile as a complete orderable set. Do not substitute a generic full keyboard set.

## Enclosure

PCBKit's saved project status still records the regenerated PETG enclosure and 28/28 CAD checks from the previous run. This run did not regenerate the enclosure or perform a physical print. The earlier thermal concern and PETG-versus-ASA decision remain open. Do not print based solely on CAD checks.

## Release disposition

**Engineering candidate only — fabrication hold.** Outstanding items:
1. Obtain/inspect manufacturer-native J1 CAD or measure a physical jack and confirm all plated-slot geometry.
2. Resolve project-local KiCad library loading and rerun configured DRC/ERC.
3. Reconcile current purchasing workbook, BOM, order lists and inventory from a verified canonical source.
4. Confirm adapter voltage/polarity and qualify its electrical/safety characteristics and delivered price.
5. Approve keycap artwork and verify the 20-key legend/fit proof.
6. Decide PETG versus ASA; perform physical enclosure fit/strength and thermal tests.
7. Perform first-article electrical, power, ripple and thermal testing.

No purchases, payments, factory submissions, printing or irreversible external changes were made.
