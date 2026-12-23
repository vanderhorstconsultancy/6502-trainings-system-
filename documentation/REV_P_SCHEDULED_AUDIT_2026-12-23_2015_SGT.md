# Rev P scheduled engineering audit — 23 December 2026, 20:15 SGT

## Source of truth and repository state

- GitHub branch: `main`.
- Verified current GitHub head before this audit: `3f345f1ee5e69f429ab8e50767b8c5a7473f26e5` (19:18 sourcing/verification documentation refresh).
- Active PCBKit project: `pvooy7m2oxmlqdp6v`.
- Active root hashes:
  - PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
  - Schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
  - Project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

## Fresh targeted native checks

The explicit active root files `board.kicad_sch` and `board.kicad_pcb` were checked, not archived board variants.

- PCBKit root check: 0 errors; four warnings only, H1–H4 are board-only mounting-hole footprints not represented in the schematic.
- KiCad PCB DRC: 22 warnings, all custom `parts` footprint-library configuration warnings; 0 unconnected pads and no copper-clearance violation reported.
- KiCad schematic ERC: 23 warnings, all missing custom footprint-library configuration/link warnings; 0 errors.
- Global and all eight net-class minimum copper clearances remain 0.25 mm.
- SW21 remains a four-pad landing footprint for external reset wiring: pads 1+3 = RESET_N; pads 2+4 = GND. Do not remove the footprint.
- PCBKit electrical-library inventory still reports many MPN/LCSC entries absent from its local parts set. This is not a KiCad ERC error; it is a procurement/library qualification gap.

The full-project check also enumerated archived board variants because the project contains historical evaluation files. Those variants are not the active root and were not used to replace the targeted root-file result.

## Procurement refresh

### Kingbright display

Element14 Singapore's current public listing for exact MPN SC56-11EWA reports 430 in stock, with displayed prices:
- Qty 1+: S$2.650 ex-GST (S$2.8885 incl. GST).
- Qty 10+: S$2.170 ex-GST (S$2.3653 incl. GST).
- Eight at the single-unit tier: S$23.108 incl. GST before delivery.
- Ten at the ten-unit tier: S$23.653 incl. GST before delivery (two spares).

These are public stock/price observations, not reserved stock. DigiKey also lists the exact MPN at S$3.62 before VAT, with a displayed 9,748 in stock. Preserve the exact MPN; do not substitute based only on package resemblance.

Sources:
- https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728

### Keycaps

Yuzu's current custom-keycap page confirms custom profile, colour and legend selection, a minimum of 10 keys, made-to-order dye-sublimation, photo approval before dispatch, and production up to nine working days. Pricing below 45u is US$1.10/u; 20 × 1u = US$22. The current shipping page says US$15 to most destinations and Singapore is usually under a week after dispatch, but the exact Singapore shipping charge is calculated at checkout. Therefore US$37 is a planning subtotal only, not a confirmed delivered quote. KAM remains the preferred profile candidate, pending actual Playground proof and mechanical clearance check.

Sources:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping
- https://yuzukeycaps.com/faq

### Power adapter

No exact off-the-shelf regulated 8 V DC, at least 1 A, centre-positive supply with a 5.5 × 2.00 mm plug was verified in this refresh. Listings with 2.1 mm or 2.5 mm plugs remain rejected for direct connection to the PJ-102A. The PJ-102A datasheet confirms a 2.00 mm centre contact. Continue current-limited 8.0 V bench bring-up; do not approve a mismatched plug or change the jack without a separately verified mechanical/electrical review.

Sources:
- https://www.micro-processor.sg/parts-file/4c-pj-102a.pdf
- https://www.digikey.sg/zh/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425

## Manufacturing and enclosure disposition

- H1–H4 remain the only semantic root warnings, but they block a clean schematic-to-BOM/factory representation until deliberately classified as mechanical-only items.
- Previous factory preview recorded 74 of 116 placement entries requiring visual review. This run did not claim that preview as newly re-reviewed.
- Previous ASA enclosure output has a different board hash from the active root. Do not treat the old 36/36 mechanical checks as validation of the current board. Rebase the enclosure and rerun fit checks before release.
- The custom `parts` library is not enabled in the current KiCad library configuration. Package/enable the project-local symbol and footprint libraries and then rerun DRC/ERC on a clean machine before treating the library warnings as resolved.

## Records and release

No electrical source, PCB, schematic, BOM quantities, supplier order lists, inventory ownership, purchasing workbook, enclosure output, Gerber or drill file was changed in this run. No order, payment, quote upload, fabrication submission or paid print was made.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

Next gates:
1. Classify H1–H4 as mechanical-only and represent them consistently in schematic/BOM/manufacturing outputs.
2. Make the custom KiCad libraries portable and rerun clean-machine DRC/ERC.
3. Visually review the 116-entry placement preview and correct the 74 flagged placements.
4. Rebase ASA enclosure to the active PCB hash and regenerate/recheck case outputs.
5. Complete a physical keycap proof and confirm the Singapore checkout total.
6. Find an exact 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter or retain bench supply for prototype testing.
