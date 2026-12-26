# Rev P scheduled verification and sourcing refresh — 27 December 2026, 02:13 SGT

## Baseline and repository state
- Reviewed the live PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and the enclosure project `pd3g6keqbojt7i36j`, including their saved status.
- Queried GitHub commit history for `vanderhorstconsultancy/6502-trainings-system-` on `main`. The latest commit before this run was `75e5908205aa4863e8258c68254f98d7f58a458b` (message: `docs: record J1 manufacturer CAD download gate`). Several later commit SHAs claimed in earlier conversational progress messages were not present in the repository's returned recent commit history. Treat this verified GitHub history, not those unverified claims, as the baseline.
- The active PCB file SHA-256 is `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; active schematic SHA-256 is `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- PCBKit native `pcbkit check board.kicad_sch board.kicad_pcb --json --all` was rerun on the active project: 0 semantic errors and 4 warnings, all H1–H4 board-only mounting-hole footprints. It reports 68 `not_in_the_set` component/MPN coverage notices; these are not 68 missing BOM MPNs. Y2 remains without a recorded MPN in the active source. A fresh KiCad CLI DRC/ERC run was not performed in this run and is not claimed.

## J1 geometry and sourcing
- Active J1 is Same Sky PJ-202AH at (225.0, 175.0) mm, rotation 180°, footprint `parts:BarrelJack_Pin2mm_PJ-202AH`.
- KiCad geometry reader confirmed pad 1 at (225.0,175.0), land 2.6 × 2.0 mm, oval drill 1.6 × 1.0 mm; pad 2 at (219.0,175.0), same land/drill; pad 3 at (222.0,179.7), land 2.0 × 2.6 mm, oval drill 1.0 × 1.6 mm.
- Same Sky datasheet rev 1.05 (24 July 2025), page 2, publishes terminal centre layout and pin numbering but the retrieved drawing/text does not specify machine-readable plated-slot sizes. Terminal centre comparison alone does not qualify the oval drills. Keep J1 unchanged until the official CAD archive is obtained through the manufacturer’s normal browser terms/CAPTCHA flow or a physical sample is measured. No attempt to bypass the user-facing gate.
- Current DigiKey Singapore result identifies PJ-202AH / CP-202AH-ND, 5 A / 24 V, 2.0 mm actual centre pin, 5.5 mm OD / 2.1 mm mating plug designation, about 33,258 listed stock and 17-week manufacturer lead time. The current surfaced result did not expose a fresh SGD price; previous S$1.18 is not represented as a fresh price. Stock is unreserved.

## Procurement refresh
- Added a new exact-MPN sourcing row for the existing 20 × Cherry MX2A-11NW switches to `manufacturing/PROCUREMENT_ADDENDUM.csv`. Fresh surfaced listings: DigiKey Singapore S$2.40 each ex-VAT (S$2.616 incl VAT), 1,213 listed stock, 13-week standard lead; Mouser Singapore S$2.30 each at quantity 1, 2,295 listed stock, estimated 5-week factory production for quantities above stock; Ktechs Singapore local listing S$5.50 each and says in stock/pickup available. Indicative 20-piece base is S$48.00 at DigiKey ex-VAT or S$46.00 at Mouser before checkout charges. These are unreserved public listing snapshots, not quotes. Keep the existing MPN and footprint; confirm exact standard/unlubed configuration and pin fit before purchase.
- Refreshed display listing evidence in the addendum: element14 Singapore SC56-11EWA shows 430 listed stock, S$2.65 at qty 1 and S$2.17 at qty 10 (displayed ex-GST prices, with inclusive values shown on its page); DigiKey lists 9,748 and S$3.62; Mouser lists 1,220 and S$3.45 at qty 1. Preserve the existing MPN and manual-distributor distinction; no factory assembly stock claim.
- Yuzu custom page currently shows US$1.10/u for custom sets under 45u; 20 × 1U therefore indicates US$22 base. Shipping page states US$15 to most countries and exact cost is calculated at checkout; Singapore usually under a week after dispatch. KAM remains a preferred profile to confirm in the custom designer, with artwork, MX stem fit and installed clearance unapproved.
- AMPUL AM4262 product information still specifies 8 V DC, 1 A, inner-positive and 5.5 × 2.1 mm. The current search did not surface a fresh price; €5.86 remains only a previous listing snapshot. Regulation tolerance, ripple/noise, safety evidence and Singapore landed cost remain unqualified. Use current-limited 8.0 V bench supply for first bring-up.

## Procurement and enclosure file consistency
- Active `manufacturing/BOM.csv`: 112 data rows. `BOM_missing_MPN.csv`: header only, 0 data rows. `PROCUREMENT_ADDENDUM.csv`: 7 data rows after this refresh. `PICKPLACE_ALL_FRONT.csv`: 109 data rows. `PICKPLACE_SMD_FRONT.csv`: header only, 0 data rows. No BOM quantities, footprints, board or schematic were changed.
- No current canonical workbook exists in the active project root. Workbook files are under `old-disk/` and `old-disk-2026-12-19/`. Several copies are byte-identical duplicates (SHA-256 groups `e7a4d100...` and `e4e688f8...`); additional dated copies have different hashes and sheet sets (including 2026-12-07 and 2026-12-09 versions). Do not choose or overwrite one as canonical without reconciling sheet contents and revision lineage.
- Enclosure project files still include board snapshots with SHA-256 `dff3cb57...` and `4eaaace2...`, neither matching active PCB `b3192b4f...`. Existing base/top STEP, GLB, STL and 3MF files and manifest therefore remain stale for the active board. No enclosure rebuild or print release performed.

## Changes made and verification
- Only `manufacturing/PROCUREMENT_ADDENDUM.csv` was changed: added the Cherry MX2A-11NW exact-MPN supplier comparison and clarified that current adapter/J1 prices are not freshly confirmed. No hardware design, BOM quantities, workbook, inventory or manufacturing geometry was changed.
- No orders, payments, factory submissions, external uploads or paid printing were made.
- **Disposition: FABRICATION HOLD — first-prototype engineering candidate only.** Remaining blockers: official J1 CAD/physical slot qualification; configure/resolve local parts-set coverage and Y2 identity; fresh KiCad DRC/ERC on target workstation; reconcile workbook and inventory/order lists; rebase enclosure to current PCB; adapter electrical qualification; keycap artwork/profile/clearance approval; first-article electrical and thermal measurements.

## Sources checked 27 December 2026
- Same Sky PJ-202AH datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore PJ-202AH: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- DigiKey Singapore Cherry MX2A-11NW: https://www.digikey.sg/en/products/detail/cherry-americas-llc/MX2A-11NW/21738444
- Mouser Singapore Cherry MX2A-11NW: https://www.mouser.sg/en/ProductDetail/CHERRY/MX2A-11NW
- Ktechs Cherry MX2A-11NW local listing: https://ktechs.store/products/cherry-mx2a-11nw-lubed-blacks
- element14 Singapore SC56-11EWA: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- DigiKey Singapore SC56-11EWA: https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728
- Mouser Singapore SC56-11EWA: https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- AMPUL AM4262: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: https://yuzukeycaps.com/custom-keycaps
- Yuzu shipping: https://yuzukeycaps.com/guides/orders/shipping
