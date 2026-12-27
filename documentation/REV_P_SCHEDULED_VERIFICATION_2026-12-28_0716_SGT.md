# Rev P scheduled verification — 28 December 2026, 07:16 SGT

## Starting state
- GitHub `main` latest commit observed before this audit: `4800f0d9279ef901238e6f03181e9b40fd2bf435`.
- Reopened PCBKit active electrical project `pvooy7m2oxmlqdp6v`; read its saved status and current root files before testing.
- Active source SHA-256:
  - `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
  - `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

## Electrical checks
- Native PCBKit check: one PCB error, zero PCB warnings. The only error is J1 PJ-202AH plated-hole geometry: pads 1/2/3 are too small for the manufacturer's specified lead envelope. Schematic electrical check: zero errors and zero warnings. Parts-set coverage notices: 68.
- KiCad CLI 10.0.9 re-run with the standard footprint directory explicitly set. DRC still reports 22 warnings that project library `parts` is not enabled in the active configuration; zero unconnected pads and zero footprint errors. ERC reports 23 footprint-library configuration warnings and zero errors.
- A temporary user-configuration test with a one-entry `fp-lib-table` did not remove these warnings. No configuration or source file was changed. Do not describe this as a clean configured-library sign-off.
- No J1 footprint substitution or active-board edit was made. The previous scratch replacement has known copper/mask/clearance conflicts and remains unsuitable without a copper-aware redesign.

## Current public procurement refresh
- Same Sky PJ-202AH / DigiKey Singapore: listing identifies CP-202AH-ND, 5.5 × 2.1 mm mating jack, kinked through-hole pins, 17-week standard lead time; displayed stock 33,477; S$1.18 ex-VAT at quantity 1 and S$1.2862 incl. VAT. Stock and pricing are unreserved snapshots. [DigiKey listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- AMPUL AM4262: product page displays €5.86 excl. VAT and in-stock status; nominal 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm, 100–240 V AC input, IP22. The listing does not provide adequate regulation/ripple/noise evidence or Singapore landed cost. Keep as candidate only; use a current-limited 8.0 V bench supply for first bring-up. [AMPUL listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- Yuzu custom keycaps: current dedicated pricing page states US$1.10 per 1U below 45U; 20 × 1U therefore has a US$22 base calculation before shipping/tax/import. KAM profile and custom artwork are available; custom process includes a photo for approval and production up to nine working days. FAQ states custom orders from 10 keys; 20 meets this. [Custom pricing/designer](https://yuzukeycaps.com/custom-keycaps), [FAQ](https://yuzukeycaps.com/faq). Exact configured-cart total, final legends, proof and installed clearance remain pending.
- These are public listing snapshots, not reserved stock, quotes or purchasing approval.

## Enclosure and release
- Prior PCBKit enclosure status remains the dated `out_active_20261227` set only: its manifest matches the active PCB hash and CAD report is 28/28 passed. The default `out/` is stale. Physical fit/thermal qualification remains open; previous U10 model hotspot 91.8 °C at 50 °C ambient is above the stated PETG 70 °C softening limit. Do not print until thermal/material decision and physical tests.
- Workbook copies remain split across different hashes; canonical workbook and cell-level BOM/order/inventory reconciliation remain unresolved. No workbook was edited.
- Y2 exact physical marking/output, 69 factory placement previews, stale KiCad manufacturing archive, J1 redesign, configured-library DRC/ERC and physical enclosure testing remain open.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No active electrical source, workbook, BOM quantities, Gerbers or manufacturing outputs were changed. No purchases, payments, supplier contact, factory upload, manufacturing submission or printing occurred.
