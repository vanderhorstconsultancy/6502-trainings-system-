# Rev P scheduled engineering and procurement audit — 24 December 2026, 07:16 SGT

**Disposition: HOLD — first-prototype engineering candidate only.** This run re-opened the authoritative PCBKit project `pvooy7m2oxmlqdp6v`, read the project status and root files, re-ran the native checker and KiCad 10.0.9 DRC/ERC, and generated a local review-only factory package. No manufacturer upload, order, payment, or fabrication submission was made.

## Active source identity
- PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Root files: `board.kicad_sch`, `board.kicad_pcb`, `board.kicad_pro`.
- SHA-256 schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- SHA-256 PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- SHA-256 project: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.

## Native and KiCad checks
- `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four are intentional PCB-only mounting-hole footprints H1–H4 absent from the schematic. The checker also reports a parts-set coverage gap for many MPNs; this is not an electrical error, but it prevents claiming a fully qualified parts/assembly library.
- KiCad CLI 10.0.9 DRC: **22 warnings**, all custom `parts` footprint library not enabled in the current configuration; **0 unconnected pads and 0 footprint errors**. No reported clearance violation.
- KiCad CLI ERC: **23 warnings**, all custom footprint-library configuration/link warnings; **0 errors**.
- SW21 direct PCB pad-net inspection: pad 1 = RESET_N, pad 2 = GND, pad 3 = RESET_N, pad 4 = GND. Four-pad footprint preserved for the external wired momentary switch.
- Project clearance remains 0.25 mm as previously recorded. A clean-workstation KiCad library test is still outstanding.

## Fresh local manufacturing package
Two local-only packages were generated from the active board (no `--quote`, no upload):
- Default package: `build/factory/revP_20261224_0716/`.
- Through-hole-inclusive review package: `build/factory/revP_20261224_0716_tht/`.
- Both contain 12 Gerber/drill/job files, 2-layer, 1.6 mm board. The THT-inclusive Gerber ZIP SHA-256 is `eefc22efe4f9b8aa71bfee44b643a85e429acb0eb59f599e9861e42bfd33a0d8`.
- Generated BOM: **112 references in 81 groups**.
- Default placement output: **0 placements** because this board's fitted parts are through-hole and the default export omits them.
- THT-inclusive placement output: **116 placements**. PCBKit reports 42 turned to factory footprints and 74 left at their board footprint orientation/position for visual review. This clarifies that the earlier “74 of 116” figure is not 74 absent placements; it is the set not transformed to a factory footprint.
- Package remains blocked: H1–H4 are on the board but absent from BOM; 46/112 BOM references lack factory numbers; R3 (C1371014) and all eight DS1–DS8 (C6671987) show zero stock in the factory's parts check; SW21 is flagged for orientation/pin-1 confirmation in the factory preview. No factory preview has been approved.
- These are review artifacts only. The existing source BOM/order/inventory/workbook files were not overwritten because the mechanical-hole representation and component sourcing remain unresolved.

## Public sourcing checked 24 December 2026
- Exact display MPN Kingbright SC56-11EWA remains a distributor-sourced candidate, not a JLCPCB factory-stock claim. [element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441) currently displays 430 in stock, 9-week manufacturer lead time, S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10 (S$2.8885 and S$2.3653 incl. GST respectively). Eight at the single-unit tier is S$23.108 incl. GST before delivery; a 10-piece order at the 10+ tier is S$23.653 incl. GST before delivery.
- [DigiKey Singapore](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728) lists 9,748 in stock, S$3.62 ex-VAT at qty 1 and 8-week standard lead time. [Mouser Singapore](https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA) lists 1,220 in stock and S$3.45 at qty 1. Stock and prices are public snapshots, not reservations.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) currently prices below 45u at US$1.10/u; 20 × 1U = US$22 base. [Shipping guide](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations and Singapore usually under a week after dispatch, but exact Singapore checkout charges are calculated at checkout. Custom order photo proof is available before dispatch. KAM remains preferred, but profile, exact 20 legends, MX stem fit and installed clearance still need proof/physical qualification. Do not treat the earlier US$37 delivered estimate as confirmed.
- No exact regulated 8 V DC, >=1 A, centre-positive 5.5 mm OD × 2.00 mm ID adapter was verified. 2.1 mm and 2.5 mm plugs remain rejected for the PJ-102A. Use current-limited bench supply for initial bring-up.

## Document-control and release gates
- Current PCBKit root contains `manufacturing/BOM.csv`, `BOM_NOTES.md`, `PICKPLACE_ALL_FRONT.csv`, `PICKPLACE_SMD_FRONT.csv`, and `PROCUREMENT_ADDENDUM.csv`; no current root purchasing workbook or inventory checklist was found. The only workbook remains under `old-disk-2026-12-19`, so it is not safe to promote it without reconciliation.
- The enclosure project remains a separate stale source with board hash mismatch; its existing STEP/STL must not be treated as current outputs. Fresh CAD rebuild still requires restoring the OCP/CadQuery environment and rebasing the case to the active board.
- Next gates: classify H1–H4 in an explicit mechanical hardware schedule; reconcile source-derived BOM and purchasing records; review all 116 THT positions with special attention to SW21 orientation; resolve factory-stock or manual-sourcing plan for DS1–DS8 and R3; establish portable custom KiCad libraries; rebuild and validate the enclosure; confirm exact adapter and keycap proof/fit; perform first-article electrical, thermal and mechanical tests.
- **No electrical source, BOM quantities, purchasing workbook, inventory checklist, or enclosure source was changed. No order, payment, external quote upload, or manufacturing submission.**
