# Rev P scheduled verification — 29 December 2026, 12:18 SGT

## Baseline and current source checks

Reopened the PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, read its saved status, inspected the active root files and checked the current GitHub `main` history. The repository head at the start of this run was `1dba97e33c2287e8b272a83cafd6015911e48a48`.

Active PCBKit root SHA-256:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

Fresh targeted `pcbkit check board.kicad_pcb board.kicad_sch --json`:
- PCB: **1 error, 0 warnings**. Sole error is `footprint_holes` at J1.
- Schematic: **0 electrical errors, 0 warnings**.
- Coverage is partial: 68 board-part/card checks are unresolved because parts cards are missing; this is not proof of full component-rating/placement coverage.

## J1: newly verified footprint comparison

The PCBKit parts set does contain its suggested footprint `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. This corrects the earlier statement that the suggested footprint was absent.

However, `pcbkit parts measure` compared that footprint against the active local `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod` and found **0 of 3 lands/holes matching within 0.03 mm**.

Parts-set suggested geometry:
- Pad 1: centre (0.00, 13.70), land 4.50 × 2.00 mm, plated slot 3.50 × 1.00 mm.
- Pad 2: centre (0.00, 7.70), land 4.00 × 2.00 mm, plated slot 3.00 × 1.00 mm.
- Pad 3: centre (-4.70, 10.70), land 2.00 × 4.00 mm, plated slot 1.00 × 3.00 mm.

Current local footprint:
- Pad 1: centre (0,0), land 2.60 × 2.00 mm, slot 1.60 × 1.00 mm.
- Pad 2: centre (6,0), land 2.60 × 2.00 mm, slot 1.60 × 1.00 mm.
- Pad 3: centre (3,-4.70), land 2.00 × 2.60 mm, slot 1.00 × 1.60 mm.

The recommended footprint is therefore not a drop-in pad replacement. Its pin positions and orientation differ materially. Do **not** substitute it directly. A proper J1 redesign must map electrical pad numbers to the manufacturer drawing, relocate/reorient the three lands, check board-edge and enclosure clearance, reroute the affected VIN_RAW/GND copper, inspect solder-mask and annular-ring clearances, and pass the complete PCBKit and KiCad DRC before release. No footprint, copper, schematic or BOM quantity was changed in this run.

Manufacturer source: [Same Sky PJ-202AH datasheet](https://jp.sameskydevices.com/product/resource/pj-202ah.pdf). The manufacturer describes a 2.0 mm centre pin, right-angle, through-hole connector with kinked pins.

## BOM, workbook and mounting holes

The GitHub `manufacturing/BOM.csv` has 112 component rows and its J1 line now identifies PJ-202AH, DigiKey CP-202AH-ND and JLCPCB C7435395 as an alternate. H1–H4 are PCB-only M3 mounting holes and are not component BOM rows; the enclosure manifest separately specifies four M3 heat-set inserts and four M3 × 8 screws. Keep these as mechanical hardware, not electronic assembly parts, and ensure the order checklist has a distinct mechanical-hardware section.

The canonical PCBKit workbook exists at `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx`; the prior 11:20 audit recorded seven sheets and consistent J1 identity across its BOM/search/inventory sheets, SHA-256 `a6cf2407…`. Its binary copy in GitHub was not synchronized or verified in this run. Do not claim repository workbook synchronization.

## Current sourcing evidence (29 December 2026)

- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps): current price tier is US$1.10 per 1u below 45u; 20 × 1u = **US$22 base arithmetic**. Yuzu's homepage says no minimums, supports custom legends/profiles, dye-sublimated PBT and photo approval before dispatch. [Shipping guide](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations and Singapore delivery usually under a week after dispatch; exact Singapore checkout total and import charges remain to be checked. KAM remains the preferred profile candidate, but exact 20-key artwork, MX stem fit and installed physical clearance are not approved.
- [AMPUL AM4262 adapter](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm): public page confirms nominal 8 V DC, 1 A, 5.5 × 2.1 mm, centre-positive, 100–240 V AC input and 1 m cable. A current Singapore landed price was not established in this search. The previously recorded €5.86 ex-VAT is a prior listing snapshot, not a newly verified Singapore quote. Regulation tolerance, ripple/noise and safety evidence adequate for this design remain unverified. Use a current-limited bench supply for first bring-up.
- [JLCPCB PJ-202AH C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395): page identifies the exact manufacturer part and plugin/wave-solder process, with a displayed stock/price snapshot; JLCPCB notes parts are held for PCBA orders and cannot be shipped separately. This sourcing listing does not resolve the PCB land-pattern mismatch.

## Enclosure and manufacturing

The separate enclosure project still has dated `enclosure/out_active_20261227` STEP/GLB/STL/3MF outputs. Its manifest matches active PCB hash `b3192b4f…` and records 28 passed / 0 failed CAD checks. It includes four board inserts and a 20-key 1U envelope. The thermal analysis remains a warning, not a pass: at 50 °C still-air ambient, U10 board hotspot is modelled at 91.8 °C, heatsink envelope 90 °C and PETG base 63 °C. These are modelled, not measured. Do not print until regulator/heatsink/case temperatures are physically measured under load and the enclosure/material decision is resolved.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity, workbook cell, Gerber, placement file or enclosure geometry was changed. No order, payment, supplier contact, factory upload, manufacturing submission or printing was made.

Next useful engineering action: use the verified manufacturer drawing and PCBKit reference footprint to create a separate J1 layout trial, map pins and copper, and compare all clearances before considering it for the active board.
