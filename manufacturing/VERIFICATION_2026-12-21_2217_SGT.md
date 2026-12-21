# Rev P scheduled verification — 21 December 2026, 22:17 SGT

## Source and project state
- Reopened GitHub `main`; its verified head at the start of this run was `2051c97fd6855d424e9adf5f895d008b013fa957` (`docs: clean up current Rev P release gate summary`).
- PCBKit project inventory identifies `pvooy7m2oxmlqdp6v` as the active Single Board Rev P source and `pd3g6keqbojt7i36j` as the separate enclosure project. Both were opened/read; their saved source remains authoritative. The active PCBKit root SHA-256 values are schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`, PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, and `DESIGN.md` `b1dad65ec93ebda1180e29e875fc72ab8904b8bb170e8cb9f78ac7b505dbef6a`.
- No schematic, PCB, BOM quantity, order list, inventory ownership, workbook, enclosure geometry or purchase approval was changed.

## Fresh native PCBKit check
Command: `pcbkit check board.kicad_pcb board.kicad_sch --json --all`.
- **3 errors:** two schematic `joined_apart` semantic errors on SW21, and one PCB `footprint_lands` error on SW21.
- **15 warnings:** four PCB-only H1–H4 mounting-hole footprints and eleven redundant/stacked same-net track segments.
- SW21 part-card semantics: pins 1–3 are one internal contact and pins 2–4 the other. The current schematic assigns RESET_N to pins 1/2 and GND to pins 3/4, splitting both internally joined pairs across nets.
- The PCBKit checker flags the custom SW21 footprint because land 3 is under pad 2 and land 2 under pad 3; it recommends the canonical `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural` footprint. The actual switch orientation/continuity is still unverified. **No remapping or footprint replacement was made.** Confirm the switch marking and continuity on a physical B3F-1000 before editing.
- H1–H4 are at the known board-corner mounting locations. They remain mechanical-only PCB features and are not silently added to the electrical BOM.

## Fresh local-only factory export
Command: `pcbkit factory board.kicad_pcb -o audit_20261221_2217/factory --through-hole --json`.
- Exported 12 Gerber/drill/job outputs; 2 copper layers; 1.6 mm board.
- BOM: 112 references / 81 grouped lines.
- Through-hole-inclusive positions: 116 placements (42 rotated/placed using factory footprints; 74 left in KiCad footprint orientation for preview).
- Package is blocked by the SW21 land-mapping error and H1–H4 being present on the PCB but absent from the BOM.
- Factory report marks SW21 as the one placement whose orientation/polarity must be inspected in the factory preview. Stock report: C1371014 listed zero; C1519255 listed three; C6671987 listed zero. The report lists many no-factory-number components, so this remains a bare-board plus manual/separate assembly plan, not turnkey assembly.
- Package was generated only inside PCBKit; no quote, upload or fabrication submission was made.

## Fresh supplier checks
- **SC56-11EWA display:** element14 Singapore lists 430 stock, S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10; the product page confirms red, common-cathode, 0.56-inch, 10-DIP, 15.24 mm row spacing. DigiKey Singapore lists 9,748 stock and S$3.62 ex-GST at qty 1; Mouser Singapore lists 1,220 stock and S$3.45 at qty 1 / S$2.00 at qty 10. These are sourcing alternatives only. Verify actual footprint, decimal-point orientation and polarity against the active board before any BOM substitution.
- **B3F-1000:** element14 Singapore lists S$0.397 ex-GST each at MOQ 10 (880 Singapore stock shown); Mouser lists S$0.462 each / 28,002 stock; DigiKey lists S$0.480 each / 23,859 stock. Keep the current LCSC BOM entry until SW21 physical mapping is verified; no supplier substitution approved.
- **U5 socket:** Rapid's TruConnect 22-1727 remains the drawing-qualified candidate for 24-pin, 15.24 mm row spacing, 2.54 mm pitch and the active 0.80 mm PCB drill. Listing: six stock, order multiples of five, £1.12 each at five or more, £5.60 ex-VAT minimum. Singapore shipping, import/landed cost and actual body clearance remain to be confirmed. Keep as candidate, not approved/purchased.
- **Keycaps:** Ktechs White on Black with Sublegends remains listed at S$35, 143 keys, Cherry profile, PBT dye-sub, in stock; listing does not expose a key-by-key kit diagram proving 20 suitable 1U MX-cross keys. Yuzu custom pricing remains US$1.10 per 1U for sets below 45U (20 keys = US$22); PBS profile adds US$0.10/U if that profile is chosen. Yuzu shipping page says US$15 to most destinations, Singapore usually under a week after dispatch; production takes up to nine working days and custom caps receive photo approval. Indicative total for 20 keys plus typical shipping is US$37 before any local charges. Exact design and final checkout remain unapproved.
- **Power adapter:** fresh searches again found 8 V regulated supplies with 5.5 × 2.1 mm or 5.5 × 2.5 mm plugs, not the required 5.5 × 2.00 mm plug for CUI PJ-102A. These alternatives are rejected. Keep adapter HOLD; use current-limited bench supply for bring-up.

## Enclosure
- Separate enclosure project was re-read. Its saved status still records 28 CAD checks passed and existing STL, 3MF, STEP and GLB outputs. CAD status is not a physical fit/thermal result. Verify physical connector fit, M3 insert installation, heatsink clearance and PETG temperature under load on the first article.

## Disposition
**HOLD — first-prototype candidate only; not production-approved or turnkey-assembly-ready.** Remaining gates include SW21 physical confirmation and correction, H1–H4 manufacturing classification, review of eleven stacked-track warnings, factory preview/polarity inspection, exact adapter, keycap coverage/fit, U5 landed cost/body clearance, manual sourcing of no-code/zero-stock parts, and physical electrical/thermal/mechanical tests.

No orders, payments, external quotes, fabrication submissions or paid printing were made.

## Sources checked 21 December 2026
- element14 SC56-11EWA: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- DigiKey SC56-11EWA: https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728
- Mouser SC56-11EWA: https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- element14 B3F-1000: https://sg.element14.com/aratas/b3f-1000/switch-spno-0-05a-24v-tht-0-98n/dp/176432
- Mouser B3F-1000: https://www.mouser.sg/en/ProductDetail/Omron-Electronics/B3F-1000
- DigiKey B3F-1000: https://www.digikey.sg/en/products/detail/aratas-america-llc/B3F-1000/33150
- Rapid TruConnect 22-1727: https://www.rapidonline.com/truconnect-low-profile-turned-pin-dil-sockets-63764
- Ktechs keycaps: https://ktechs.store/collections/workshopkeycaps/products/white-on-black-with-sublegends-keycaps
- Yuzu custom pricing: https://yuzukeycaps.com/custom-keycaps
- Yuzu shipping: https://yuzukeycaps.com/guides/orders/shipping
- PJ-102A datasheet: https://www.rxelectronics.sg/datasheet/4c/pj-102a.pdf
