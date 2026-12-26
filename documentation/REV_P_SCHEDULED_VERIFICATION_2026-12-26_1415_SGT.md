# Rev P scheduled verification — 26 December 2026, 14:15 SGT

## Disposition

**FABRICATION HOLD.** No PCB, schematic, footprint, BOM quantity, enclosure geometry, Gerber, order list or workbook was changed in this run. No order, payment, factory upload or paid print was made.

## Active Single Board Rev P source

Reopened PCBKit project `pvooy7m2oxmlqdp6v` and reran the native checker against the root source files.

- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`
- Native PCBKit semantic errors: 0.
- Native warnings: 4, all intentional board-only H1–H4 mounting-hole footprints.
- Schematic parts-set coverage: 68 MPN entries remain absent from the local parts set (the check output is a coverage gap, not evidence of market unavailability).

## J1 official CAD resource investigation

The current active footprint is `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`. Its pad definitions remain:
- Pad 1: oval drill 1.6 × 1.0 mm.
- Pad 2: oval drill 1.6 × 1.0 mm.
- Pad 3: oval drill 1.0 × 1.6 mm.

The [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) (revision 1.05, 24 July 2025) identifies the recommended PCB layout and provides resource links for a PCB footprint and 3D model. The official [PCB footprint resource page](https://www.sameskydevices.com/product/resource/pcbfootprint/pj-202ah) was reached successfully. Its page exposes a SnapMagic embedded CAD option and a SamacSys ZIP request, but the download flow is protected by reCAPTCHA and requires an interactive user verification. No manufacturer-hosted CAD file was obtained or overlaid in this non-interactive run. The [3D model resource page](https://www.sameskydevices.com/product/resource/3dmodel/pj-202ah) was also identified, but no downloaded model was qualified.

Therefore the known slot/land mismatch remains unresolved. Do not guess replacement drill dimensions or fabricate J1 from the current footprint. Obtain the CAD through the interactive official resource flow or compare a physical PJ-202AH sample with a controlled footprint revision.

## Current J1 sourcing observation

[DigiKey Singapore's PJ-202AH listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) currently shows the exact MPN, 33,040 listed stock, S$1.18 at quantity one before GST (displayed GST-inclusive S$1.2862), and 17-week manufacturer standard lead time. This is a distributor listing, not a delivery guarantee or confirmation of factory assembly stock.

## Keycap pricing refresh

[Yuzu's current custom-keycap page](https://yuzukeycaps.com/custom-keycaps) (checked 26 Dec 2026) lists US$1.10 per 1u below 45u. Twenty 1u caps therefore indicate US$22 base. PBS adds US$0.10/u, or US$2 for 20; the page does not establish a final Singapore shipping/tax total. Artwork proof, MX stem fit, installed clearance and exact profile remain unapproved. Do not treat the earlier US$15 shipping estimate as a verified current quote.

## Enclosure and manufacturing package

Reopened the separate enclosure PCBKit project `pd3g6keqbojt7i36j`. Its output manifest still identifies PETG and its board hash as `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, which differs from the authoritative active PCB hash above. Its saved build report says 28 geometry checks pass, but the thermal model reports a 91.8 °C U10 board hotspot against an 85 °C model reference. These results apply to that stale PETG enclosure build only. Do not print its existing outputs as a current Rev P enclosure. Rebase and regenerate from the exact active PCB before fit/thermal checks.

The existing BOM/order/inventory/workbook copies have not been reconciled in this run. No arbitrary historical copy was selected or overwritten.

## Next gates

1. Obtain the official J1 CAD through the interactive resource flow or inspect a physical sample; verify pad numbering, plated-slot geometry, copper clearance and enclosure access.
2. Resolve the 68 missing parts-set MPN entries and decide factory versus manual assembly for each.
3. Rebase the enclosure to the exact active PCB; rerun geometry and thermal analysis, then validate with a physical fit coupon and first print.
4. Reconcile BOM, supplier order lists, inventory checklist and workbook from one controlled source.
5. Qualify the 8 V adapter by measured regulation/ripple and load behaviour; confirm Singapore landed cost.
6. Approve the exact 20-key artwork/profile and verify MX stem fit and installed clearance.
7. Complete first-article power, 5 V ripple, thermal, CPU/ACIA clock, UART, keypad, display and EEPROM timing/readback tests.

**Status: first-prototype engineering candidate only; not production-approved.**
