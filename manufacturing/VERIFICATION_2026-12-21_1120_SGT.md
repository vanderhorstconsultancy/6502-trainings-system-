# Rev P fresh verification and source-archive reconciliation — 21 December 2026, 11:20 SGT

## Source identity and archive discrepancy

- GitHub `main` HEAD before this report: `0dc9abfef995e1863b0f41d3a0c3370f7672a6a1`.
- Authoritative live PCBKit project: `pvooy7m2oxmlqdp6v`, root files `board.kicad_pcb`, `board.kicad_sch`, `DESIGN.md`.
- Live SHA-256: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; DESIGN `b1dad65ec93ebda1180e29e875fc72ab8904b8bb170e8cb9f78ac7b505dbef6a`.
- Reassembled GitHub XZ streams were downloaded from the committed multipart source archive and independently decompressed. Their uncompressed SHA-256 values are PCB `4411238d233397fb9f6e4ee95854b3fea9805ff70e775fdbd6818e0b9c9a3f88`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; DESIGN `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.
- Therefore all three GitHub KiCad source archive files differ from the live PCBKit roots. The live PCB hash matches the separate enclosure project's PCB source, but not the GitHub archived PCB. The archived schematic still matches the older `e639...` revision, not the current `40632...` schematic. Do not treat the GitHub KiCad source archive as the latest editable design or fabricate from it. Refreshing its multipart files and checksum manifest is a separate required task; no large binary archive was changed in this run.

## Fresh KiCad checks on live PCBKit root

- KiCad CLI version: 10.0.9.
- Schematic ERC completed with exit code 0: 23 warnings; all are local `parts` footprint-library lookup/link configuration warnings.
- PCB DRC completed with exit code 0: 22 warnings; 0 unconnected items and 0 footprint errors. Warnings are local `parts` footprint-library configuration warnings.
- These are successful syntax/design-rule runs with configuration warnings, not zero-warning reports.

## Current factory export check

- Saved latest through-hole-inclusive factory check: 112 BOM references / 81 grouped kinds; 116 placement rows.
- Factory check reports one error: SW21 (Omron B3F-1000) pad/land mapping mismatch between the selected part and the PCBKit canonical factory footprint. It also reports 15 warnings; four PCB-only mounting-hole footprints H1–H4 are not in the schematic BOM.
- The ordinary factory export contains zero placement rows because the populated parts are through-hole; the explicit `--through-hole` export has 116 rows. This is a through-hole placement reference list, not an SMT assembly file.
- Do not submit the current factory package. Resolve SW21 using the exact physical switch's documented orientation and continuity test, classify H1–H4 as mechanical no-fit in the factory package, and inspect a fresh factory preview. Omron's B3F data explains the terminal numbering in a bottom-view orientation, but the installed physical orientation/continuity has not been measured; no pad/net change is authorized from the drawing alone. Datasheet: https://www.gitec-control.com/ficheros/B3F.pdf

## Enclosure reconciliation

- Separate enclosure project `pd3g6keqbojt7i36j` is based on the same PCB SHA-256 `dff3...`; its schematic copy differs, which does not alter the PCB-derived case geometry.
- Current saved manifest is PETG, bed 256 × 256 × 256 mm. Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm. The project contains base/top STL, two 3MF plates, STEP and GLB exports. Saved report is `ok: true`, 28 findings/checks passed.
- This is CAD/export validation only. Physical board fit, locating-lip tolerance, M3 insert installation, heatsink clearance under real hardware, print strength and PETG temperature under load remain untested. Do not infer thermal suitability from CAD success.

## Procurement snapshot

- Yuzu custom keycap page currently lists US$1.10 per 1U below 45U: 20 Cherry-profile keys arithmetic US$22; shipping guide states US$15 to most destinations, so indicative US$37 before any import charges. Singapore delivery is usually under a week after dispatch; production is separate and can take up to 9 working days. Final 4×5 artwork, MX cross-stem fit, shipping checkout and user approval remain open. https://yuzukeycaps.com/custom-keycaps · https://yuzukeycaps.com/guides/orders/shipping
- Exact adapter remains unqualified: regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID plug for CUI PJ-102A. Do not substitute 2.1/2.5 mm plugs.
- U5 24-pin 15.24 mm row-spacing socket remains on hold pending a practical one-piece source or user acceptance of a high MOQ/landed cost.
- No live supplier prices were inserted into the BOM because the remaining special items are not yet fully qualified. Workbook copies in GitHub remain identical by blob SHA; the active PCBKit sandbox does not contain the workbook.

## Release disposition and next gates

- Keep the unchanged electrical design as a first-prototype candidate only.
- Immediate source-control blocker: refresh and reassemble the GitHub PCB, schematic and DESIGN archive from the current PCBKit root, update SHA-256SUMS and re-verify all reassembled hashes before using GitHub as a source-of-truth backup.
- Manufacturing blocker: SW21 factory footprint/land mismatch, H1–H4 classification, and fresh factory preview.
- User/prototype gates: verify SW21 physical continuity/orientation; approve final 20-key artwork/profile; qualify exact 8 V adapter; source U5; perform first-article thermal, MAX7219 5 V ripple, clock, UART, keypad, display and EEPROM tests; physically fit/strength-test the enclosure.
- No schematic/PCB geometry, BOM quantities, inventory ownership, workbook data or manufacturing outputs were changed. No order, payment, fabrication submission or print job was made.
- Disposition remains **first-prototype candidate only; not production-approved or factory-preview-approved**.
