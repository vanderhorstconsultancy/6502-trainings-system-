# Rev P scheduled verification — 29 December 2026, 05:13 SGT

## Starting state and active source

- GitHub `main` head was `4f3df8bacd04da70c30404339bb269297a99374d`; commit metadata and current release/procurement files were fetched before any proposed change.
- PCBKit active electrical project: `pvooy7m2oxmlqdp6v`. Enclosure project: `pd3g6keqbojt7i36j`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Design notes SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- No electrical source file changed.

## Fresh electrical checks

- PCBKit `pcbkit check board.kicad_pcb board.kicad_sch --json`: 1 error, 0 warnings. The sole error is J1 PJ-202AH pad-hole geometry. Active pads are 1.60 × 1.00 mm (pins 1/2) and 1.00 × 1.60 mm (pin 3); PCBKit reports lead corner envelopes 3.01, 2.52 and 2.53 mm and recommends its PJ-202AH footprint. No footprint substitution was made because the complete copper, solder-mask, board-edge and DRC consequences are not yet verified.
- Schematic electrical check: 0 errors and 0 warnings.
- Independent KiCad CLI 10.0.9: DRC reports 22 local `parts` footprint-library configuration warnings, 0 unconnected pads and 0 footprint errors. ERC reports 23 footprint-library configuration warnings and 0 electrical errors. These warnings are configuration/link findings, not electrical errors; configured-library sign-off remains open.

## Local-only factory package preflight

Ran `pcbkit factory board.kicad_pcb -o /tmp/revp-factory-current --through-hole`. No `--quote` was used; nothing was uploaded or sent externally.

- Generated local Gerber/drill ZIP, BOM and positions files.
- 112 component placements, 81 BOM groups; 43 placements factory-oriented and 69 require preview review.
- The board check blocks on J1.
- The factory package checker also reports H1–H4 as board items absent from BOM. These are the four intentional mounting-hole locations; the case uses four M3 heat-set inserts. This needs a deliberate manufacturing/BOM policy decision rather than blindly adding assembly parts.
- R3 (C1371014) and DS1–DS8 (C6671987) have zero stock in the JLCPCB library snapshot. This is factory-library stock only; it does not negate the separately recorded distributor sourcing routes.
- Many THT parts lack factory numbers and remain manual soldering / sourcing work. No factory upload, quote, submission or order was made.

## Workbook and BOM reconciliation

- Opened canonical workbook `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx` using openpyxl 3.1.5. SHA-256 remains `8b367f91e59845bce6c41812daa0b1061245239ce1bf7550fe1542450e0fa2aa`.
- Workbook has 7 sheets. Current PCB BOM has 112 data rows; manufacturing/BOM.csv also has 112 data rows; Inventory Check has 127 data rows; Other Suppliers 16; Assembly Socket BOM 8.
- Row-level comparison found a substantive stale workbook discrepancy at J1: workbook still says PJ-102A / C20518877 / old footprint, while active schematic-derived manufacturing/BOM.csv says Same Sky PJ-202AH / C7435395 / PJ-202AH footprint. This is a release-critical mismatch and must be corrected in the workbook before the order pack is considered consistent.
- Other differences are primarily expanded owner-supplied loose-IC / socket-installation notes in the workbook versus blank notes in the exported BOM. Preserve these explanatory notes when reconciling; do not overwrite them blindly.
- Workbook and source BOM were not modified in this run because the binary workbook update and full row/notes reconciliation need to be done together and revalidated. Quantities and ownership were not changed.

## Adapter and keycaps — current public evidence

- AMPUL AM4262 official listing is €5.86 excluding VAT and marked in stock. It specifies 8 V DC, 1 A, centre-positive 5.5 × 2.1 mm plug, 1 m cable and IP22. Its product data does not establish adequate regulation/ripple/noise or a Singapore landed quote. Keep the current-limited 8.0 V bench supply for first bring-up. Source: [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- Same Sky PJ-202AH datasheet confirms 2.0 mm actual centre contact and the 5.5 × 2.1 mm mating standard. DigiKey Singapore listing is S$1.18 ex-GST at quantity one (S$1.2862 incl. GST); a current search snapshot showed 33,547 stock. Standard lead-time field remains 17 weeks. Source: [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) and [Same Sky datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf).
- Yuzu custom pricing page is US$1.10 per 1U below 45U; 20 keys calculate to US$22 before shipping/import. Shipping page says US$15 to most destinations and Singapore is usually under a week after dispatch, but exact Singapore checkout and customs charges are not verified. KAM profile and MX cross mount remain the preferred specification. Artwork, configured checkout, actual photo proof and installed physical fit remain pending. Sources: [Yuzu custom pricing](https://yuzukeycaps.com/custom-keycaps), [KAM profile](https://yuzukeycaps.com/guides/keycap-profiles/kam), [shipping](https://yuzukeycaps.com/guides/orders/shipping).

## Enclosure

- Reopened enclosure project status and dated output `enclosure/out_active_20261227`.
- Manifest links to active PCB SHA-256 above. Base STEP/GLB/STL and top STEP/GLB/STL plus two 3MF plates are present.
- Report says 28 checks passed, 0 failed; 135 board solids have known heights, placed enclosure parts have zero reported overlap, and standard 18 mm 1U keycap envelopes have 1 mm clearance in CAD. This is a geometric envelope check, not a physical Yuzu cap fit.
- PETG is the current model material. Its manifest lists a 70 °C softening limit. The previously recorded U10 thermal-model hotspot is 91.8 °C at 50 °C ambient; physical thermal validation and material decision remain open. Do not print.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next work: correct and validate the canonical workbook's J1 row against the active board BOM; reconcile explanatory notes and inventory/order lists; decide how H1–H4 are represented in factory BOM preflight; resolve J1 footprint with manufacturer-native CAD/sample and full DRC; review 69 placement previews; verify Y2 physical marking and 1 MHz TTL output; qualify adapter; approve keycap artwork/fit; mitigate U10 thermal risk. No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.
