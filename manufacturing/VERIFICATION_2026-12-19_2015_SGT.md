# Rev P verification and sourcing update — 19 December 2026, 20:15 SGT

This run reopened the authoritative PCBKit project and repeated independent KiCad command-line checks against its saved root files. No electrical or mechanical design files were changed.

## Source identity and repository

- PCBKit project: `pvooy7m2oxmlqdp6v` — “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- GitHub branch: `main`, parent baseline `9e76ea6bc7ec5b929facfb0431f81f477b0f8b10`.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- KiCad CLI version: 10.0.9.

The PCBKit account still contains three distinct project copies. The single-board project above remains the designated source. The two other copies are not promoted or reconciled by this run.

## Fresh KiCad checks

The active root files were checked with KiCad CLI 10.0.9:

| Check | Result |
|---|---:|
| Schematic ERC | 0 errors, 23 warnings |
| PCB DRC | 0 unconnected items, 0 footprint errors, 22 warnings |
| Source hash change | None |

All ERC warnings are footprint-link configuration warnings: 22 refer to the project-local `parts` library and one symbol (R11) has an empty library identifier. All 22 DRC warnings say the `parts` footprint library is not enabled in the command-line configuration. The root project contains `fp-lib-table` and `parts.pretty`, but this CLI invocation did not load that project library into its active configuration. These warnings are not evidence of electrical errors; equally, they are not to be silently waived. A target-workstation KiCad run with the project library correctly registered is still required for clean reports.

The checks completed successfully as processes, but their reports are warning-only rather than clean-zero-warning reports. No design source was edited to suppress warnings.

## Enclosure and manufacturing outputs

The last explicit enclosure check remains the 11:18 SGT report: 36/36 CAD checks passed, board 240 × 200 × 1.6 mm, ASA base 245.7 × 205.7 × 14.1 mm, top 250 × 210 × 40 mm, 2.50 mm minimum heatsink clearance. This run did not regenerate the enclosure or manufacturing exports, and did not perform physical fit, strength, airflow or thermal tests.

The existing manufacturing and purchasing workbook / CSVs were inspected. The purchasing README says the local PCBKit workbook differs from the GitHub workbook in seven U5-related purchasing/status cells; the GitHub workbook mirrors are identical to each other but are not proven synchronized to the local workbook. Binary synchronization remains open. No workbook or purchasing CSV was changed.

## Current sourcing evidence

### U5 — E-TEC LOP-624-S083-95

- Manufacturer geometry remains a match for the active 0.80 mm drill.
- RS Singapore product page says currently unavailable and intended range removal.
- RS Taiwan category page displays TWD 2,206.80 ex tax for a tube of 18 (TWD 122.60 each) and labels the item in stock, while another RS Taiwan DIL category page labels the same stock number temporarily out of stock. Treat RS Taiwan availability as conflicting, not confirmed.
- Enrgtech UK lists the exact part as **Pre-order**, 18+ at £5.05 each (£90.90 for 18, ex VAT). Enrgtech's published international shipping for destinations outside Europe starts at £50. This is not an in-stock or landed Singapore quotation.
- Disposition: U5 remains HOLD. Do not change the footprint or add the item to an approved buy list until a supplier confirms physical availability, export/delivery to Singapore, lead time and full landed cost.

### Keycaps

Yuzu's current page lists US$1.10 per 1U for sets below 45U. Twenty 1U caps = US$22. Its shipping guide says US$15 to most destinations, with exact destination pricing at checkout; Singapore delivery is usually under a week after dispatch, and production takes up to nine working days. Custom sets receive photo approval before dispatch. Singapore import fees may apply.

- Indicative subtotal plus typical shipping: US$37; not a confirmed delivered price.
- Legends remain `0–9, A–F, R, G, S, X`.
- Still required: exact MX-cross stem confirmation, chosen profile, full 20-key artwork proof and physical fit confirmation.
- Disposition: preferred design route, not purchase-approved.

### Power adapter

No exact Singapore-stocked unit was confirmed in this run. Requirement remains regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.0 mm ID for the CUI PJ-102A jack. 2.1 mm and 2.5 mm plugs remain rejected. The 8 V bench supply remains the approved first-bring-up method; a standalone adapter is not a blocker for that test.

## Engineering holds and release

The previous normal-detail PCBKit model still records U10 L7805 temperature 93.2 °C at a 50 °C still-air scenario, 1.13 W regulator dissipation, and U6 +5 V impedance peak 3.2 Ω at 37.6 MHz versus a 1.64 Ω target. These are simulations, not physical measurements. Do not modify copper or bypass placement without a reviewed design change and repeat analysis.

No schematic, PCB, BOM quantities, order list, inventory ownership, workbook, enclosure or manufacturing output was changed. No order, payment or irreversible action was made.

**Disposition: first-prototype candidate only; not production-approved or turnkey-assembly-ready.**

Next gates:
1. Register the project-local `parts.pretty` library in the target KiCad configuration and repeat ERC/DRC; resolve the blank R11 library identifier.
2. Confirm U10/heatsink temperature and U6 rail ripple/PDN on a powered first article.
3. Obtain a genuinely deliverable U5 quotation.
4. Qualify the exact 8 V / 5.5 × 2.0 mm adapter if standalone use is desired.
5. Approve keycap profile, MX stem and photo proof.
6. Physically print/fit the enclosure and inspect the factory Gerber/drill/placement preview.
