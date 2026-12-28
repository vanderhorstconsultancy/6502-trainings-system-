# Rev P scheduled verification — 28 December 2026, 09:15 SGT

## Starting state
- GitHub `main` latest commit before this run: `fb53051192decc02dc5afe39e2ae7f4ff9d3ffdc`.
- Reopened PCBKit active electrical project `pvooy7m2oxmlqdp6v` and read its saved hold status before testing.
- Reopened enclosure project `pd3g6keqbojt7i36j`.
- Active source SHA-256 remains:
  - PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
  - DESIGN: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

## Electrical verification
- Native PCBKit check on active root files: one PCB error, zero PCB warnings. The sole error is J1 PJ-202AH lead fit: pads 1/2 have 1.60 × 1.00 mm holes where the part drawing calls for 3.50 × 1.00 mm and 3.00 × 1.00 mm terminal openings; pad 3 is similarly undersized. Schematic electrical check: zero errors/warnings. Parts-set coverage notices: 68.
- KiCad CLI 10.0.9 DRC: 22 violations, all local project `parts` library-not-enabled warnings; zero unconnected items and zero footprint errors. ERC: 23 warnings, all footprint-library configuration warnings; zero electrical errors.
- `parts.pretty` exists and `fp-lib-table` contains a project-local `parts` entry, but the CLI's active configuration still does not enable it. No clean configured-library DRC/ERC sign-off.
- No footprint substitution or active PCB/schematic edit was made. The earlier reference-footprint scratch trial produced copper, mask and clearance conflicts; J1 still needs a copper-aware redesign and full DRC.

## Fresh public sourcing check
- Yuzu custom keycaps pricing page checked 28 Dec 2026: $1.10 per 1U for sets below 45U, so 20 × 1U arithmetic is US$22 before shipping/tax/import. Current homepage says custom keycaps have no minimums. Current FAQ now describes custom pricing per total unit count and gives a standard 65% example of about US$64; it does not substantiate the previously recorded 10-key minimum. The older FAQ interpretation is therefore removed from the procurement record. The 20-key design still requires a configured-cart total, final 20-legend artwork, KAM/MX fit confirmation and photo proof before approval. Official pages: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/faq.
- Same Sky PJ-202AH / DigiKey Singapore page still shows CP-202AH-ND, S$1.18 ex-VAT / S$1.2862 incl. VAT at qty 1, 33,477 stock snapshot and 17-week standard lead time. It is sourcing evidence only; the active footprint is not mechanically qualified. https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262 page checked 28 Dec 2026: €5.86 excl. VAT, listed in stock, 8 V DC / 1 A, 100–240 V AC input, 5.5 × 2.1 mm, centre-positive, 1 m cable, IP22 and 24-month warranty. The listing does not establish output tolerance, ripple/noise or Singapore delivery/landed cost. Keep as nominal candidate only; use a current-limited 8.0 V bench supply for initial bring-up. https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

## Enclosure and manufacturing
- Dated `enclosure/out_active_20261227` remains the only current-board enclosure output set; previous manifest references the active PCB hash and its report records 28 CAD checks passed. The default `enclosure/out` is stale. This is CAD verification, not physical qualification.
- Prior U10 thermal model hotspot is 91.8 °C at 50 °C ambient, above the stated PETG 70 °C softening limit. Physical fit/thermal tests and PETG-versus-ASA decision remain open.
- Workbook copies remain split across different hashes; canonical workbook and cell-level BOM/order/inventory reconciliation remain unresolved. 69 factory placement previews, Y2 physical marking/1 MHz output verification, stale KiCad archive and adapter qualification remain open.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, workbook, BOM quantities, Gerbers or manufacturing outputs changed. No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.
