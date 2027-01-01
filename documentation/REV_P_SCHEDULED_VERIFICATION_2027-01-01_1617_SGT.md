# Rev P scheduled verification — 1 January 2027, 16:17 SGT

## Active electrical source and release state

Reopened the authoritative Single Board Rev P root before making changes. Active hashes at this run:

- PCB `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `8c6928f9730296edff09d9bcff42d449786ccce0626f69b94a8bd2bb6fe0c8c5`

Fresh native `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: one hard PCB error, J1 `footprint_holes`; zero schematic electrical errors; 41/41 enabled DRC checks evaluated. `pcbkit factory board.kicad_pcb --status --json` reports `state: missing`. VIN_PROTECTED current-dependent track-width evidence remains partial because the design current is unspecified; 68 component-card coverage checks remain unresolved. The legacy `scripts/verify_rev_p.py` still fails against obsolete pin/architecture/outline assertions and is not a valid release gate. No active electrical source was edited.

J1 remains Same Sky PJ-202AH. The PCBKit parts set contains `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, whose manufacturer-layout slot dimensions match the datasheet, but its prior disposable-board trial produced 17 copper, clearance and solder-mask findings. The active local footprint still carries the incorrect PJ-102A-derived oval holes. SnapMagic's current page lists a CAD download, but also explicitly says the symbol/footprint were not created by SnapMagic and cautions users; this is not yet accepted as manufacturer-qualified CAD. Keep J1 unchanged until the source footprint is independently checked against the Same Sky drawing and a temporary-board routing/clearance trial passes.

## Current public sourcing refresh

- **J1:** DigiKey Singapore's current page shows exact PJ-202AH at S$1.18 each ex-VAT, S$1.2862 with displayed VAT, 33,040 shown in stock, and 17-week manufacturer standard lead time. Snapshot only; not a delivery guarantee. The manufacturer datasheet remains rev 1.05 dated 24 July 2025.
- **Keycaps:** Akko's SGD catalogue still marks the Love 21-key set S$11.51 and `instock`, but its individual product page currently shows `Join Waitlist` / `Out of Stock`. It is therefore unavailable/unconfirmed for purchase. The set is blank, and neither the 20-key mapping nor legend solution and installed clearance are approved. Do not select it as final.
- **Adapter:** AMPUL AM4262's live product page currently shows €5.84 ex-VAT (including €0.03 ecotax), in stock, rather than the previously recorded €5.86. It specifies 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug, 1 m cable and IP22; delivery from €3.67 to an address / €2.04 to a pickup point is shown for the displayed destination, not Singapore. Output regulation/ripple, safety evidence for Singapore use and Singapore landed cost remain unqualified. Keep current-limited 8.0 V bench-supply bring-up; do not approve the adapter for normal use yet.

## Enclosure and manufacturing

The separate enclosure PCBKit project remains the PETG variant. Its saved modelled U10 hotspot of 91.8 °C at 50 °C ambient exceeds the stated 85 °C model limit, and its material record conflicts with ASA claims elsewhere. Do not print until material provenance, physical fit and thermal behaviour are reconciled and tested. No current factory package exists for the active PCB.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No PCB, schematic, BOM, procurement addendum, order list, inventory checklist, workbook, Gerber, placement or enclosure geometry was changed. No order, payment, factory submission or print job was made. Full landed project cost below S$250 remains unproven.

## Sources checked 1 January 2027

- Same Sky PJ-202AH datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore PJ-202AH: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- SnapMagic PJ-202AH page (CAD provenance caveat): https://www.snapeda.com/parts/PJ-202AH/Same%20Sky/view-part/
- Akko SGD catalogue: https://en.akkogear.com/store/?wmc-currency=SGD
- Akko Love 21-key product page: https://en.akkogear.com/product/akko-love-keycaps/
- AMPUL AM4262: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
