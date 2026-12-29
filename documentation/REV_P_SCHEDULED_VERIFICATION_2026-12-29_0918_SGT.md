# Rev P scheduled verification — 29 December 2026, 09:18 SGT

## Source state reviewed
- GitHub `main` at start of run: `a07c3745b9dd32cf4d2cc6dfb385abec20116908`; fetched commit and release status before edits.
- PCBKit projects reviewed: Single Board Rev P `pvooy7m2oxmlqdp6v` (active electrical candidate) and enclosure project `pd3g6keqbojt7i36j`. The latter remains asleep/no live editor; its saved status is the prior CAD-only report.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; manufacturing BOM SHA-256: `f8d0e66d0cb0756e3576bbd53c694a72112c502dce67d70d746728b08e410874`. No electrical source or BOM file changed.
- Fresh KiCad 10.0.9 CLI DRC: 0 unconnected pads and 0 footprint errors; 22 local `parts` library configuration warnings. Fresh ERC: 0 errors / 23 local `parts` library configuration warnings. This CLI result does not supersede the PCBKit-specific J1 geometry hard error recorded in the project status: its three PJ-202AH leads exceed the current plated-hole geometry. Resolve J1 and run the complete PCBKit and target-workstation checks before release.
- Existing BOM J1 row remains Same Sky PJ-202AH, JLCPCB C7435395, quantity 1, status PLAN TO BUY / VERIFY. No footprint or pad changes made.
- The project root still has no current .xlsx workbook; GitHub contains `purchasing/6502_RevP_Order_and_Inventory.xlsx` (binary). It was fetched as base64 for identification but not decoded/reconciled in this run. Do not claim workbook synchronization.

## Fresh public sourcing check
- DigiKey Singapore PJ-202AH page lists CP-202AH-ND at S$1.18 ex-VAT (S$1.2862 incl. VAT) and 33,477 displayed stock, with 17-week manufacturer standard lead time. Stock and lead time are live-page indications, not a reservation or delivery promise. The listed mating size is 5.5 mm OD × 2.1 mm ID; actual jack contact ID is 2.0 mm. [DigiKey PJ-202AH](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450)
- Yuzu's current custom-keycap page retains US$1.10/u for sets under 45u, so 20 × 1U is US$22 before shipping/tax. The current page now advertises custom keycaps with no minimum on its homepage; the previously recorded 10-key minimum should not be relied upon as a current constraint. KAM selection, 20 legends, MX stem fit, actual photo approval and physical clearance remain to be completed. [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping)
- Yuzu shipping guide currently says US$15 to most destinations; Singapore usually under a week after dispatch, while production is up to 9 working days. Exact Singapore checkout/import total remains unverified. [Yuzu shipping guide](https://yuzukeycaps.com/guides/orders/shipping)
- No new adapter candidate with adequately documented regulated 8 V, >=1 A, centre-positive output and correct 5.5 × 2.1 mm plug was verified. AMPUL AM4262 remains only a nominal candidate; keep initial bring-up on a current-limited 8.0 V bench supply.

## Enclosure and manufacturing
- Enclosure project saved status remains the previous 28/28 CAD checks, with STEP/GLB/STL/3MF outputs reported present. No new physical fit or thermal test was run. U10 predicted hotspot remains 91.8°C at 50°C ambient against the stated PETG 70°C softening limit. Do not print; thermal mitigation and PETG/ASA decision remain open.
- 69 factory placement previews and H1–H4 mounting-hole BOM classification remain open. Do not treat the KiCad CLI 0 footprint errors as a factory-release sign-off.
- Y2 physical part identity and measured 1 MHz / 5 V TTL output remain unverified.

## Disposition
No schematic, PCB, Gerber, BOM, inventory, workbook or enclosure changes were made. No purchase, payment, supplier contact, factory upload, manufacturing submission or printing. **ENGINEERING CANDIDATE — FABRICATION HOLD.**
