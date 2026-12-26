# Rev P J1 manufacturer-layout comparison — 26 December 2026, 23:14 SGT

## Baseline reviewed
- GitHub branch: `main`
- Latest repository commit at start of run: `5d699bd79481b49cbfdcfdb5cd622bd3c2768aeb`
- Active PCBKit project: `pvooy7m2oxmlqdp6v` — Single Board Rev P
- PCBKit status was read before work. Fabrication was already on hold.
- Active board and schematic remain unchanged.

## New J1 geometry comparison
Read the live KiCad PCB with KiCad's `pcbnew` API and extracted the actual J1 footprint:
- Footprint: `BarrelJack_Pin2mm_PJ-202AH`
- Placement: (225.0, 175.0) mm; rotation 180°
- Pad 1 centre: (225.0, 175.0) mm; oval drill 1.6 × 1.0 mm
- Pad 2 centre: (219.0, 175.0) mm; oval drill 1.6 × 1.0 mm
- Pad 3 centre: (222.0, 179.7) mm; oval drill 1.0 × 1.6 mm

Same Sky datasheet revision 1.05, dated 24 July 2025, page 2, includes the manufacturer's recommended PCB layout and terminal numbering. Its drawing gives the same terminal centre relationships: 6.0 mm between terminals 1 and 2, and terminal 3 offset by 3.0 mm horizontally and 4.7 mm vertically. The active board's measured pad centres therefore match the manufacturer's recommended terminal-centre geometry after rotation.

Sources:
- Manufacturer datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf (page 2)
- JLCPCB exact part listing: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- DigiKey Singapore listing: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450

## What this does and does not qualify
**Resolved:** the active footprint's three pad centre locations and terminal numbering/rotation are consistent with the manufacturer's recommended PCB layout. The exact PJ-202AH MPN is listed by JLCPCB as C7435395 and by DigiKey Singapore.

**Still open:** the datasheet drawing's drill/slot tolerances are not sufficiently machine-readable in the text extract to certify the existing oval drill dimensions and annular rings. The connector's actual terminal thickness/width and solder process also need to be checked against the footprint. Do not change the footprint based solely on centre-coordinate agreement. Obtain manufacturer CAD or inspect a physical sample before final mechanical sign-off.

The JLCPCB listing describes the part as a plugin component and assembly by wave soldering. A catalogue listing does not establish that this project's selected assembly process will accept the part or that the factory placement preview is correct.

## Adapter cross-check
AMPUL AM4262 public listing checked 26 Dec 2026:
- 8 V DC, 1 A, 8 W
- 5.5 × 2.1 mm plug
- centre positive
- 100–240 V AC input, 47–63 Hz
- €5.86 excluding VAT; displayed stock available
- delivery cost depends on selected country; no verified Singapore landed price

Product: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

The adapter is connector-compatible with the PJ-202AH plug class, but output regulation, ripple, isolation/safety certifications for the specific SKU, loaded voltage and thermal behaviour remain to be qualified. Continue using a current-limited bench supply for initial board tests; do not treat the adapter as approved.

## Live project inventory observations
- Manufacturing source files present: BOM.csv, BOM_NOTES.md, BOM_missing_MPN.csv, PICKPLACE_ALL_FRONT.csv, PICKPLACE_SMD_FRONT.csv, PROCUREMENT_ADDENDUM.csv, RELEASE_STATUS.md.
- Workbook copies found only under archived `old-disk` folders; no canonical workbook is present at the active project root. Do not select an archived workbook as canonical without reconciliation.
- Multiple enclosure STEP/GLB/3MF files exist in old-disk and candidate directories. These are not evidence of an enclosure matching the active board; no print release.
- Native PCBKit check remains 0 errors with 4 intentional H1–H4 mounting-hole warnings. The electrical check reports 68 existing MPN/library-coverage notices; these are not 68 blank MPN fields. Y2 remains the user-owned oscillator with no recorded MPN.
- Prior factory dry run reported zero recognised placements, 116 through-hole hand-solder items, H1–H4 absent from BOM, and R3 plus DS1–DS8 unavailable in that snapshot. This run did not regenerate or submit a factory package.

## Disposition
**FABRICATION HOLD — first-prototype candidate only.**

No PCB, schematic, footprint, BOM quantities, pick-and-place data, enclosure or purchasing workbook was changed. No orders, payments, factory quote submissions, manufacturing uploads or printing were made.

Next safe work:
1. obtain/inspect manufacturer-native CAD or a physical PJ-202AH sample to certify pad/drill dimensions;
2. reconcile one canonical purchasing workbook with BOM, addendum, supplier order lists and inventory;
3. rebuild enclosure from the exact active PCB and re-run clearance, fit and thermal tests;
4. qualify adapter output under load and final keycap artwork/clearance;
5. rerun complete manufacturing preview and first-article electrical/thermal checks.
