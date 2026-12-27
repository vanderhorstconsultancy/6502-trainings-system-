# Rev P scheduled verification — 27 December 2026, 13:17 SGT

## Scope and starting state

Reopened GitHub `main` (starting head `552e71cac87ce40ace0b00556f37e2c82956f594`) and the authoritative PCBKit electrical project `pvooy7m2oxmlqdp6v`. The separate enclosure project is `pd3g6keqbojt7i36j`. No electrical design file was changed.

## Active schematic and PCB

Authoritative source SHA-256:
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh explicit PCBKit check:
- PCB: **1 error**, 0 warnings. The single error is J1 footprint-hole mismatch.
- Schematic: 0 electrical findings.
- Parts-set coverage notices: 68, including Y2 without an exact MPN. These are sourcing/library coverage notices, not electrical errors.

Fresh KiCad CLI 10.0.9:
- DRC: 22 warnings, 0 unconnected pads, 0 footprint errors.
- ERC: 23 warnings, 0 errors.
- All these DRC/ERC warnings concern the project-local `parts` library not being enabled in the CLI's current library configuration. The project root does contain `fp-lib-table`, `sym-lib-table`, `parts.pretty`, `parts.kicad_sym` and `board.kicad_pro`. A temporary isolated HOME/config-table test did not resolve the warnings. No clean configured-library sign-off is claimed.

## J1 mechanical blocker — manufacturer drawing rechecked

The active PCB J1 is Same Sky PJ-202AH at (225.0,175.0) mm, rotation 180°:
- pad 1: VIN_RAW, centre (225.0,175.0), current drill 1.6 × 1.0 mm;
- pad 2: GND, centre (219.0,175.0), current drill 1.6 × 1.0 mm;
- pad 3: unconnected switched contact, centre (222.0,179.7), current drill 1.0 × 1.6 mm.

The official Same Sky datasheet revision dated 24 July 2025, page 2, shows the recommended PCB layout and identifies the actual centre pin as Ø2.0 mm. Distributor mating classification is 5.5 mm OD × 2.1 mm ID. The native drawing should be used for final land/slot qualification; the existing drills do not match the footprint's specified 3.50 × 1.00 mm / 3.00 × 1.00 mm lead slots. PCBKit explicitly recommends `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but prior temporary substitution produced 17 DRC findings including copper-clearance/shorting concerns. **Do not replace the active footprint by name alone.** A proper land redesign/overlay and full DRC are required.

Manufacturer: [PJ-202AH product page](https://www2.sameskydevices.com/product/interconnect/connectors/dc-power-connectors/jacks/pj-202ah) · [official datasheet, page 2](https://www.mouser.com/datasheet/2/1628/pj_202ah-3510324.pdf#page=2).

## Fresh public sourcing — 27 December 2026

### J1 source
- DigiKey Singapore lists exact Same Sky PJ-202AH / CP-202AH-ND at S$1.18 ex-GST (S$1.2862 incl. GST) for quantity 1 and S$1.001 ex-GST at quantity 10. Page snapshot shows 33,477 in stock; manufacturer lead time 17 weeks. Stock/price are live-page snapshots, not reserved. [DigiKey Singapore listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- JLCPCB exact MPN C7435395 lists US$1.306 at quantity 1 and stock 136; its parts-library purchases are for JLCPCB PCBA and cannot be shipped separately. [JLCPCB listing](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395).

### Adapter
AMPUL AM4262 is still a nominal candidate: 8 V DC, 1 A, 8 W, 5.5 × 2.1 mm, inner positive, 100–240 V AC input. Current page lists €5.86 excl. VAT and in-stock status. The page shows delivery estimates from €3.69 to an address for its currently selected destination; **this is not a Singapore landed quote**. The product page does not provide regulation tolerance or ripple/noise data sufficient for engineering qualification. [AMPUL AM4262 listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm). Keep adapter HOLD; use the current-limited 8.0 V bench supply for initial bring-up.

### Keycaps
Yuzu's current custom-keycap page explicitly prices orders under 45u at US$1.10/u. Thus 20 × 1U = **US$22 base**, before shipping. Its shipping page says US$15 to most destinations and calculates exact price at checkout; Singapore is usually under a week after dispatch. Custom sets support per-key legends, colours and profiles, are made to order, and receive photo approval. KAM profile sets are also offered. Exact 20-key configuration, KAM proof, MX stem and enclosure clearance still require approval. [Yuzu custom pricing](https://yuzukeycaps.com/custom-keycaps) · [Yuzu KAM options](https://yuzukeycaps.com/keycap-sets/kam) · [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping).

## Enclosure, manufacturing and purchasing

Enclosure project status remains the previously verified PETG output set with 28/28 CAD geometry checks and active-board manifest match. This is CAD verification only: physical print, keycap fit, connector fit, insert/screw fit and thermal test are still outstanding. PETG versus the older ASA archive remains unresolved. No new enclosure output was generated in this run.

The manufacturing KiCad archive is still marked stale. The purchasing workbook exists in GitHub, but workbook copies and the BOM/order/inventory records have not been fully reconciled in this run. No binary workbook was modified. Y2 remains user-owned in design notes; its physical can marking/output must be verified and it must not be treated as a purchase.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** Main blocker: J1 land/slot geometry and clearance redesign/qualification. Additional gates: configured-library DRC/ERC, Y2 physical verification, stale KiCad archive refresh, workbook/BOM/order/inventory reconciliation, adapter output-quality and Singapore-delivery qualification, keycap proof/clearance approval, and physical enclosure/thermal/electrical first-article tests.

No purchases, payments, supplier contact, factory submissions or printing were made.