# Rev P scheduled sourcing audit — 13 December 2026, 16:13 SGT

## Repository and project review
- Re-read GitHub `main` before changes; starting head was `13248a02d74552fe4dade242f661a65f4e89c3f4`.
- PCBKit project inventory still identifies `pvooy7m2oxmlqdp6v` as the active Single Board Rev P project.
- PCBKit sandbox reported "Your computer went away" during this run. No fresh ERC/DRC, enclosure check, export or active-board hash check could be completed. Previous recorded passes remain historical only.
- The purchasing workbook exists at `purchasing/6502_RevP_Order_and_Inventory.xlsx` as a binary XLSX. It was not modified; its content-level reconciliation with current CSVs remains outstanding.

## U5 socket — additional catalogue candidates rejected
The active U5 footprint remains a 24-pin wide DIP socket, 15.24 mm row spacing, 2.54 mm pitch, with 1.60 mm pads and 0.80 mm drills.

PCBKit parts-library searches returned catalogue descriptions claiming wide DIP-24 THT sockets, but inspection of the actual KiCad footprints for these exact library records found surface-mount pads and 8.89 mm row spacing:
- CONNFLY Elec DS1009-24AT1WX-0A2, LCSC C72120, library stock snapshot 2,339, USD $0.073: returned footprint `Package_DIP:DIP-24_W8.89mm_SMDSocket_LongPads`, `attr smd`.
- XFCN IC254V-12-24-0743-P1524, LCSC C2874015, stock 366, USD $0.533: same SMD/8.89 mm footprint.
- XKB X5621FV-2X12-C1524D7430, LCSC C2684765, stock 617, same SMD/8.89 mm footprint.

These are **not compatible substitutes** for U5 and must not be ordered. This is a concrete example of why catalogue summary dimensions cannot replace inspection of the exact footprint and manufacturer's drawing.

CNC Tech 245-24-1-06 remains rejected: its drawing specifies a 1.00 mm PCB hole while the active footprint drill is 0.80 mm. Mill-Max 110-99-624-41-001000 remains a candidate on hold pending written confirmation of recommended finished-hole size for the exact part and confirmation of fabricator finished-hole tolerance. Do not change U5 drill or order a socket without that evidence.

The GitHub assembly socket BOM was clarified so the CNC Tech row consistently says REJECTED — DO NOT BUY and identifies historical price/stock as reference only. The inventory and other-suppliers CSVs already show it rejected. No alternative was promoted to an approved purchase.

## Adapter and keypad
- Adapter requirement unchanged: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD × 2.00 mm ID plug for CUI PJ-102A. No exact SKU and current price qualified. Search results continue to surface common 5.5 × 2.1 mm products; these are not accepted as a fit substitute. Do not buy a 2.1 or 2.5 mm plug.
- Ktechs White on Black with Sublegends remains a S$35, 143-key Cherry-profile PBT dye-sub candidate, but no public key-by-key map confirms the 20 required 1U legends and positions (0–9, A–F, R/G/S/X). No keycap purchase approved.
- Adapter reference search: a 9 V POSC09100A data sheet confirms the standard version is 5.5 × 2.1 mm centre-positive, not the required 2.0 mm plug: https://storage.googleapis.com/allegro-offer-attachments/6ebcc2dab144a52a1861e0ba3fc5e62a70c43f645cb9aa4a7bf526563958a34c#page=3. It is not an approved adapter.

## Release disposition
First-prototype candidate only; not production-approved and not turnkey-assembly-ready. Outstanding gates: U5 socket finished-hole qualification; exact adapter; exact 20-keycap coverage; factory placement/rotation preview; 46 of 112 placement part-code gaps if turnkey assembly is desired; workbook/CSV reconciliation; and physical first-article case fit, regulator thermal, +5 V ripple at MAX7219 U6, clock, UART, keypad and memory tests.

No schematic/PCB geometry changes, orders, payments or irreversible actions were made.
