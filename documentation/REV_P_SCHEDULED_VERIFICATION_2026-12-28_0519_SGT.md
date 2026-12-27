# Rev P scheduled verification — 28 December 2026, 05:19 SGT

## Starting state

- GitHub main latest commit observed before edits: `49e52e54f8ceedc432a86ccf88609e4dd6342b02`.
- Active PCBKit electrical project: `pvooy7m2oxmlqdp6v`.
- Enclosure project: `pd3g6keqbojt7i36j`.
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- DESIGN.md SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.

## Electrical checks

Ran the native PCBKit check against the active root PCB and schematic. The board still has exactly one design error: J1 PJ-202AH plated-hole geometry does not accept the manufacturer lead dimensions. The checker reports zero PCB warnings and zero schematic electrical errors or warnings. The 68 parts-set coverage notices remain metadata/sourcing coverage gaps, not 68 new electrical faults.

J1 must not be replaced by the set footprint as a simple substitution: previous scratch-only checks found copper, solder-mask and clearance conflicts. Keep active electrical sources unchanged until a copper-aware redesign passes full DRC and physical land-pattern review.

## Current sourcing refresh

- **J1:** DigiKey Singapore PJ-202AH listing checked 28 Dec 2026: S$1.18 ex-GST / S$1.2862 incl. GST at quantity 1; quantity breaks include S$1.001 ex-GST at 10. Search snapshot shows 33,477 in stock and 17-week standard lead time. This is a volatile listing snapshot, not a reserved allocation. Manufacturer terminal/slot geometry remains the PCB blocker.
- **Custom keycaps:** Yuzu custom pricing page checked 28 Dec 2026: US$1.10 per 1U below 45U, so 20 keys calculate to US$22 before shipping, tax and import charges. Yuzu's current FAQ says custom sets are made to order from 10 keys, while its homepage advertises no minimum; the 20-key request qualifies either way. Official KAM guide specifies uniform 9.05 mm height, PBT and MX cross stem. The official compatibility guide confirms KAM is for standard-height MX switches and 19.05 mm spacing. This confirms profile/stem compatibility in principle, but exact custom legends, configured cart, photo proof and installed physical fit remain unapproved.
- **Adapter:** AMPUL AM4262 remains a nominal candidate: 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, listed €5.86 excl. VAT on the existing procurement record. Current search result reconfirmed nominal specs but did not independently expose a current price. Regulation tolerance, ripple/noise, safety evidence and Singapore landed checkout remain unqualified. Continue current-limited bench bring-up.
- Other sourced lines (DS1–DS8, R3, MX2A-11NW switches and sockets) were not repriced in this run; existing snapshots should not be represented as live checkout quotes.

## Enclosure and workbook

Reopened the enclosure project's dated `enclosure/out_active_20261227` output. Base/top STEP and GLB, base/top STL and two 3MF plates are present. The report remains `ok: true` with 28 checks and zero failed findings. Its manifest specifies PETG, 70 °C softening limit, and 245.8 × 205.8 × 14.1 mm base and 249.4 × 209.4 × 40.0 mm top print envelopes. This is CAD verification only. The older default `enclosure/out` output remains stale. Prior U10 model hotspot of 91.8 °C at 50 °C ambient remains a serious thermal risk; physical fit/thermal tests and PETG-versus-ASA decision remain open.

The workbook is present in the local PCBKit project at `old-disk/purchasing/6502_RevP_Order_and_Inventory.xlsx` (31,057 bytes). It contains six sheets: Current PCB BOM, Mouser Search, Other Suppliers, Inventory Check, Read Me and Assembly Socket BOM. It was not edited. The Python environment lacks openpyxl; sheet structure was inspected through the XLSX ZIP/XML container, but cell-level reconciliation against CSV records was not completed. BOM/order/inventory/workbook reconciliation therefore remains open. Y2 remains user-owned with exact MPN not recorded; physical marking and 1.000 MHz output require owner-side verification.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No active PCB/schematic change, BOM quantity change, workbook edit, Gerber release, purchase, payment, supplier contact, factory upload, manufacturing submission or printing was performed. Remaining gates include J1 redesign, configured-library KiCad DRC/ERC, 69 factory placement previews, Y2 identification/output, adapter qualification, keycap proof/fit, workbook reconciliation, stale KiCad archive refresh, and physical enclosure/thermal tests.
