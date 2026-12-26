# Rev P sourcing and mechanical evidence update — 26 December 2026, 16:12 SGT

## Scope
Read-only review of the active PCBKit Single Board Rev P project, its enclosure project, GitHub main and current public supplier listings. No PCB, schematic, footprint, BOM quantity, workbook, Gerber, enclosure geometry or order data was changed.

## Active hardware baseline
Authoritative PCBKit project: `pvooy7m2oxmlqdp6v`.
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`
- Native PCBKit check: 0 semantic errors; 4 warnings (H1–H4 board-only mounting holes).
- KiCad CLI 10.0.9 DRC: 0 unconnected pads, 0 footprint errors; 22 footprint-library configuration warnings because local `parts` library is not configured.
- KiCad CLI ERC: 0 errors, 23 footprint-library configuration warnings for the same local library configuration issue.

The source hashes did not change during this review.

## J1 evidence — Same Sky PJ-202AH
The actual active footprint was inspected with pcbnew:
- Reference J1, footprint `BarrelJack_Pin2mm_PJ-202AH`, board position (225.0, 175.0) mm, rotation 180°.
- Pad 1 drill 1.6 × 1.0 mm; pad 2 drill 1.6 × 1.0 mm; pad 3 drill 1.0 × 1.6 mm.
- Pad centres in board coordinates: pad 1 (225,175), pad 2 (219,175), pad 3 (222,179.7) mm.

The manufacturer's 24 July 2025 datasheet includes a “Recommended PCB Layout — Top View” and terminal numbering. Its searchable text does not state the detailed slot drill dimensions, so previous reports' asserted recommended slot sizes should be treated as unverified until the native CAD/land-pattern geometry is actually retrieved and measured. The official PDF was downloaded successfully for this review; the official CAD resource itself has not yet been obtained/overlaid. Do not change the footprint or fabricate J1 on this evidence alone.

Sources:
- https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450

DigiKey Singapore's listing currently shows the exact PJ-202AH at S$1.18 ex-GST (S$1.2862 including displayed GST) at quantity 1 and 33,040 listed stock; manufacturer standard lead time is 17 weeks. This is a supplier listing, not a delivery commitment.

## Newly refreshed switch sourcing — SW1–SW20
The current project parts-set diagnostics identify the 20 keyboard references SW1–SW20 as Cherry `MX2A-11NW` and report the MPN missing from the local parts set. This is not evidence that the switch is globally unavailable.

Current public Singapore listings:
- DigiKey Singapore: exact Cherry MX2A-11NW, S$2.40 each before GST at quantity 1, 1,213 listed in stock; 13-week manufacturer standard lead time. Indicative 20-piece line at the displayed single-unit tier: S$48.00 ex-GST (not a quantity quote).
- Mouser Singapore: exact MPN, 2,295 listed in stock; displayed tier S$2.30 each at quantity 1 and S$1.94 each at quantity 50. Do not apply the 50-piece price to a 20-piece requirement.
- Singapore retailer ktechs lists a lubricated version at S$5.50 each; this is a modified retail option and not the baseline procurement choice.

Sources:
- https://www.digikey.sg/en/products/detail/cherry-americas-llc/MX2A-11NW/21738444
- https://www.mouser.sg/en/ProductDetail/CHERRY/MX2A-11NW
- https://ktechs.store/products/cherry-mx2a-11nw-lubed-blacks

Keep the exact existing MPN. Do not substitute a switch or change PCB footprints. Before ordering, confirm the actual physical switch pin/retention arrangement against the active footprint and confirm the keycap profile/row compatibility for the 4×5 keypad.

## Adapter and keycaps
- AMPUL AM4262 is listed as 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug. This is dimensionally compatible with the PJ-202AH mating plug specification (Ø2.0 mm centre contact in the jack; 5.5 mm barrel family). The adapter page supplies no sufficient ripple/regulation evidence for electrical qualification. Keep initial bring-up on a current-limited 8.0 V bench supply. https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps currently list US$1.10 per 1u below 45u; a 20-key custom set indicates US$22. PBS adds US$0.10/u. Their current shipping page says US$15 to most destinations, typical delivery 4–18 days after dispatch, and production up to 9 working days; Singapore is usually under a week in transit. Indicative total for 20 standard-profile units is US$37 before any applicable Singapore import charges and final checkout confirmation. KAM is not assumed approved: confirm the exact legends, profile, stem and installed clearance before purchase.
  - https://yuzukeycaps.com/custom-keycaps
  - https://yuzukeycaps.com/guides/orders/shipping

## Enclosure
The separate PCBKit enclosure project `pd3g6keqbojt7i36j` still records source hashes `dff3cb57...` and `4eaaace2...`, both different from active PCB `b3192b4f...`. Its existing STEP/STL/3MF outputs are not approved for printing against the current PCB. Rebase the enclosure on the exact active PCB before regeneration. Its thermal result is a simulation finding, not a physical measurement.

## Release disposition
**FABRICATION HOLD — first-prototype engineering candidate only.**
Outstanding:
1. Retrieve official J1 CAD or measure a physical sample; dimensionally overlay terminal locations, drill/slot geometry, pad numbering and copper clearances.
2. Resolve the 68 missing parts-set MPN/library entries and distinguish hand-sourced THT parts from factory-assembled parts.
3. Rebase enclosure and regenerate/verify STEP/STL/3MF against the exact active PCB; repeat thermal assessment.
4. Reconcile BOM, supplier order lists, inventory checklist and workbook copies before issuing a purchasing pack.
5. Qualify adapter regulation/ripple and keycap artwork/fit.
6. Review factory placement/rotation and complete first-article power, thermal, clock, UART, display, keypad and EEPROM tests.

No order, payment, factory upload or paid print was made.
