# Rev P scheduled verification — 2 January 2027, 10:18 SGT

## Scope and source identity

Reopened the authoritative PCBKit project **6502 Hexadecimal Microcomputer Trainer — Single Board Rev P** and checked the active root files before changing records.

- PCB SHA-256: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md SHA-256: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

The completed native PCBKit check returned **0 errors and 0 warnings**. This result is not a substitute for a configured KiCad workstation sign-off; the project history records local `parts` library configuration warnings in KiCad 10.0.9. No schematic or PCB source was changed in this run.

## Manufacturing output — important clarification

The current PCBKit factory status reports `current`. Its recorded preflight has zero blocks, errors or warnings. The active Gerber archive was independently tested with `unzip -t`: all archive entries passed. The current archive SHA-256 is:

`26870fed3f1e2434e35b35de4025675867da765b185871558192bafbc65a571e`

The archive contains the 2-layer copper, solder-mask, silkscreen, board-outline, plated/non-plated drill and job files. It is a **bare-board** output.

The factory BOM contains **112 component references grouped into 81 BOM lines**. The placement CSV has only its header: **zero automated placement entries**. The factory report explicitly says all 112 are through-hole and left for hand soldering; the `--through-hole` option is a separate export mode. Therefore, do not describe the current export as 112 placements or an assembled/PCBA-ready package.

The factory report lists **45 references without factory part numbers** and **9 zero-stock entries**: R3 and DS1–DS8. The missing-number list includes all 20 keypad switches, several passive parts, key ICs and both oscillator references. No factory assembly is currently supported by this output.

## Purchasing workbook and sourcing

The canonical seven-sheet workbook present in the PCBKit project is:
`release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx`

Its current local SHA-256 is `0e3e2a03e8c3ff8d7d9ee673e1067d1fe7c72d8528c9eda9dcd0edb4d5b01b9f`. This is a local project artifact hash; do not assume it matches the GitHub workbook until byte-for-byte synchronization is checked. No workbook, BOM quantities, inventory quantities or order status were changed in this run.

- **Adapter candidate:** AMPUL AM4262 is currently listed at €5.86 excluding VAT and marked in stock on the supplier page. Published specifications are 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug, 1 m cable and IP22. This establishes nominal connector/polarity compatibility only. Loaded regulation, ripple/noise, safety evidence applicable to Singapore and Singapore landed cost are not verified. Continue using a current-limited 8.0 V bench supply for first bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- **Custom keycaps:** Yuzu's current page lists US$1.10 per 1u for orders below 45u; 20 × 1u therefore has a US$22 base arithmetic estimate before any shipping/tax. Its FAQ confirms custom sets from 10 keys, standard MX cross-mount compatibility, up to 9 working days production and a photo-approval step. Exact profile/legend proof, physical switch/plate/case clearance and Singapore checkout cost remain open. KAM is a profile candidate, not an approved fit. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/faq

## Enclosure

The separate enclosure project remains on hold. Its saved geometry checks do not establish thermal or physical-fit approval. The existing project status records a modelled U10 board hotspot of 91.8°C at 50°C ambient, a 90°C heatsink envelope and PETG/ASA documentation conflict. Do not print until the model is reconciled against the actual regulator/heatsink and a first-article thermal/fit test is completed.

## Release disposition

**BARE-BOARD PROTOTYPE CANDIDATE — NOT PCBA OR FULL ENCLOSURE RELEASE.**

Open gates:
1. Reconcile the repository README's historical wording about placements with the current zero-entry placement CSV and hand-solder-only factory report.
2. Resolve/qualify the 45 missing factory numbers and 9 zero-stock entries if factory assembly is still desired; otherwise keep explicit hand-assembly instructions and manual procurement.
3. Define the protected-input continuous-current limit and complete current-dependent track/protection checks.
4. Configure the custom KiCad `parts` library on the target workstation and archive full DRC/ERC reports.
5. Qualify the adapter electrically and establish delivered cost in Singapore.
6. Approve keycap artwork/profile and verify installed clearance.
7. Reconcile enclosure material notes and complete thermal and physical first-article tests.
8. Reconcile the workbook and other purchasing artifacts against the exact active source/package before claiming the S$250 total budget is met.

No order, payment, supplier contact, factory submission, manufacturing upload or print job was made.
