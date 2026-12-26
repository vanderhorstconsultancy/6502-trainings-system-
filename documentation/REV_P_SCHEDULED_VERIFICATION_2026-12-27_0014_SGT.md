# Rev P scheduled verification — 27 December 2026, 00:14 SGT

## Baseline and live state
- Confirmed GitHub main head by git ls-remote: 80426442a0141861f1086cd9c68ab717deedc7d5.
- Active PCBKit project: pvooy7m2oxmlqdp6v — Single Board Rev P. Project status was read before checks; disposition was FABRICATION HOLD.
- Authoritative root source hashes unchanged: PCB b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1; schematic bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8.

## Fresh checks
- KiCad CLI 10.0.9 DRC: 22 warnings, 0 unconnected pads, 0 footprint errors. Warnings are local parts footprint-library configuration warnings in this sandbox.
- KiCad CLI ERC: 23 warnings, 0 errors. Warnings are local parts footprint-library links.
- PCBKit native check: 4 warnings, all intentional PCB-only mounting holes H1–H4.
- PCBKit electrical parts-set output contains 68 coverage notices. These are not 68 blank MPNs: most entries show existing MPN/LCSC identifiers. Y2 is the clear exception with no MPN or LCSC field.

## J1 manufacturer CAD route
- Official Same Sky [PJ-202AH PCB footprint page](https://www.sameskydevices.com/product/resource/pcbfootprint/pj-202ah) is live and advertises KiCad V4 and V6+ CAD formats. The page uses a dynamic download modal; this run confirmed the official page and available format options but did not obtain the CAD archive.
- Official [PJ-202AH datasheet revision 1.05, page 2](https://www.sameskydevices.com/product/resource/pj-202ah.pdf#page=2) confirms terminal centre relationships and numbering. Active J1 remains BarrelJack_Pin2mm_PJ-202AH at (225.0,175.0) mm, rotation 180°: pads 1 and 2 have 1.6 × 1.0 mm oval drills; pad 3 has 1.0 × 1.6 mm.
- Datasheet layout validates terminal centres but does not provide a machine-readable drill/slot size in the text extract. No footprint edit was made.
- [JLCPCB C7435395 listing](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395) identifies exact MPN PJ-202AH as a plugin part and specifies wave soldering; page snapshot: 136 stock, 107 available order quantity, US$1.306 at qty 1. This supports sourcing but does not prove the project's factory preview/assembly accepts the footprint.
- [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) lists the exact MPN at S$1.18 before GST, with 17-week standard lead time. Listings are snapshots, not reserved stock.

## Purchasing and enclosure
- Active BOM remains 112 rows; J1 already carries PJ-202AH and C7435395. No BOM quantity or order-list changes were justified.
- Ten workbook copies remain under old-disk and old-disk-2026-12-19 archive trees; no current workbook is in the active project root. Their binary contents/version relationships were not reconciled, so none was selected or edited.
- Separate enclosure project remains unsynchronized to the active PCB. Existing STEP/GLB/3MF outputs remain unqualified; do not print.
- AMPUL AM4262 remains provisional: listed as 8 V, 1 A, centre-positive, 5.5 × 2.1 mm and €5.86 ex-VAT, but regulation/ripple, safety documentation and Singapore landed price are not qualified.
- Yuzu custom 20 × 1U set remains provisional at US$22 base plus typical US$15 shipping; legend proof, MX stem, key profile and installed clearance are not approved.

## Disposition
**FABRICATION HOLD — first-prototype candidate only.**

No PCB, schematic, footprint, BOM quantity, pick-and-place, enclosure, inventory or workbook content was changed. No order, payment, factory quote submission, manufacturing upload or print job was made.

Next safe work: obtain the official Same Sky CAD ZIP through its interactive download flow; reconcile one canonical workbook; rebuild the enclosure from the exact active PCB; qualify adapter and keycaps; review a fresh factory preview and complete first-article electrical/thermal tests.
