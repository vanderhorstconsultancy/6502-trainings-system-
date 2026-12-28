# Rev P scheduled verification — 29 December 2026, 02:13 SGT

## Source and native checks

Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; read the saved project statuses first.

- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Active DESIGN SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- Native `pcbkit check board.kicad_pcb board.kicad_sch`: one PCB error, zero PCB warnings; sole error is J1 PJ-202AH lead-hole geometry. Schematic: zero electrical errors and zero warnings. The check also reports 68 parts-set coverage notices; these are uncatalogued MPNs, not proof of unavailability.

No active electrical source was modified. Existing scratch footprint substitution is not safe: previous local DRC found copper/mask/clearance conflicts.

## Purchasing workbook

The canonical PCBKit workbook `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx` was successfully opened with openpyxl 3.1.5. SHA-256 `8b367f91e59845bce6c41812daa0b1061245239ce1bf7550fe1542450e0fa2aa`. Seven sheets opened; Current PCB BOM has 113 rows, Inventory Check 128 rows, Mouser Search 55 rows, Other Suppliers 17 rows and Assembly Socket BOM 9 rows. The workbook's keycap and adapter notes remain explicitly provisional. No workbook quantities or ownership fields were changed.

The PCBKit-local procurement addendum was found stale relative to GitHub main and is being brought into line with the refreshed record below; the canonical workbook itself remains unchanged.

## New J1 factory-sourcing evidence

JLCPCB's public part page lists exact manufacturer MPN Same Sky PJ-202AH as part C7435395, plugin package, wave-soldering, 136 listed in stock, available order quantity 107, minimum 1, price US$1.3060 at quantity 1 and US$1.0780 at quantity 10. This is a useful PCBA sourcing route, not a separately shippable component: JLCPCB says parts purchased into its parts library are for future PCBA orders only. The same page lists the part as extended. Source: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395

DigiKey Singapore's PJ-202AH listing was refreshed: S$1.18 ex-GST at quantity 1, S$1.001 at quantity 10, displayed stock 33,259, and 17-week manufacturer standard lead time. The manufacturer's actual centre pin is 2.0 mm; mating plug standard is 5.5 x 2.1 mm. JLCPCB and DigiKey are sourcing evidence only. The active PCB's plated-slot geometry remains unqualified and J1 remains a hard native error. Sources: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450 and https://www.sameskydevices.com/product/resource/pj-202ah.pdf

## Adapter and keycaps

AMPUL AM4262 remains a nominal candidate: 8 V DC, 1 A, centre-positive, 5.5 x 2.1 mm, €5.86 excl. VAT and listed in stock. The page does not establish adequate ripple/regulation evidence or Singapore landed cost. Do not treat it as qualified. Use a current-limited 8.0 V bench supply for first bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

Yuzu custom KAM remains the preferred provisional cap route. Official pricing is US$1.10 per 1U below 45U, so 20 keys calculate to US$22; shipping is US$15 to most destinations but exact Singapore checkout and import charges are not established. Homepage says no minimum; FAQ says custom sets from 10 keys. The 20-key requirement qualifies either way. Production up to nine working days and photo approval apply. Exact 20 legends, final proof and physical installed fit remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/keycap-profiles/kam ; https://yuzukeycaps.com/guides/orders/shipping

## Enclosure and manufacturing

The dated enclosure output `enclosure/out_active_20261227` was rechecked. Its manifest is for PETG; base is 245.8 x 205.8 x 14.1 mm and top 249.4 x 209.4 x 40.0 mm. STEP, GLB, STL and 3MF outputs are present. The report is `ok: true` with 28 passed findings, including display sight lines, ZIF access and 18 mm 1U keycap envelope with 1 mm clearance. These are CAD checks, not physical validation. U10 model hotspot remains 91.8 °C at 50 °C ambient against stated PETG softening limit 70 °C. Do not print until thermal mitigation and PETG/ASA choice are resolved.

The earlier through-hole factory preflight remains blocked by J1 and has 69 placements needing manual preview. No manufacturing upload or order was made.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchase, payment, supplier contact, factory upload, manufacturing submission or printing. Remaining gates: J1 copper/slot redesign and clean DRC; configured-library KiCad DRC/ERC sign-off; Y2 physical marking/pinout/1 MHz test; adapter electrical qualification; final keycap proof/fit; 69 placement previews; enclosure thermal and physical testing; final workbook/order/inventory reconciliation.
