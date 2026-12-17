# Rev P placement export refresh — 17 December 2026, 18:20 SGT

## Scope and source
- PCBKit project: `pvooy7m2oxmlqdp6v`, active root `board.kicad_pcb`.
- PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- KiCad CLI: 10.0.8.

## Fresh checks
- PCB DRC: exit 0; 22 warnings, all custom `parts` footprint-library configuration warnings; 0 unconnected pads and 0 footprint errors.
- Schematic ERC: exit 0; 23 warnings, custom `parts` footprint-link configuration; 0 errors.
- A separate PCBKit check call failed transiently with “Your computer went away”; direct KiCad CLI checks above completed.

## Placement files refreshed in PCBKit workspace
The prior stale exports were backed up under `backups/placement_pre_<timestamp>/`. Fresh KiCad CLI CSV exports were written:
- `manufacturing/PICKPLACE_ALL_FRONT.csv`: 109 top-side positions.
- `manufacturing/PICKPLACE_ALL_BACK.csv`: 3 bottom-side positions: C14, C31, C32.
- `manufacturing/PICKPLACE_SMD_FRONT.csv` and `PICKPLACE_SMD_BACK.csv`: header-only; no SMD-only footprints were found.
- Combined validation: 112 rows, 112 unique references, no duplicates; 109 top + 3 bottom.
- The SMD-only result is intentional: all populated footprints are through-hole. These are placement reference lists, not an SMT machine assembly job.

SHA-256:
- ALL_FRONT: `3cc966076cac9240c77d6e879d4a2a969afec8745f05c6edcf6acae555810f77`
- ALL_BACK: `7dee706e44efe7ad123268949f3aaef1779491cbf3f20e30343cfd93c7ea8ee5`
- SMD_FRONT: `7565b037b9375e5a5070ba77a93488768c56409db7c519ace55cc83bb2f74819`
- SMD_BACK: `7565b037b9375e5a5070ba77a93488768c56409db7c519ace55cc83bb2f74819`

## Assembly scope remains unchanged
Follow `documentation/ASSEMBLY_SCOPE_2026-12-12.md`: supply/install empty IC sockets only; do not supply or install IC chips. U3's ZIF socket is customer-supplied. Y2 receives its DIP-14 socket but not the owner's oscillator. Confirm the assembler accepts manual through-hole socket assembly. The placement refresh does not make the board turnkey-assembly-ready.

## Procurement lookup — 17 December 2026
- Blank 20-key XDA PBT 1U caps: Lazada listing S$4.63; alternate S$6.21. Treat as fit-test candidates only; seller, shipping, MX stem fit and legend method still need confirmation. [Lazada results](https://www.lazada.sg/tag/blank-computer-keyboard/).
- U5 E-TEC LOP-624-S083-95: RS Singapore remains unavailable. Enrgtech UK lists £5.05 each, tube quantity 18 (£90.90 ex VAT). [RS](https://sg.rs-online.com/web/p/dil-sockets/6154967) · [Enrgtech](https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95).
- Adapter: no verified Singapore SKU found meeting regulated 8 V DC, >=1 A, centre-positive, exact 5.5 × 2.0 mm. Jex 8 V/1 A is out of stock and has a 2.1 mm plug. Do not substitute 2.1/2.5 mm. [Jex listing](https://www.jex-electronics.com/pa8v1a.html).

## Release disposition
Placement CSVs are corrected in PCBKit, but factory acceptance format has not been confirmed and the GitHub repository's matching `manufacturing/` CSV paths were not available through the repository content endpoint. The local PCBKit workspace and GitHub source repository are therefore not claimed to be fully synchronized. No Gerbers were regenerated. Factory preview, exact adapter and U5 sourcing, keycap fit/legends, physical enclosure fit, regulator temperature, 5 V ripple, clocks, UART, keypad, display and EEPROM read/write tests remain open. This is a first-prototype engineering candidate, not production-approved.
