# Rev P scheduled verification — 27 December 2026, 10:20 SGT

## Scope and starting point
Reviewed GitHub `main` at `e85c039c32fce6a650fb9fb38addea70217a4ab3`, active PCBKit electrical project `pvooy7m2oxmlqdp6v`, and enclosure project `pd3g6keqbojt7i36j`. No electrical design, BOM quantity, manufacturing file, workbook or order record was changed.

## Electrical source identity
The active PCBKit root sources remain:
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

PCBKit native check of board and schematic: 0 errors and 0 warnings. It still reports 68 parts-set coverage notices; Y2 has no exact MPN. This is a sourcing/parts-set coverage status, not 68 electrical errors.

Independent KiCad CLI 10.0.9 checks were rerun:
- DRC: 22 violations, all local custom-footprint library configuration warnings; 0 unconnected pads and 0 footprint errors.
- ERC: 23 warnings, all footprint-library configuration warnings; 0 errors.
An isolated temporary configuration using copies of the project library tables did not clear the ERC warnings or establish clean configured-library sign-off. No library or project settings were altered.

## J1 — Same Sky PJ-202AH
The active board uses `BarrelJack_Pin2mm_PJ-202AH`, at (225.0, 175.0) mm, rotation 180°. Pad centres: 1=(225.0,175.0), 2=(219.0,175.0), 3=(222.0,179.7) mm. Pad sizes/drills are 2.6×2.0 / 1.6×1.0 mm for pads 1 and 2, and 2.0×2.6 / 1.0×1.6 mm for pad 3.

Same Sky datasheet revision 1.05 dated 24 July 2025 confirms a Ø2.0 mm centre pin and recommended PCB layout with elongated lands/slots. The current oval drill and copper-pad dimensions do not match that recommended geometry. Retain the footprint unchanged pending official CAD/footprint overlay or physical sample measurement. Do not release the current J1 land pattern for fabrication.

## Current public sourcing observations
- AMPUL AM4262 listing currently shows €5.86 excl. VAT, 8 V DC / 1 A / 8 W, centre-positive, 5.5×2.1 mm plug, 1 m cable and IP22. The product page also shows destination-dependent shipping and a 24-month warranty. The surfaced page does not establish output tolerance/ripple/noise under load or Singapore landed cost; do not approve it as the final adapter yet. Use current-limited 8.0 V bench supply for first power-up.
- Yuzu custom keycaps page currently lists US$1.10 per 1U below 45u; 20 keys = US$22 before shipping. KAM profile is listed as available; custom design supports individual legends and photo approval before dispatch. Yuzu shipping page says US$15 to most destinations, Singapore is usually under a week after dispatch, and exact shipping is calculated by country/checkout. Custom production may take up to 9 working days. Preferred option remains Yuzu custom KAM with 20 exact legends `0–9, A–F, R, G, S, X`; proof, final profile and installed enclosure clearance remain unapproved.
- Same Sky PJ-202AH datasheet and JLCPCB listing were checked again. JLCPCB identifies part C7435395 but notes assembly-library parts cannot be shipped separately. Its displayed stock and price are volatile snapshots, not reserved stock.

## Enclosure
Enclosure project `pd3g6keqbojt7i36j` has a PETG active-board-derived manifest. Manifest source board hash matches the PCB SHA-256 above. Report records 28 passed and 0 failed checks; base/top STEP and GLB files and the print assets are present. This is CAD verification only. Physical print/fit, insert/heatsink fit and thermal testing remain open. The PETG versus older ASA archive decision remains open. Prior U10 model hotspot concern remains a physical-test item.

## Source archive and purchasing package
GitHub `hardware/kicad/source/` still contains multipart XZ chunks dated from the 8 December archive and its SHA256SUMS records compressed archive hashes. The source README explicitly labels the archive stale. It was not regenerated or replaced because a complete, verified new multipart set was not produced in this run.

The existing purchasing workbook and multiple release copies remain present; their differing blob identity noted in the 09:17 audit is unresolved. No workbook, BOM, inventory checklist or supplier order list was overwritten. Reconciliation must preserve the known U5 discrepancy and current J1 sourcing.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory submission, paid printing or electrical source changes. Remaining gates: J1 land-pattern qualification; configured KiCad DRC/ERC; Y2 MPN and component coverage; current source archive; workbook/BOM/order/inventory reconciliation; adapter electrical/safety qualification; custom keycap proof and clearance; PETG/ASA decision and physical fit/thermal/first-article testing.

## Public references checked 27 December 2026
- Same Sky PJ-202AH datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- JLCPCB PJ-202AH / C7435395: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- AMPUL AM4262: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: https://yuzukeycaps.com/custom-keycaps
- Yuzu KAM sets: https://yuzukeycaps.com/keycap-sets/kam
- Yuzu shipping: https://yuzukeycaps.com/guides/orders/shipping
