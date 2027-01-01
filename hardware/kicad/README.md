## 1 January 2027 — J1 repaired; bare-board prototype package available

**The J1 plated-slot blocker is resolved on the active PCBKit board.** The board now uses the Same Sky PJ-202AH manufacturer slot geometry (pin 1: 3.50 × 1.00 mm; pin 2: 3.00 × 1.00 mm; pin 3: 1.00 × 3.00 mm). Pad centres, connector body position and electrical mapping are preserved: pin 1 VIN_RAW, pin 2 GND, pin 3 unused switched contact. A 0.60 mm local VIN_RAW B.Cu dogleg clears pad 2. The front native pick-and-place export was regenerated for the new footprint origin.

- PCBKit native check: **0 errors / 0 warnings**; 41/41 DRC checks evaluated.
- KiCad 10.0.9 error-level DRC with schematic parity: **0 errors**, 0 unconnected pads; schematic ERC: **0 errors**.
- Factory package and made-file check: 0 blocks/errors/warnings. Gerber ZIP integrity passed. 112 fitted component references / 81 BOM lines; H1–H4 mechanical holes excluded from BOM and placement.
- Gerber ZIP SHA-256: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a.

**Downloads (temporary links expire 8 January 2027):**
- [Bare-board Gerber and drill ZIP](https://pcbkit.io/api/download/gerbers.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL2ZhY3RvcnlfajFfdmVyaWZpZWQvZ2VyYmVycy56aXAiLCJleHAiOjE3OTk0MjAxOTd9.cBPZEn_FPYrWH9uog6MiUeQeKD1iK_3UkoGFVmn9B6U)
- [Complete J1-fixed KiCad + Gerber + BOM/placement + workbook package](https://pcbkit.io/api/download/RevP_J1_FIXED_ORDER_PACKAGE_2027-01-01.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL1JldlBfSjFfRklYRURfT1JERVJfUEFDS0FHRV8yMDI3LTAxLTAxLnppcCIsImV4cCI6MTc5OTQyMTE2N30.9N87PEKSj9p4_czk8JRIyBfv8skGLrlnrCiAKeMlVB0)
- [Active KiCad PCB source](https://pcbkit.io/api/download/board.kicad_pcb?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJvYXJkLmtpY2FkX3BjYiIsImV4cCI6MTc5OTQyMDIwMX0.yE0-RJG6euOl0_7QYusRjfs7mlaZY0jFtkT7hsclumc)
- [Updated order and inventory workbook](https://pcbkit.io/api/download/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6InJlbGVhc2UvMDVfcHVyY2hhc2luZy82NTAyX1JldlBfT3JkZXJfYW5kX0ludmVudG9yeV9DQU5PTklDQUxfMjAyNy0wMS0wMV9KMV9GSVhFRC54bHN4IiwiZXhwIjoxNzk5NDIxMTcxfQ.IkPfXihNak_DzIywtXNhC7SEmc5H418Fzi8KwKh-ozE)

**Release boundary:** this is a bare-board prototype candidate, not a production or PCBA release. No order, payment, factory upload or manufacturing submission has been made. PCBA is not ready: 45 references lack factory numbers and 9 catalogue stock entries are zero. VIN_PROTECTED continuous-current bound remains unspecified. Adapter regulation/ripple and Singapore landed cost remain unqualified. Enclosure thermal model still has a 91.8°C U10 hotspot at 50°C ambient; PETG/ASA documentation and physical fit remain unresolved. Total landed project cost below S$250 is not yet proven.

The full unfiltered KiCad reports retain local-library configuration warnings and warning-level parity findings for intentional no-connect pads/mechanical mounting holes; there are no error-level DRC/ERC findings. Earlier J1 HOLD notes below are superseded by this dated verification. All entries below this 1 January 2027 section are historical snapshots; the current bare-board prototype package supersedes older J1 and no-fabrication holds. PCBA/production remains on hold.

PCBKit project: https://pcbkit.io/p/pvooy7m2oxmlqdp6v
Manufacturer reference: https://www.sameskydevices.com/product/resource/pj-202ah.pdf


**Historical record notice:** All dated entries below this 1 January 2027 status block are historical snapshots. Older J1 footprint, no-fabrication and no-workbook-sync holds are superseded for the bare-board prototype by the current J1-fixed Gerber package and synchronized BOM/placement/workbook records. PCBA assembly and production remain on hold; the current status block at the top governs.


---

# Rev P KiCad source

The active editable KiCad PCB, schematic and design notes are in PCBKit project `pvooy7m2oxmlqdp6v`.

The GitHub multipart XZ source archive under `hardware/kicad/source/` was last refreshed on 8 December 2026 and remains **STALE as of 27 December 2026**. Do not use that archive for fabrication. Active PCBKit hashes verified 1 January 2027: PCB `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; DESIGN.md `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`. The GitHub multipart source archive remains historical; use the current PCB source/order package links above.

See `hardware/kicad/audits/2026-12-27_0520_SGT.md`, `hardware/kicad/REV_P_STATUS.md` and `manufacturing/RELEASE_STATUS.md`. Rev P remains a first-prototype engineering candidate, not a production approval.
