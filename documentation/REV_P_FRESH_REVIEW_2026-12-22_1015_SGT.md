# Rev P fresh engineering and sourcing review — 22 December 2026, 10:15 SGT

## Scope and source identity

Reviewed GitHub `main` and the active PCBKit project `6502 Hexadecimal Microcomputer Trainer — Single Board Rev P` (project `pvooy7m2oxmlqdp6v`). GitHub `main` was at `3378cac2489d57189cfd85bf4b37330673c57a8b` before this documentation update.

Active PCBKit source SHA-256:
- `board.kicad_sch`: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`

The native check was rerun on `board.kicad_pcb` and `board.kicad_sch` on 22 Dec at 10:15 SGT. It still reports 3 errors and 15 warnings.

## SW21: confirmed pin and land mismatch

PCBKit's canonical B3F-1000 card says:
- Pin 1 is internally joined to pin 3.
- Pin 2 is internally joined to pin 4.
- Canonical footprint land positions are 1 at (-3.25, -2.25), 3 at (+3.25, -2.25), 2 at (-3.25, +2.25), and 4 at (+3.25, +2.25) mm.

The current custom PCB footprint places pads 1/2 on one row and 3/4 on the other; PCBKit explicitly reports lands 2 and 3 interchanged. The active board's current nets are pad 1 and 2 = RESET_N, pad 3 and 4 = GND. The active schematic symbol is `parts:PB SPST 12NO-34NO`, whose pin arrangement is inconsistent with the canonical 1+3 / 2+4 contact pairs. The checker reports:
1. SW21 pins 1 and 3 joined internally but assigned RESET_N and GND.
2. SW21 pins 2 and 4 joined internally but assigned RESET_N and GND.
3. SW21 footprint land mapping error: pad/land 2 and 3 interchanged.

Required correction is a coordinated change to the schematic symbol's pin numbering, schematic pin-to-net mapping, PCB footprint pad numbering and copper. Do not simply swap nets or pads in isolation. No electrical source files were changed in this review.

References:
- PCBKit canonical part card: `pcbkit parts find B3F-1000 --limit 3 --pins`
- PCBKit canonical footprint: `pcbkit parts show b3f_1000 --footprint`
- Manufacturer B3F datasheet: https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf

## Keycap sourcing update

Yuzu's current official custom-keycap page gives US$1.10 per 1u for sets below 45u. A 20-key set therefore indicates US$22 before shipping. Its FAQ confirms custom sets can contain 10 or more keys and that Yuzu caps use a standard MX cross-mount. This is a good compatibility match for the provisional CHERRY MX2A-11NW keypad switches in `DESIGN.md`, subject to confirming the exact profile and final artwork. Yuzu provides a pre-shipment photo approval and states production takes up to 9 working days.

Yuzu's shipping page lists US$15 shipping to most destinations and a 4–18 day transit range after dispatch; Singapore is usually under a week. The exact Singapore checkout amount, import GST/fees and final proof are not confirmed. Indicative total is US$37 before any destination-specific taxes/fees, not a purchase quote.

- Custom pricing and process: https://yuzukeycaps.com/custom-keycaps
- MX cross-mount and 10-key minimum: https://yuzukeycaps.com/faq
- Shipping: https://yuzukeycaps.com/guides/orders/shipping

The required legends remain 0–9, A–F, R, G, S, X. Yuzu is the preferred quote/proof candidate, not an approved purchase.

## SW21 cap caution

Yuzu MX-cross caps are for SW1–SW20, not the B3F reset switch. B32-1000 is listed by element14 as a B3F/B3W accessory, but the manufacturer's B3F catalogue distinguishes flat-plunger B3F-1000 from projected-plunger models and says B32 keytops mount to projected plungers. Therefore do not yet add a B32 cap to the SW21 purchase list without confirming the exact physical plunger style and fit. Manufacturer datasheet above; element14 listing: https://sg.element14.com/aratas/b32-1000/cap-light-grey/dp/176436

## Other sourcing

DigiKey Singapore currently lists B3F-1000 at S$0.48 before VAT (S$0.5232 with VAT at quantity one), with 23,859 in stock and 26-week manufacturer standard lead time. Check live stock and order quantity again before buying: https://www.digikey.sg/en/products/detail/aratas-america-llc/B3F-1000/33150

The exact external adapter remains unqualified. Requirement is regulated 8 V DC preferred (9 V fallback), at least 1 A, centre-positive, 5.5 mm OD / 2.0 mm ID plug for PJ-102A. Search results continue to return 2.1 mm plug alternatives, which are incompatible. Use current-limited bench supply for initial bring-up as already specified in `DESIGN.md`.

## Enclosure distinction

The separate PCBKit enclosure project `pd3g6keqbojt7i36j` was rechecked. Its `enclosure/out/manifest.json`, build record and print notes still specify PETG; its saved result is 28/28 geometry checks. Its thermal summary reports a modelled U10 board hotspot of 91.8 °C against an 85 °C reference, with the PETG base at 63 °C against a 70 °C reference. This is not a thermal pass.

GitHub `release/03_enclosure/README.md` separately describes an ASA release package and reports 36 checks passed on 11 Dec. These are different project artefacts and must not be conflated. The separate PCBKit PETG project still needs rebasing on the active schematic/PCB and ASA regeneration, followed by fresh mechanical and thermal checks. Neither geometry check nor thermal simulation replaces physical fit and full-load temperature testing.

## Release and purchasing status

No schematic, PCB, BOM, inventory checklist, supplier order CSV, workbook, Gerber, enclosure STL or STEP file was changed. No order, payment or fabrication submission was made. The PCBKit native check remains at 3 errors / 15 warnings; the factory candidate previously recorded 112 BOM parts / 81 grouped types / zero automated placement rows / 116 through-hole hand-solder parts. SW21 and mounting-hole BOM treatment remain blockers to a clean factory package. This remains a first-prototype candidate, not production-approved.

Next actions:
1. Correct SW21 symbol/pin mapping/footprint/copper as one coordinated change and rerun the native checker.
2. Resolve H1–H4 BOM treatment and inspect the factory placement preview.
3. Rebase the separate enclosure project to current active sources and regenerate ASA outputs.
4. Obtain Yuzu's final 20-legend proof and exact Singapore checkout total.
5. Qualify an exact 5.5 × 2.0 mm, centre-positive regulated adapter or retain bench supply for first bring-up.
