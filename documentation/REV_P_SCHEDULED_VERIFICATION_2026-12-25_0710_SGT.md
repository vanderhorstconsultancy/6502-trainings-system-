# Rev P scheduled verification — 25 December 2026, 07:10 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state and repository verification
- Queried GitHub recent commits and PCBKit projects before work.
- Actual GitHub `main` HEAD at start: `99a1cef9c29ea66bc432eaab6ab357edab4bf0c8`. This supersedes the incorrect HEAD quoted in the 06:15 audit.
- Reviewed `manufacturing/RELEASE_STATUS.md`, the 06:15 audit and `purchasing/README.md`. Purchasing workbook and order/inventory CSVs are present in the release tree; no binary workbook or purchasing quantities were changed.
- Reviewed the PCBKit enclosure project and its saved progress. Its current board hash remains different from the active single-board PCB.

## Active electrical source
Reopened PCBKit single-board project `pvooy7m2oxmlqdp6v` and ran:

```
pcbkit check board.kicad_sch board.kicad_pcb --json --all
```

Result: exit 0, **0 errors**, **4 warnings**, all intentional board-only mounting-hole footprints H1–H4. Schematic findings: 0.

SHA-256:
- PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- Schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- Project: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

The 69 `not_in_the_set` messages remain PCBKit parts-catalogue/MPN coverage gaps, not electrical errors. SW21 external reset and 0.25 mm minimum clearance remain unchanged.

## Fresh local-only factory candidate
Ran `pcbkit factory board.kicad_pcb --through-hole --json` without `--quote` or external submission.

- 12 Gerber/drill/job outputs, zipped locally.
- 112 electrical references grouped into 81 BOM rows.
- 116 placement rows: 113 top and 3 bottom.
- 42 placements transformed to factory footprint positions; 74 remain at KiCad footprint positions and are flagged for visual review.
- Factory check exits HOLD because H1–H4 are on the board but absent from the BOM.
- R3 (LCSC C1371014) and DS1–DS8 (C6671987) are reported as zero stock by the current factory data.
- Many through-hole parts have no factory code and are not fitted by the factory.

These files are local candidates under PCBKit `build/factory/board/`; none were promoted to the GitHub release package. The 116-row export must not be treated as visually approved.

## Enclosure rebase attempt
- Rechecked the enclosure project's board hash: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the active PCB hash above.
- Copied the verified active PCB into a new, separate rebase-test folder and confirmed its hash matches the active source. Existing enclosure source and outputs were not overwritten.
- The copied enclosure script reached its build/export stage but failed because Python module `OCP` is unavailable (`ModuleNotFoundError: No module named 'OCP'`). `build123d` is installed, but that does not provide the required OCP export dependency.
- No STEP/STL/GLB or print plate was generated for the active PCB. Existing PETG case files remain historical and unqualified against this board.

## Fresh public procurement lookup
- Exact Kingbright SC56-11EWA: Element14 Singapore search result still exposes 430 in stock and 9-week manufacturer lead time, with GST-inclusive prices S$2.8885 at 1+, S$2.3653 at 10+, S$2.1582 at 25+. Planning totals: 8 = S$23.108; 10 = S$23.653 before delivery. These are displayed web observations, not reserved stock. Product page: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- Yuzu custom keycaps page confirms full choice of profile, colours and legends, photo approval before shipping, and US$1.10 per 1u for orders below 45u (20 caps = US$22 base). Its shipping guide says US$15 to most destinations, with country-specific price calculated at checkout; Singapore usually arrives in under a week after dispatch. Final exact KAM proof, MX cross compatibility, Singapore checkout and import fees remain open. Pages: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- Search did not identify an exact qualified regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm adapter. Examples with 2.1 mm or 2.5 mm plugs remain rejected. Continue current-limited bench-supply bring-up.

## Remaining gates and changes
- U5 socket supplier conflict and physical sample/body clearance remain unresolved.
- Classify H1–H4 as mechanical hardware in the factory/manufacturing BOM path without disguising their absence from the schematic BOM.
- Visually inspect 74 placement positions before release.
- Resolve R3 and display stock or plan manual sourcing/assembly.
- Restore OCP in the enclosure environment, then rebuild and check the case from the active PCB; retain physical and thermal first-article checks.
- Reconcile the seven U5-related workbook discrepancies only after socket fit and supplier selection are evidenced.
- No schematic, PCB, BOM quantities, order lists, inventory rows, workbook, release Gerbers, or existing enclosure outputs were changed. No orders, payments, quote uploads, paid prints or fabrication submissions.
