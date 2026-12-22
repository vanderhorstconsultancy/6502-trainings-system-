# Rev P scheduled verification — 22 December 2026, 18:20 SGT

## Baseline and source identity

- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Main HEAD before this audit: `3a44491df9bb0f8de20d722fc7845e9f569d4a92`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Active root source files: `board.kicad_sch` SHA-256 `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- No source hash changed during this run.

## Fresh independent checks

KiCad CLI 10.0.9:
- Schematic ERC: 0 errors, 23 warnings.
- PCB DRC: 0 errors, 0 unconnected pads, 0 footprint errors, 22 warnings.
- Every KiCad warning is a footprint-library lookup/configuration warning for the project-local `parts` library in this sandbox. The local table and library directory exist, but the CLI environment does not resolve the nickname. Do not describe this as a warning-free target-workstation check.

PCBKit semantic checker:
- 3 errors, 15 warnings.
- Two schematic `joined_apart` errors: B3F-1000 internal contact pairs are pins 1+3 and 2+4, but the current SW21 symbol/wiring places each pair across RESET_N and GND.
- One PCB `footprint_lands` error: custom SW21 footprint `PB_OMRON_B3F-1000` interchanges pads 2 and 3 against the canonical part land mapping.
- Four `extra_footprint` warnings are the intentional board-only mounting holes H1–H4.
- Eleven `tracks_stacked` warnings identify short overlapping same-net segments. They are still open cleanup items; do not silently suppress them.
- The KiCad ERC/DRC results and PCBKit semantic results are different check families. The clean electrical error counts in KiCad do not clear the PCBKit SW21 semantic errors.

## Fresh adapter search

- AMPUL AM4262: 8 V DC / 1 A / centre-positive, but 5.5 × 2.1 mm plug; rejected for the CUI PJ-102A's 5.5 × 2.0 mm requirement. Datasheet: https://ampul.eu/en/module/producttopdf/view?id_product=3857
- Robot R Us 9 V / 1 A: S$9.80, centre-positive 5.5 × 2.1 mm; rejected. https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector
- SoundTeoh SPS-EU8: S$20.40, regulated, 1.5 A maximum, selectable 3/5/6/9/12/15 V (no 8 V); exact interchangeable plug dimensions and polarity are not stated. Not qualified. https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1
- No adapter SKU found that proves all required output, current, polarity and exact connector conditions. Keep first power-up on the documented current-limited 8.0 V bench supply. Do not force a 2.1 mm plug.

## Keycaps

- Fresh local Singapore keycap listings (including ktechs) show retail keycap sets, but none confirms the exact 20 required 1U legends: `0–9, A–F, R, G, S, X`.
- Yuzu custom 1U remains the best custom candidate at an indicative US$1.10 per key below 45 units (US$22 for 20) plus US$15 typical shipping. Exact Singapore checkout total, final artwork proof, actual cap dimensions and installed case/adjacent-key clearance remain unverified.
- KAM remains a candidate profile for the 19.05 mm 4×5 MX grid, not an approved purchase or proven assembled fit.

## Enclosure and manufacturing

- The separate PCBKit enclosure project remains a PETG artefact with its own saved 28-check build and 91.8 °C modelled U10 hotspot. It is not the GitHub ASA package.
- The GitHub ASA CAD package and prior 36-check report are separate evidence. Printed fit, strength, airflow and real thermal performance remain untested.
- Factory assembly remains blocked by SW21 semantic error and H1–H4 BOM treatment. Factory placement/rotation review and missing JLCPCB/LCSC identifiers remain open.

## Change control and disposition

- No schematic, PCB, footprint, copper, Gerber, enclosure geometry, BOM, purchasing list, inventory checklist or workbook changed.
- PCBKit `DESIGN.md` and `manufacturing/RELEASE_STATUS.md` received this dated verification record.
- No orders, payments, supplier quote submissions or manufacturing uploads were made.
- **Disposition: FABRICATION HOLD.** Rev P remains an engineering/first-prototype candidate, not production-approved. Required next engineering work: correct SW21 symbol and footprint together and reroute/verify copper; reconcile H1–H4 mechanical treatment; review stacked-track warnings; complete placement preview; physically qualify adapter and keycaps; rebase and print-check the enclosure; measure regulator/heatsink/PCB temperatures and +5 V ripple under full display load.
