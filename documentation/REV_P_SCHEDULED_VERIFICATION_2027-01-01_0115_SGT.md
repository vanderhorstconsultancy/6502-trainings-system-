# Rev P scheduled verification — 1 January 2027, 01:15 SGT

## Scope and source review

Reopened the PCBKit Single Board Rev P project and separate enclosure project, read saved project status, inspected active source files, and reviewed GitHub `main` history. Latest pre-run GitHub commit was `dcf3de238452cd272c310bd85cee9a9fd6c91506`.

Active PCB and schematic SHA-256 remain:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

Neither electrical source was changed.

## Native PCBKit validation

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:
- Exit status 1; one hard PCB error, classified as `footprint_holes` at J1.
- Zero PCB warnings.
- All 41 enabled DRC rules evaluated.
- VIN_PROTECTED track-width evaluation remains partial because its design current is unspecified.
- 68 component-card/pinout proximity checks remain unresolved due to missing component cards.
- The active schematic has no reported electrical errors or warnings in the saved project status; this run did not claim a complete configured-library KiCad sign-off.

J1 remains Same Sky PJ-202AH. Its local drill geometry is not manufacturer-qualified. The canonical footprint trial previously produced 17 additional hard clearance/short/mask errors, so it is not a drop-in fix. Keep the active board unchanged pending verified land-pattern geometry and a successful isolated copper/zone/mask trial.

## Voltage-documentation correction

The active electrical DESIGN.md contained a stale 9 V barrel-input instruction in its thermal/power notes, despite the current Rev P first-bring-up specification being regulated 8.0 V DC. Corrected that stale sentence to state 8.0 V and explicitly reject 9 V. The electrical schematic and PCB were not changed.

The separate enclosure project's PRINT_NOTES.md and PROGRESS.md also contained stale 9 V bring-up instructions. Corrected both to 8.0 V, with 9 V not approved. The material discrepancy remains unresolved: electrical DESIGN.md describes an ASA case/heatsink opening, while the saved enclosure output and scripts are PETG. Do not silently choose one material or print until the intended enclosure material and thermal design are reconciled.

## Enclosure and manufacturing

The enclosure project's dated output manifest identifies PETG and remains associated with the active board and enclosure script. Saved geometry report records 28/28 checks passed, including closed shells, bed fit, clearances, access and keycap envelopes. This is CAD geometry validation only.

Thermal analysis remains a blocker: U10 board hotspot 91.8 °C at 50 °C ambient versus an 85 °C model limit; heatsink envelope 90 °C; PETG base 63 °C versus 70 °C material reference. These are model outputs, not physical measurements. Physical fit, thermal and printer-tolerance testing remain required.

## Current sourcing evidence checked 1 January 2027

- Same Sky PJ-202AH datasheet (dated 24 July 2025) describes the right-angle kinked-pin THT jack and links a recommended PCB footprint. The current active land pattern still needs to be independently reconciled to the manufacturer's recommended layout. [Datasheet](https://jp.sameskydevices.com/product/resource/pj-202ah.pdf)
- AMPUL AM4262 official page specifies 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, 1 m cable and IP22. This is nominal connector/voltage compatibility only; loaded regulation, ripple/noise, safety/compliance evidence and Singapore landed cost are not qualified. [Product page](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm) · [Product sheet](https://ampul.eu/en/module/producttopdf/view?id_product=3857)
- Yuzu's current custom pricing is US$1.10 per 1U below 45U, so 20 × 1U is US$22 before shipping/tax. Its shipping page says US$15 to most destinations and gives Singapore delivery averages, but exact Singapore checkout/import charges remain unverified. KAM is still a candidate; exact 20-legend artwork, MX stem fit and installed clearance need approval. [Pricing](https://yuzukeycaps.com/custom-keycaps) · [Shipping](https://yuzukeycaps.com/guides/orders/shipping) · [FAQ](https://yuzukeycaps.com/faq)

No component substitution or new distributor price was sufficiently verified to alter the BOM, purchasing lists, inventory checklist or workbook. Existing JLCPCB price snapshot has 29 catalogue lines with six zero-stock entries; Y1 and U3 are recorded as user-owned. C31 sourcing remains unresolved.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Outstanding blockers: J1 footprint/clearance qualification; VIN_PROTECTED design-current definition; 68 component-card evidence gaps; custom-library KiCad sign-off; enclosure ASA/PETG decision and thermal test; adapter qualification; keycap proof/fit; and complete purchasing workbook/manufacturing placement reconciliation.

No orders, payments, supplier communications, factory uploads, manufacturing submissions or print jobs.