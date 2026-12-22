# Rev P scheduled engineering check — 23 December 2026, 04:18 SGT

**Disposition: FABRICATION HOLD — first-prototype candidate only.** No order, payment, fabrication submission, or irreversible action was made.

## Source baseline and live project
- Reopened GitHub repository `vanderhorstconsultancy/6502-trainings-system-`, branch `main`. Latest branch commit at start of this run: `38dc970d3b85d7e87aac1ba654e68fef4f0555eb` (22 Dec 2026 16:12:44 UTC).
- Reopened the authoritative PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`.
- Active source hashes: `board.kicad_sch` = `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; `board.kicad_pcb` = `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `DESIGN.md` = `b58ec5da7f540442ed874d8d54bdb53f0b217737f22ba295dddd117b7ed9244d`.
- Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all` on 23 Dec 04:18 SGT: 3 errors and 15 warnings. One PCB error is SW21 footprint-land mismatch; the 15 warnings are four intentional board-only H1–H4 mounting-hole footprints plus eleven stacked-track findings. The check exits 1 as expected for the unresolved error.
- No schematic or PCB edits were made. Existing KiCad CLI reports of zero electrical ERC/DRC errors do not override the PCBKit semantic SW21 error.

## SW21 datasheet clarification
- Fresh official OMRON B3F datasheet lookup confirms the terminal numbering convention for B3F-1000: in the specified bottom view, terminal 1 is lower-right, 3 upper-right, 2 lower-left and 4 upper-left; the internal switch contacts are the two side pairs (1+3 and 2+4).
- Official datasheet: https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf (see page 4).
- This supports the component-set pair grouping, but does not establish the physical rotation of the actual switch fitted to the user's board. Therefore the prior hold remains: visually/physically confirm the logo and pin-1 orientation before coordinating symbol, schematic net mapping, footprint pad numbering and copper changes. Do not change the source based on an assumed orientation.

## Fresh public sourcing snapshot
- Kingbright SC56-11EWA: element14 Singapore lists 430 in stock; S$2.650 ex-GST / S$2.8885 incl-GST at quantity one. Eight at that tier = S$23.108 incl-GST before delivery. The listing confirms red, common-cathode, 14.22 mm digit, through-hole display. https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- Same display: DigiKey Singapore lists 9,748 in stock at S$3.620 ex-GST each; Mouser Singapore lists 1,220 at S$3.45 each. These are external distributor stock snapshots, not factory assembly availability.
- Yageo MFR-25FTE52-63K4 (R3): DigiKey Singapore lists 1,010 in stock at S$0.140 ex-GST / S$0.1526 incl-GST at quantity one; published standard manufacturer lead time 18 weeks. https://www.digikey.sg/en/products/detail/yageo/MFR-25FTE52-63K4/9140339
- Yuzu custom keycaps: official custom page confirms US$1.10/u for sets below 45u, up to 9 working days production, custom photo approval before shipping. 20 x 1U remains US$22 indicative. Shipping page says US$15 to most destinations; exact amount calculated at checkout, and Singapore is usually under a week after dispatch. KAM remains the preferred uniform profile, but artwork/profile proof and installed clearance remain unapproved. https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping
- Adapter remains unqualified: regulated 8 V DC preferred, >=1 A, centre-positive, exact 5.5 mm OD x 2.00 mm ID for CUI PJ-102A. Do not use 2.1 mm or 2.5 mm substitutes. Continue current-limited 8.0 V bench-supply bring-up.

## Manufacturing and enclosure
- Prior factory logs still show SW21 orientation review and H1–H4 absent from the BOM as blockers. 46/112 components lack factory codes; this is not a turnkey assembly package. No factory quote or submission was made.
- Keep the GitHub ASA enclosure package distinct from the separate PCBKit PETG enclosure project. The PETG project's 28-check report and 91.8 °C modelled U10 hotspot do not validate the ASA case. The GitHub ASA CAD report's 36 checks are CAD checks, not physical print/fit/thermal validation.
- The purchasing workbook copies remain a separate binary reconciliation task; no workbook was changed in this run. Procurement CSV records already contain the same display and resistor MPN sourcing; no procurement file update was needed.

## Required next gates
1. Confirm physical SW21 logo/pin orientation and continuity; then correct symbol, net mapping, footprint pads and copper together.
2. Decide and document H1–H4 as mechanical-only BOM exceptions or add them to the schematic/BOM policy.
3. Review all eleven stacked-track findings and factory orientation/placement preview.
4. Reconcile the ASA case against the active PCB and physically verify fit, insert retention and heatsink clearance.
5. Approve final 20-key KAM artwork/profile and actual clearance.
6. Qualify an exact adapter or continue bench-supply-only bring-up.
7. Refresh and validate all workbook copies against the procurement CSV and inventory/order lists.

**No electrical source, BOM quantity, purchase order, or manufacturing output was changed in this run.**
