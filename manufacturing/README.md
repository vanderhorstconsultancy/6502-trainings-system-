## 1 January 2027 — J1 repaired; bare-board prototype package available

**The J1 plated-slot blocker is resolved on the active PCBKit board.** The board now uses the Same Sky PJ-202AH manufacturer slot geometry (pin 1: 3.50 × 1.00 mm; pin 2: 3.00 × 1.00 mm; pin 3: 1.00 × 3.00 mm). Pad centres, connector body position and electrical mapping are preserved: pin 1 VIN_RAW, pin 2 GND, pin 3 unused switched contact. A 0.60 mm local VIN_RAW B.Cu dogleg clears pad 2. The front native pick-and-place export was regenerated for the new footprint origin.

- PCBKit native check: **0 errors / 0 warnings**; 41/41 DRC checks evaluated.
- KiCad 10.0.9 error-level DRC with schematic parity: **0 errors**, 0 unconnected pads; schematic ERC: **0 errors**.
- Factory package and made-file check: 0 blocks/errors/warnings. Gerber ZIP integrity passed. 112 fitted component references / 81 BOM lines; H1–H4 mechanical holes excluded from BOM and placement.
- Gerber ZIP SHA-256: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a.

**Downloads (temporary links expire 8 January 2027):**
- [Bare-board Gerber and drill ZIP](https://pcbkit.io/api/download/gerbers.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL2ZhY3RvcnlfajFfdmVyaWZpZWQvZ2VyYmVycy56aXAiLCJleHAiOjE3OTk0MjAxOTd9.cBPZEn_FPYrWH9uog6MiUeQeKD1iK_3UkoGFVmn9B6U)
- [Complete J1-fixed KiCad + Gerber + BOM/placement + workbook package](https://pcbkit.io/api/download/RevP_J1_FIXED_ORDER_PACKAGE_2027-01-01.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL1JldlBfSjFfRklYRURfT1JERVJfUEFDS0FHRV8yMDI3LTAxLTAxLnppcCIsImV4cCI6MTc5OTQyMDIwNX0.iQOnDjPQWUTkZuRPmK-llFEIdY7iqciDGH7DB_7O_c4)
- [Active KiCad PCB source](https://pcbkit.io/api/download/board.kicad_pcb?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJvYXJkLmtpY2FkX3BjYiIsImV4cCI6MTc5OTQyMDIwMX0.yE0-RJG6euOl0_7QYusRjfs7mlaZY0jFtkT7hsclumc)
- [Updated order and inventory workbook](https://pcbkit.io/api/download/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6InJlbGVhc2UvMDVfcHVyY2hhc2luZy82NTAyX1JldlBfT3JkZXJfYW5kX0ludmVudG9yeV9DQU5PTklDQUxfMjAyNy0wMS0wMV9KMV9GSVhFRC54bHN4IiwiZXhwIjoxNzk5NDIwMjA5fQ.LGIrWKgHGTEQjCjDACzeO-oCwcqDNyvHPb-nxip8fpI)

**Release boundary:** this is a bare-board prototype candidate, not a production or PCBA release. No order, payment, factory upload or manufacturing submission has been made. PCBA is not ready: 45 references lack factory numbers and 9 catalogue stock entries are zero. VIN_PROTECTED continuous-current bound remains unspecified. Adapter regulation/ripple and Singapore landed cost remain unqualified. Enclosure thermal model still has a 91.8°C U10 hotspot at 50°C ambient; PETG/ASA documentation and physical fit remain unresolved. Total landed project cost below S$250 is not yet proven.

The full unfiltered KiCad reports retain local-library configuration warnings and warning-level parity findings for intentional no-connect pads/mechanical mounting holes; there are no error-level DRC/ERC findings. Earlier J1 HOLD notes below are superseded by this dated verification.

PCBKit project: https://pcbkit.io/p/pvooy7m2oxmlqdp6v
Manufacturer reference: https://www.sameskydevices.com/product/resource/pj-202ah.pdf

---

# Rev P manufacturing records

**FABRICATION HOLD — the existing manufacturing export is not approved for ordering.** Its linked Gerber package is from the 8 December 2026 source snapshot and predates the 25 December active PCBKit PJ-202AH source. The live active PCB SHA-256 is `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; no current synchronized Gerber archive is published here. Re-export only after J1 plated-slot geometry is qualified and the active KiCad source archive is synchronized. Inspect the factory preview and review all 116 THT placements before any submission. See [the 25 Dec audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-25_2311_SGT.md).

# Rev P manufacturing records

The current active-board BOM is `BOM.csv`; `BOM_missing_MPN.csv` is currently empty apart from its header; all 112 PCB BOM references have MPNs. `GERBER_DOWNLOAD.txt` points to the current 8 Dec 2026 PCBKit export. The current first-prototype decision and remaining risks are in `PROTOTYPE_ORDER_READINESS_2026-12-08.md` and `RELEASE_STATUS.md`.

The current Gerber ZIP is a bare-board fabrication candidate, not a turnkey assembly package: 46/112 parts lack LCSC/JLCPCB codes. Always inspect the factory-generated preview before submitting an order. No PCB order or case print job has been submitted.
