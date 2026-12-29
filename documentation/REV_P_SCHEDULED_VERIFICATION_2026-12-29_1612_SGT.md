# Rev P scheduled verification — 29 December 2026, 16:12 SGT

## Source and design state

Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and read its saved status. The active root source hashes remain:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

Fresh native PCBKit check remains at one hard PCB error: J1 PJ-202AH lead geometry versus undersized plated holes; zero PCB warnings. Schematic electrical findings remain zero. The check reports 68 component-card/coverage items unresolved. J1 is at (225.0, 175.0) mm, rotation 180 degrees; active pad nets are 1=VIN_RAW, 2=GND, 3=unconnected. Active source files were not changed.

The local active footprint's drills remain 1.60 × 1.00 mm on pads 1/2 and 1.00 × 1.60 mm on pad 3. The manufacturer and PCBKit part records describe the PJ-202AH as having wide kinked terminals. The parts-set suggested footprint is not a drop-in replacement; no active footprint or copper edit was made. A separate mapped trial still needs pad/pin confirmation, board-edge and enclosure clearance, copper/mask checks and full DRC.

## Current public sourcing check

- Same Sky PJ-202AH: DigiKey Singapore page lists S$1.18 ex-GST at quantity 1 and a 17-week manufacturer standard lead time; stock is a live page snapshot, not reserved. See https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450 and official datasheet https://www.sameskydevices.com/product/resource/pj-202ah.pdf.
- AMPUL AM4262: supplier page lists €5.86 ex-VAT and in-stock, nominal 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm plug, 100–240 V AC input, 1 m cable and IP22. Ripple/loaded regulation, safety evidence for intended Singapore use and Singapore landed cost remain unqualified. Keep as candidate only; initial bring-up should use a current-limited 8.0 V bench supply. See https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm.
- Yuzu custom keycaps: current homepage says no minimums, while its FAQ says custom sets are made from 10 keys; the required 20 keys qualify either statement. The current official FAQ confirms standard MX cross compatibility and KAM as an available uniform profile. The previously recorded US$22 arithmetic (20 × US$1.10) is not re-confirmed by the current retrieved pricing page; obtain the configured 20-key cart price before treating it as a current quote. Photo proof and physical keycap/case clearance remain required. See https://yuzukeycaps.com/ and https://yuzukeycaps.com/faq.

## Manufacturing and release

The enclosure project's saved state remains the dated PETG CAD set with 28/28 CAD checks; the U10 model hotspot remains 91.8 °C against the stated 70 °C PETG softening reference. Do not print until thermal and physical fit tests are completed. Factory placement review, H1–H4 treatment, Y2 physical identity/output verification, and KiCad custom-library warning resolution remain open. The previously synchronized seven-sheet purchasing workbook is unchanged; its GitHub blob SHA remains 5293ed3bfa8216a475e2bf203694a7f32ace15cb.

Disposition: **ENGINEERING CANDIDATE — FABRICATION HOLD**. No purchases, payments, supplier contact, factory upload, manufacturing submission or printing. No electrical source, BOM quantity or workbook cell was changed.
