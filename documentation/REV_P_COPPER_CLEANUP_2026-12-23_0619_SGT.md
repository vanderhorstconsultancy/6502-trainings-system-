# Rev P scheduled engineering check — 23 December 2026, 06:19 SGT

**Disposition: FABRICATION HOLD — first-prototype candidate only.** No purchase, payment, quote upload, fabrication submission or paid print was made.

## Reopened source and native verification
- Reopened GitHub `main`, the authoritative PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, and the saved project status before editing.
- Active PCBKit schematic SHA-256 is unchanged: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`.
- Active PCB SHA-256 changed from `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f` to `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`.
- Baseline native check: 3 errors and 15 warnings. PCBKit identified eleven short same-net overlapping track fragments as redundant, each with a longer segment still connecting the same copper.
- Removed only those eleven fragments (8.4 mm total) and refilled both copper pours. Fresh native check: **3 errors, 4 warnings**. All eleven `tracks_stacked` warnings are gone. Remaining: two SW21 joined-apart schematic errors, one SW21 footprint-land mapping error, and four H1–H4 board-only mounting-hole warnings.
- This verified cleanup is in the live PCBKit project. The GitHub KiCad source archive has not yet been regenerated from this changed board. This report is not a synchronized source release; do not use the older archive or its Gerbers as the current board.

## SW21 and mounting holes
- B3F-1000 component-set pin pairs are 1+3 and 2+4; current schematic places each internally joined pair on separate RESET_N and GND nets. Current footprint swaps lands 2 and 3 relative to the canonical PCBKit footprint.
- Do not correct symbol, nets, footprint and copper until physical switch/logo orientation and continuity are established. No physical evidence was available on this run.
- H1–H4 remain intentional mechanical-only board holes. Their BOM/schematic policy remains open.

## Current public sourcing check
- Kingbright SC56-11EWA: element14 Singapore lists 430 in stock; S$2.650 ex-GST / S$2.8885 incl-GST at quantity one. Eight = S$23.108 incl-GST before delivery. DigiKey lists the same MPN at 9,748 and S$3.62 ex-GST; Mouser lists 1,220 at S$3.45. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- Yageo MFR-25FTE52-63K4 (R3): DigiKey Singapore lists 1,010 in stock, S$0.140 ex-GST / S$0.1526 incl-GST at quantity one; 18-week manufacturer lead time. https://www.digikey.sg/en/products/detail/yageo/MFR-25FTE52-63K4/9140339
- Yuzu custom keycaps: official page lists US$1.10/u below 45u. Twenty 1U caps indicate US$22; shipping is US$15 to most destinations, exact charge at checkout. Custom production up to nine working days, then photo approval; Singapore delivery usually under a week after dispatch. KAM remains preferred, but artwork, exact kit contents, MX stem and physical clearance remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping
- No compliant adapter found. Requirement remains regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID for CUI PJ-102A. Fresh Singapore results include 9 V AC/AC with 5.5 × 2.5 mm and 9 V DC with 5.5 × 2.1 mm; neither qualifies. Continue current-limited 8 V bench-supply bring-up. Sources: https://www.battery.com.sg/product/ac-9v-1a-ac-ac-adapter-voltage-converter ; https://www.battery.com.sg/product/it/led/led-product/9v-1a-singapore-safety-mark-adapter ; https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector

## Manufacturing, enclosure and records
- No new factory package was released. SW21 and H1–H4 remain blockers; factory placement/orientation preview and manual hand-assembly sourcing remain required.
- Keep the separate PCBKit PETG enclosure project distinct from the GitHub ASA enclosure package. PETG 28-check/thermal evidence does not validate ASA. Rebase and recheck the case against the post-cleanup active PCB before printing.
- Procurement CSV pricing already matches current MPNs and price snapshots; no substitution or quantity change was justified. Purchasing workbook copies were not edited.
- PCBKit `DESIGN.md` records the exact cleanup and post-check result. GitHub source archive and SHA-256 register still need a binary-safe refresh from the changed PCB before manufacturing outputs are synchronized.

## Next gates
1. Establish SW21 physical terminal orientation and continuity; then correct symbol, net mapping, footprint pad numbering and copper together.
2. Decide/document H1–H4 as mechanical-only BOM exceptions or add them to the schematic/BOM policy.
3. Rebase ASA enclosure on the changed PCB and rerun mechanical checks; inspect factory placement/rotation preview.
4. Confirm KAM proof, MX cross stem, exact 20-key legend map and installed clearance.
5. Qualify an exact adapter or use the bench supply for bring-up.
6. Refresh GitHub KiCad binary source archive, checksum register and dependent manufacturing package; reconcile workbook separately.

**No BOM quantities, order quantities, inventory ownership, electrical schematic, or purchase authorization changed.**
