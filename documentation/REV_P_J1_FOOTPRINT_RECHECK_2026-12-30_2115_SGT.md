# Rev P J1 footprint and procurement recheck — 30 December 2026, 21:15 SGT

## Scope and source identity

Reopened PCBKit project “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P” (pvooy7m2oxmlqdp6v) and reviewed its stored project status, active schematic, PCB, generator source, manufacturing BOM and procurement addendum.

Active source SHA-256:
- board.kicad_sch: bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8
- board.kicad_pcb: b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1
- DESIGN.md: b67bc7040a719e60c51a8fe53435389ee65537c4bb91e264de3afdbfe216c259
- manufacturing/BOM.csv: f8d0e66d0cb0756e3576bbd53c694a72112c502dce67d70d746728b08e410874
- manufacturing/PROCUREMENT_ADDENDUM.csv: 222b6cf8240b19aab8d43806e0d5c0e0bbde653f87c8124b284fb4855abbb258
- Canonical workbook: release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx SHA-256 a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d.

No active source, purchasing file, workbook, Gerber or enclosure geometry was changed.

## Fresh native PCBKit check

Ran pcbkit check board.kicad_sch board.kicad_pcb --json --all.

- Schematic: 0 errors, 0 warnings.
- PCB: 1 hard error, 0 warnings; error type footprint_holes on J1.
- DRC coverage: 41/41 enabled checks evaluated.
- VIN_PROTECTED track-width check remains partial because its design current is unspecified.
- The checker lists 68 component MPN/library-card records as not in the active PCBKit parts set. These are library/part-card coverage gaps, not 68 additional PCB DRC violations.

Exact J1 diagnostic: the installed parts:BarrelJack_Pin2mm_PJ-202AH footprint has current drill slots 1.60 × 1.00 mm on pads 1 and 2 and 1.00 × 1.60 mm on pad 3. PCBKit's part model says the leads require 3.50 × 1.00 mm, 3.00 × 1.00 mm and 3.00 × 1.00 mm respectively. The checker explicitly recommends pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal.

The three pad centres are currently 6.00 mm apart between pads 1/2, with pad 3 3.00 mm horizontally centred and 4.70 mm below the upper row. This arrangement matches the numbered top-view relationship shown in the Same Sky recommended PCB layout. The local PCBKit device library folder did not contain the recommended footprint file when searched. Therefore no replacement footprint or drill/pad geometry was guessed or applied.

## BOM generator source remains stale

The live PCBKit scripts/design.py is not aligned with the active source:
- J1 is still defined as PJ-102A, not PJ-202AH.
- SW21 generator pin map is still 1/2=RESET_N and 3/4=GND; the generator has not been reconciled against the current schematic.
- Power-input note still says PJ-102A and describes 9–12 V / 12 V assumptions, while current bring-up baseline is a current-limited 8.0 V source.
- Reset note repeats the obsolete switch pin grouping.
- Generator's J1 BOM mapping remains PJ-102A / C20518877, while the active board carries PJ-202AH / C7435395.
- scripts/export_bom.py must not be run against the canonical BOM until its output schema preserves the existing supplier, owner/purchase status, notes and decision fields.

The generator is in the PCBKit project, not present as a source file at the corresponding path on GitHub main. No generator execution or live BOM overwrite was attempted.

## Fresh public sourcing check

### J1 — Same Sky PJ-202AH

The manufacturer datasheet revision 1.05, dated 24 July 2025, specifies 5 A / 24 V, a 2.0 mm actual centre pin, and includes a recommended PCB layout and separate 3D/PCB-footprint resources. DigiKey Singapore currently displays S$1.18 ex-GST / S$1.2862 including displayed GST at quantity 1, with 33,040 listed in stock and 17-week standard manufacturer lead time. This is a public listing, not reserved stock or a delivery quote.

### Adapter — AMPUL AM4262

The live AMPUL page currently lists €5.86 excluding VAT, in stock, 8 V DC / 1 A, 5.5 × 2.1 mm plug, centre-positive, 1 m cable and IP22. The page shows delivery estimates and shipping prices for its selected Czech/EU destination, not a confirmed Singapore shipping/landed cost. It does not provide ripple/noise or loaded-regulation evidence sufficient to qualify the adapter. Continue current-limited 8.0 V bench-supply bring-up; keep the adapter as a candidate, not an approved supply.

### Keycaps — Yuzu custom 1U KAM

The current custom page lists US$1.10 per unit for sets below 45u. Twenty 1U keys therefore indicate US$22 base. The shipping page says US$15 to most countries and Singapore is usually under a week after dispatch, but the exact Singapore destination price is calculated at checkout and import charges may apply. Custom sets require at least 10 keys and include a photo-approval step. The 20 intended legends remain 0–9, A–F, R, G, S, X. Keep KAM as preferred profile candidate; exact artwork proof and physical MX stem/plate/case clearance remain unapproved.

## Enclosure

Rechecked the separate “Rev P with 3D-Printed Case” project status. Its current stored output is still the dated PETG package with 28/28 CAD checks, but the U10 model hotspot is 91.8 °C at 50 °C ambient against the stated PETG 70 °C softening reference. The case project remains on hold for physical fit/thermal tests and a PETG-vs-ASA decision. Do not print these outputs.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next safe step is to obtain the manufacturer CAD/footprint or a physical sample and qualify the J1 terminal-slot geometry on a separate PCB copy, including pad copper, mask, edge and nearby-track clearances. Reconcile scripts/design.py against the active schematic/netlist and preserve procurement metadata before any BOM regeneration.

No purchases, payments, manufacturing submissions or print jobs were made.

## Public sources checked 30 December 2026

- Same Sky PJ-202AH datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore PJ-202AH: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: https://yuzukeycaps.com/custom-keycaps
- Yuzu shipping: https://yuzukeycaps.com/guides/orders/shipping
- Yuzu FAQ: https://yuzukeycaps.com/faq
