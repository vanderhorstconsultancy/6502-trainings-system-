# Rev P scheduled verification — 27 December 2026, 21:13 SGT

## Starting state reviewed

- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest commit observed before this report: `e285555ef10471f7671bbaf496d04b57d594e6e9`.
- Active electrical PCBKit project: `pvooy7m2oxmlqdp6v`; saved project goal and waiting status read.
- Enclosure project: `pd3g6keqbojt7i36j` remains the separately tracked PETG enclosure project.
- No active PCB, schematic, BOM quantity, workbook, or manufacturing output was changed.

## Active source hashes and native check

Fresh SHA-256:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh `pcbkit check board.kicad_pcb board.kicad_sch --json --all` exited 1 and reported one PCB error and zero warnings. The known sole PCB error remains J1 PJ-202AH plated-hole/lead fit. The schematic check reports zero electrical errors and zero warnings. The 68 parts-set coverage notices remain procurement/library coverage notices, not 68 PCB DRC failures.

## J1 current board geometry

KiCad inspection confirms J1 remains `BarrelJack_Pin2mm_PJ-202AH`, at (225.0, 175.0) mm, rotation 180°. Current pad centres/nets:
- Pad 1 VIN_RAW: (225.0, 175.0) mm; copper 2.6 × 2.0 mm; drill 1.6 × 1.0 mm.
- Pad 2 GND: (219.0, 175.0) mm; copper 2.6 × 2.0 mm; drill 1.6 × 1.0 mm.
- Pad 3 NC: (222.0, 179.7) mm; copper 2.0 × 2.6 mm; drill 1.0 × 1.6 mm.

The B.Cu VIN_RAW track immediately leaving pad 1 runs from (225.0,175.0) to (222.801,177.199) mm at 0.8 mm width. This is a concrete local routing feature to address in a controlled scratch redesign; it is not evidence that a safe reroute has been completed.

## Fresh public manufacturer / sourcing check

- Same Sky's official PJ-202AH datasheet revision 1.05 is dated 24 July 2025. It specifies a 2.0 mm centre pin, 5.0 A rating and right-angle THT construction. The official mechanical drawing includes the recommended PCB layout and terminal pattern: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- JLCPCB's current surfaced listing identifies the exact Same Sky PJ-202AH as part C7435395, plugin/wave-soldering, with a page snapshot of 136 in stock, 107 available to order, and US$1.3060 at quantity 1 (US$1.0780 at 10). JLCPCB states parts bought into its parts library are for PCBA orders and cannot be shipped separately. This is a potential PCBA sourcing route only, not a substitute for standalone connector procurement: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- DigiKey Singapore's exact MPN listing remains CP-202AH-ND, with a displayed standard manufacturer lead time of 17 weeks; the listing should be rechecked at checkout for current stock and price: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450

The JLCPCB listing is a new useful sourcing route, but it does not clear the footprint blocker. Its factory preview, actual PCBA eligibility, wave-solder handling, and exact order quantity still need review if that route is considered.

## Other release checks

The GitHub procurement addendum was fetched from `main`. It already records:
- AMPUL AM4262 as an unqualified nominal adapter candidate, not a qualified power supply;
- Yuzu custom keycaps as requiring an exact 20 × 1U quote, KAM/MX-stem/legend proof and Singapore delivery confirmation;
- existing MPN distributor routes for R3 and DS1–DS8, separate from JLCPCB zero-stock flags.

No new adapter or exact 20-key keycap price was sufficiently verified in this run to alter those rows. The prior PETG enclosure report remains 28/28 CAD checks, but physical fit and thermal qualification are outstanding; the earlier modelled U10 hotspot of 91.8 °C at 50 °C ambient remains a serious risk relative to the stated PETG softening limit of 70 °C. The older ASA archive is a separate release and is not assumed equivalent.

The purchasing workbook exists in GitHub, but workbook/BOM/order-list/inventory reconciliation was not completed in this run. The stale KiCad archive, 69 placement previews, Y2 physical identity/output check, adapter qualification, exact keycap proof, physical enclosure validation and configured-library KiCad DRC/ERC sign-off remain open.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** The J1 source remains unchanged. No scratch footprint was promoted. No Gerbers were released, no orders/payments/supplier contact/factory submission/printing occurred, and no external irreversible action was taken.
