# Rev P scheduled verification — 27 December 2026, 09:17 SGT

## Starting point
- Re-read GitHub `main`; actual starting HEAD: `a354c29c0d3a68824f478fd9ceacb44b77272a15`.
- Re-read PCBKit project inventory and statuses. Electrical project: `pvooy7m2oxmlqdp6v` (Single Board Rev P). Enclosure project: `pd3g6keqbojt7i36j` (PETG case). The electrical project contains many historical/evaluation board files; `pcbkit.json` selects only root `board.kicad_pcb` as the main board. Do not use alternate board files as the release source.
- Enclosure project's saved status still awaits physical print/fit/thermal testing and PETG-versus-ASA decision.

## Active electrical source
- Root PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Root schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Explicit PCBKit check of `board.kicad_pcb` and `board.kicad_sch`: exit 0; zero native errors and warnings; zero PCB design findings and zero schematic electrical findings. The schematic still reports 68 parts-set coverage notices, including Y2 with no exact MPN. These notices are sourcing/library coverage gaps, not native DRC/ERC findings.
- Independent KiCad CLI 10 checks: DRC reports 22 warnings, 0 unconnected pads and 0 footprint errors; ERC reports 23 warnings and 0 errors. The warnings are the project-local `parts` footprint/symbol library not enabled in the CLI's active configuration. The project has `fp-lib-table` and `sym-lib-table` entries pointing at `${KIPRJMOD}`; an isolated temporary HOME/table test did not remove the CLI warnings. Do not suppress these warnings or claim configured-library sign-off.
- No schematic, PCB, footprint, BOM or manufacturing output was changed.

## J1 and adapter
- Current footprint is Same Sky PJ-202AH. Manufacturer datasheet states a Ø2.0 mm jack centre pin and a 5.5 mm OD / 2.1 mm ID mating plug family. These dimensions are complementary; 2.0 mm describes the jack contact pin, not the mating plug's nominal ID.
- Active PCB pad centres/orientation match the manufacturer's layout, but active oval drills (1.6×1.0 mm, 1.6×1.0 mm, 1.0×1.6 mm) are not qualified against the recommended 1.00×3.50 mm / 1.00×3.00 mm plated slots. Keep J1 unchanged pending native CAD or physical sample.
- AMPUL AM4262 remains the strongest surfaced nominal adapter candidate: 8 V DC, 1 A, centre-positive, 5.5×2.1 mm; listed €5.86 ex VAT. It is dimensionally/polarity compatible with PJ-202AH on published specs, unlike older notes referring to PJ-102A. Regulation tolerance, ripple/noise, safety/compliance evidence and Singapore landed price are not established. Bench-first remains current-limited 8.0 V.

## Keycaps — sourcing now better substantiated
- Yuzu's current custom-keycap page states custom designs from 10 keys, US$1.10 per unit below 45u, and selectable profile/legends/kit contents. Twenty 1U keys calculate to US$22 before shipping.
- Yuzu FAQ explicitly confirms standard MX cross-mount compatibility and custom minimum 10 keys. KAM is a uniform-height profile; exact custom layout can be designed and photo-approved before dispatch. Shipping page says US$15 to most destinations and Singapore usually under a week after dispatch; exact checkout rate is destination-specific. Production up to 9 working days.
- Yuzu is now the preferred sourcing route for the exact 20 legends (0–9, A–F, R, G, S, X), with KAM retained as the preferred profile. This is not a purchase approval: artwork proof, switch/keycap physical clearance and Singapore checkout price remain pending.

## Enclosure
- Previously verified enclosure project `pd3g6keqbojt7i36j`: PETG manifest tied to active PCB hash, 28/28 CAD geometry findings passed, 12 outputs previously reported. No new regeneration or physical test in this run. Physical fit, print tolerances, heatsink installation, airflow and thermal performance remain unverified; earlier U10 model hotspot 91.8 °C at 50 °C ambient is a simulation risk, not a measurement.
- PETG versus older ASA package remains a user decision; do not print until selected and physically tested.

## GitHub source archive and purchasing consistency
- `hardware/kicad/source/README.md` explicitly marks the multipart XZ KiCad source archive STALE as of 27 Dec 2026 05:20 SGT. Its checksums are for the old archive; the archive must be regenerated from active PCBKit sources before use. No archive was rebuilt this run.
- Workbook copies on `main`: `purchasing/6502_RevP_Order_and_Inventory.xlsx`, `release/01_manufacturing/...` and `release/04_order_pack/...` share Git blob SHA `deb84f7c...`; `release/05_purchasing/...` has a different blob SHA `8882f71c...`. This proves one copy is different, but does not by itself establish which workbook is canonical or whether the contents are equivalent. No binary workbook was overwritten.
- BOM/sourcing records also exist in separate paths with distinct Git blobs: `manufacturing/BOM.csv`, `purchasing/Full_BOM_with_Sourcing.csv`, and release-pack copies. They require content-level reconciliation against the active schematic before any order list is promoted. No BOM/order/inventory data was edited.
- GitHub latest main contains no fresh Gerber release suitable for fabrication sign-off; stale source archive remains a stop condition.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, fabrication submissions or printing. Remaining gates: qualify J1 plated slots; resolve configured KiCad CLI library warnings and obtain full sign-off; close 68 sourcing/library coverage gaps including Y2 MPN; refresh and hash-verify KiCad source archive; reconcile workbook/BOM/order/inventory records; confirm adapter compliance and output quality; approve exact Yuzu proof/fit; select PETG or ASA; perform physical enclosure, thermal and first-article electrical tests.
