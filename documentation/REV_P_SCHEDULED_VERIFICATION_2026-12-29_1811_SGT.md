# Rev P scheduled verification — 29 December 2026, 18:11 SGT

## Source state and electrical checks

Reopened GitHub `main`, PCBKit electrical project `pvooy7m2oxmlqdp6v`, and enclosure project `pd3g6keqbojt7i36j` before work. GitHub's latest commit at the start of this run was `0952b8a9fe2f5e966f0da2552c32dc1716911446`.

Active PCBKit source hashes remain:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md in the live PCBKit project: `6b2d23a971f0bcb7906d5f40ceeafe971b25c19eebd9b4dc6bb7de556e664ba2`

Fresh native `pcbkit check board.kicad_sch board.kicad_pcb --json --all` returns exactly **1 hard PCB error / 0 PCB warnings**. The sole error is J1 PJ-202AH: active plated holes do not accept the lead envelopes (lead 1 3.01 mm diagonal in a 1.60 × 1.00 mm hole vs 3.50 × 1.00 mm required; leads 2/3 about 2.52 mm diagonal vs 3.00 × 1.00 mm required). The native check also reports **68 unresolved part-card/coverage items**, so component coverage is partial. Schematic electrical findings remain zero.

KiCad CLI 10.0.9 rerun: PCB DRC **22 violations**, **0 unconnected items**; schematic ERC **23 violations**. These are the known local custom `parts` library configuration/lookup warnings. CLI exit code 5 reflects the warnings; it is not a clean configured-library sign-off. Active PCB and schematic hashes did not change.

J1 net intent remains pad 1=VIN_RAW, pad 2=GND, pad 3=unconnected switched contact. The official Same Sky PJ-202AH datasheet was fetched again directly (rev 1.05, dated 24 July 2025). The parts-set suggested footprint has materially different pad positions/lands/slot orientation and is not a drop-in replacement. No active footprint, copper, schematic or BOM quantity was changed. A manufacturer CAD/physical sample and a separately isolated pin-mapped footprint trial are still required.

## Current supplier information

- AMPUL AM4262 product page currently lists **€5.86 excluding VAT**, in stock, 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm, 100–240 V AC input, 1 m cable, IP22. The plug dimensions and polarity are nominally compatible with PJ-202AH. No adequate ripple/noise or loaded regulation evidence and no Singapore landed quotation were found. It remains a candidate, not an approved adapter. Keep first power-up on a current-limited 8.0 V bench supply.
- Yuzu current homepage advertises custom keycaps with no minimum, while its current FAQ explicitly says custom sets start at 10 keys. The required 20 keys qualify. FAQ confirms MX cross-mount compatibility and KAM is an available uniform profile. The current homepage's published custom example is about **US$64 for a standard 65% keyboard**; this run did not verify a configured 20-key cart price. Therefore the older US$22 arithmetic must not be represented as a current supplier quote. Exact Singapore checkout/shipping/import cost, the 20 legends/photo proof and physical case/adjacent-key fit remain open. Production is stated as up to 9 working days, with photo approval before shipping.
- DigiKey Singapore PJ-202AH remains the latest recorded distributor candidate at S$1.18 ex-GST per unit, with a 17-week standard lead-time listing; stock/lead-time snapshots are not reservations. No price or sourcing substitution is approved.

## Enclosure and manufacturing

The separate enclosure project was reopened. The dated `enclosure/out_active_20261227` set contains STEP, GLB, STL and 3MF outputs. Its manifest is PETG, board outline 240 × 200 × 1.6 mm, base 245.8 × 205.8 × 14.1 mm and top 249.4 × 209.4 × 40.0 mm. Its report is marked `ok: true` and checks closed printable solids, printer-bed fit, board/case clearances, ZIF access, all eight display sight lines, the 20-key 18 mm envelope with 1 mm clearance, barrel-plug access, and four M3 heat-set inserts. This is CAD validation only, not physical fit/thermal qualification.

The older `enclosure/out` manifest is not a substitute for the dated active-board set. The prior U10 modelled hotspot remains 91.8 °C at 50 °C ambient versus the stated PETG 70 °C softening reference. Do not print until thermal risk and physical fit are resolved. The 69 factory placement previews, H1–H4 assembly/BOM treatment, Y2 physical identity and 1 MHz TTL measurement, and custom KiCad library configuration remain open.

## Purchasing records and disposition

The seven-sheet canonical purchasing workbook remains byte-synchronized to GitHub from the earlier verified sync; Git blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb`. No workbook cells or BOM quantities were changed in this run. Do not replace the existing owner-supplied inventory details or the canonical workbook with an older backup.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory quote/upload, manufacturing submission or printing. No active electrical source, BOM quantity, workbook or enclosure geometry changed.
