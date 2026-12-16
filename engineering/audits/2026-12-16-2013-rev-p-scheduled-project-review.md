# Rev P scheduled engineering review — 2026-12-16 20:13 SGT

## Scope and starting state
- Re-read repository `vanderhorstconsultancy/6502-trainings-system-`, branch `main`, before work. Observed branch head: `f8520aaf3170398cf6a29c3576e57012031517d5`.
- PCBKit project inventory identifies the active project as `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- PCBKit project-shell inspection confirms active root files `board.kicad_pcb` and `board.kicad_sch`; SHA-256 values observed in this project: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Root `DESIGN.md` confirms the active power baseline: regulated 8 V DC preferred, 9 V fallback only after headroom/thermal review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Legacy `scripts/design.py` power note is not authoritative. Do not use 12 V or force a 2.1 mm plug.

## Verification status in this run
- PCBKit project-list and shell inspection succeeded.
- Fresh `PCBKit check`, enclosure-check and net-inspection attempts were made, but the PCBKit execution service returned “Your computer went away. Try again.” No new DRC/ERC/enclosure result is claimed in this run.
- Previously stored reports are historical evidence only, not a fresh check for this run. Existing root KiCad report files are dated 16 Dec 09:25; they should be rerun when the PCBKit service is available.
- The PCBKit root project contains many archived and alternate board files. Continue to select only root `board.kicad_pcb` and `board.kicad_sch` for Rev P checks.

## Keycap sourcing update
- Krome’s live product page “Create Your Own Custom Cherry Text Keycap” lists £3.00 per individual keycap, in stock at the time of page retrieval; each is 1U Cherry profile, PBT, UV-printed, and described as fitting Cherry MX-style switches. Row-height options are R1–R4. Shipping is calculated separately; custom designs are non-returnable.
- Indicative 20-piece subtotal: £60.00 before shipping/import costs. This is a listing-based subtotal, not a delivered quotation or order.
- Required legends remain exactly: 0–9, A–F, R, G, S, X (20 keys). No Shift key and no additional letters.
- Product page does not establish the appropriate single row-height choice for the trainer's 4×5 keypad, nor provide a final 20-key proof. Keep as preferred price candidate only; do not promote to approved BOM/order source until the keycap row/profile and proof are confirmed.
- Source: https://www.kromekeycaps.com/products/create-your-own-custom-cherry-text-keycap

## Power connector and adapter
- Same Sky (formerly CUI) PJ-102A is specified as a through-hole right-angle jack for 5.50 mm OD / 2.00 mm ID plugs. Its drawing shows the 2.00 mm centre pin and mating plug geometry.
- Source: https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425
- No exact regulated 8 V, ≥1 A, centre-positive adapter with a verified 5.5 × 2.0 mm plug was established in this run. Common 5.5 × 2.1 mm alternatives remain unapproved. Adapter remains HOLD; no SKU promoted to the BOM.

## Purchasing and release consistency
- Repository tree confirms a current workbook binary exists at `purchasing/6502_RevP_Order_and_Inventory.xlsx` and matching release copies at `release/01_manufacturing/` and `release/05_purchasing/` (same Git blob SHA `78bac52311456fed56f77aedbe994bf53dbb5126`). This is a repository-level identity check, not a workbook-content audit.
- Purchasing CSVs and order lists are present. No changes were justified because U5, adapter and keycap fit/proof remain unqualified.
- The manufacturing tree still contains a dated 7 Dec board-fab ZIP. It must not be represented as freshly generated from the current active PCB unless source/export hashes are compared.
- Enclosure source, report and split compressed STEP/STL assets exist in the repository. No new physical-print or fit validation was possible in this run.

## Open prototype holds
1. Fresh KiCad ERC/DRC and schematic/PCB pad-net comparison when PCBKit service recovers.
2. Exact 8 V / ≥1 A / centre-positive / 5.5 × 2.0 mm adapter SKU.
3. U5 through-hole DIP-24 socket: actual tail diameter and 15.24 mm row spacing must be verified against the 0.80 mm finished-hole design; do not buy the previously rejected CNC Tech 245-24-1-06 and do not enlarge holes.
4. Final keycap row-height selection, 20-legend proof and delivered price.
5. 46/112 factory placement codes and placement/rotation review.
6. Re-export Gerbers/drills/placement/BOM from the verified active PCB and reconcile all release copies.
7. Physical first-article thermal, MAX7219 5 V ripple, clock/UART, EEPROM timing/readback, keypad/display and enclosure fit/strength tests. Existing thermal/PDN simulations remain warnings, not measurements.

**Disposition:** engineering candidate for a controlled first prototype only; not approved for manufacture or purchase. No schematic, PCB, BOM, workbook, inventory or order-list changes; no orders or payments.
