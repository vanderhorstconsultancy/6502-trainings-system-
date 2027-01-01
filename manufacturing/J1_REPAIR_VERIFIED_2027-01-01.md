# Rev P J1 PJ-202AH repair — verified 1 January 2027

## Change

The active Single Board Rev P PCB now uses the Same Sky PJ-202AH manufacturer-recommended plated-slot geometry. The active footprint retains the local library identity parts:BarrelJack_Pin2mm_PJ-202AH so the schematic footprint reference remains consistent.

- Footprint origin: X=211.300 mm, Y=175.000 mm; rotation 90°.
- Terminal centres preserved: pin 1 (225.000, 175.000) mm; pin 2 (219.000, 175.000) mm; pin 3 (222.000, 179.700) mm.
- Manufacturer plated slots: pin 1 3.50 × 1.00 mm; pin 2 3.00 × 1.00 mm; pin 3 1.00 × 3.00 mm.
- Electrical mapping unchanged: pin 1 VIN_RAW (centre contact); pin 2 GND (sleeve); pin 3 unused switched contact / explicit schematic no-connect.
- The connector body location and mating position remain unchanged. Only the J1-side VIN_RAW B.Cu segment was rerouted with a 0.60 mm dogleg to clear pad 2. No schematic, component identity, board outline or unrelated net routing changed.
- H1–H4 are explicitly excluded from BOM and placement outputs while remaining as mechanical NPTH mounting holes.

## Verification

- PCBKit native full check: 0 errors, 0 warnings; 41/41 DRC checks evaluated.
- KiCad 10.0.9 error-level PCB DRC with schematic parity: 0 errors and 0 unconnected pads.
- KiCad 10.0.9 schematic ERC: 0 errors.
- Full unfiltered KiCad output retains local-library configuration warnings and warning-level parity findings for intentional no-connect pads and board-only mechanical holes; these are not J1 copper/clearance errors.
- Factory package and pcbkit check --made: 0 blocks, 0 errors, 0 warnings.
- Gerber ZIP integrity test passed. Excellon PTH output contains the three specified J1 plated slots.
- 112 fitted component references remain in 81 BOM lines. BOM MPN/quantity unchanged; preferred separate-purchase source is DigiKey Singapore CP-202AH-ND. The native front pick-and-place origin/rotation was regenerated; the physical J1 centre is unchanged.
- Gerber ZIP SHA-256: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a.

## Procurement snapshot

DigiKey Singapore page snapshot (crawled 3 months ago): S$1.18 ex-GST / S$1.2862 incl. GST, 33,259 shown in stock, 17-week manufacturer standard lead time. Not a live quote; recheck checkout price/stock, shipping and Singapore landed cost. The USD 0.86 listing is a separate USD-region page, not Singapore pricing. No order placed. JLCPCB C7435395 is a PCBA-only alternate, not a separately shipped part.

## Remaining limits

This is a bare-board prototype candidate, not a production or PCBA release. 45 references still lack factory numbers and 9 catalogue stock entries are zero; factory PCBA preview/quote was not run. VIN_PROTECTED continuous-current bound remains unspecified. Adapter loaded regulation/ripple and Singapore landed cost remain unqualified. The separate enclosure still needs physical fit and thermal sign-off (U10 model hotspot 91.8°C at 50°C ambient; PETG/ASA assumptions remain inconsistent). The total landed project cost below S$250 is not yet demonstrated.

No order, payment, factory upload or manufacturing submission was made.


### Exact verified artifact hashes — 1 January 2027

- Active PCB: 2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92
- Active schematic: bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8
- DESIGN.md: 1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce
- Bare-board Gerber ZIP: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a
- Complete order package ZIP: fdb724ecfba78255be551a944c348327b7485aba2d7041030327eed2b13d5af0
- Seven-sheet order/inventory workbook: 55fa33f2306b5ffb03187292f964fddb8f29add382612e058bf5fb271ecd8af8
