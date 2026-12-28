# Rev P scheduled verification — 29 December 2026, 06:20 SGT

## Starting state

- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and read its saved status.
- GitHub `main` latest commit at start: `8dfd7de6bb0f8630f109dc7874e6b34621e30b24`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- DESIGN SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- All three electrical/design source hashes are unchanged.

## Fresh native verification

PCBKit native `pcbkit check board.kicad_pcb board.kicad_sch --json`:
- PCB: 1 error, 0 warnings.
- Schematic: 0 electrical errors, 0 warnings.
- Sole PCB error: J1 PJ-202AH lead/footprint hole mismatch. Current holes are 1.60 × 1.00 mm; the native checker reports manufacturer lead envelopes of 3.50 × 1.00 mm, 3.00 × 1.00 mm and 3.00 × 1.00 mm, with corner envelopes exceeding the current drills.
- No active footprint change was made. Earlier scratch-only replacement tests showed copper short, mask and clearance conflicts; a copper-aware redesign and complete DRC remain required.

## Canonical workbook correction in PCBKit

Updated `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx` in the PCBKit project.

- Previous SHA-256: `8b367f91e59845bce6c41812daa0b1061245239ce1bf7550fe1542450e0fa2aa`.
- New SHA-256: `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`.
- Reopened with openpyxl; all seven sheets load successfully.
- Corrected the J1 identity in Current PCB BOM, Mouser Search and Inventory Check to match active `manufacturing/BOM.csv`: Same Sky PJ-202AH, `parts:BarrelJack_Pin2mm_PJ-202AH`, JLCPCB C7435395, DigiKey CP-202AH-ND.
- Preserved quantity 1 and the plan-to-buy/verify state; explicitly marked J1 footprint HOLD.
- Appended dated adapter/keycap sourcing evidence and a reconciliation-log entry. Historical notes and owner-supplied rows were preserved.
- A byte-identical pre-edit backup remains alongside the workbook. No electrical source, BOM quantity, inventory ownership or purchase status was changed.
- The updated workbook is in the PCBKit project sandbox. The GitHub repository has a binary workbook at the corresponding canonical path; the connected GitHub text-file writer does not support safely writing XLSX bytes, so that binary was not overwritten in this run.

## Current public sourcing evidence — checked 29 Dec 2026

- AMPUL AM4262 official page: €5.86 excl. VAT and listed in stock; nominal 8 V DC / 1 A / 8 W, centre-positive 5.5 × 2.1 mm, 1 m cable, IP22. Product page does not establish ripple, noise or regulation tolerance; Singapore landed cost and adequate safety/compliance documentation remain unverified. Keep first bring-up on a current-limited 8.0 V bench supply. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom pricing page: US$1.10 per 1U below 45U, so 20 × 1U arithmetic is US$22 before shipping/import charges. Current homepage says no minimums; custom product is made to order and photo approval occurs before dispatch. Shipping page says US$15 to most destinations, Singapore usually under a week after dispatch, but exact checkout shipping and import charges must be confirmed. KAM remains the preferred profile, but actual 20-key artwork, photo proof and installed fit are not approved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping
- J1 public sourcing references retained in the prior procurement addendum: JLCPCB C7435395 and DigiKey Singapore CP-202AH-ND. Stock/price snapshots do not resolve the physical plated-hole mismatch.

## Enclosure and manufacturing gates

The last dated enclosure audit remains CAD-only: 28/28 checks passed and output manifest matched the active PCB. Physical fit, connector insertion and thermal tests have not been performed. U10 model hotspot remains 91.8 °C at 50 °C ambient against the stated PETG 70 °C softening limit. PETG versus ASA remains unresolved.

Factory preflight remains blocked by J1 and the H1–H4 mounting-hole/BOM policy. The previous verified count is 112 placements / 81 BOM groups, 43 factory-oriented placements and 69 requiring preview review. No factory upload, quote or submission was made.

## Release disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Open gates: J1 copper-aware footprint redesign and full DRC; configured KiCad library DRC/ERC; H1–H4 factory BOM treatment; 69 placement previews; Y2 physical marking and 1 MHz TTL output test; adapter output qualification and Singapore landed cost; keycap legend artwork/photo approval and physical fit; enclosure thermal mitigation and physical fit; reconcile the GitHub binary workbook with the corrected PCBKit workbook using a binary-capable, hash-verified path.

No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.
