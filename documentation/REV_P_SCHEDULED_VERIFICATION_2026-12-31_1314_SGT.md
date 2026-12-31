# Rev P scheduled verification — 31 December 2026, 13:14 SGT

## Source review and native checks

Reviewed the latest GitHub main history (head `52d7f273091571968ee949a83d023791eacdbdb9`), README and the prior J1 trial report. Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`.

Active Single Board Rev P source SHA-256:
- PCB `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `425969c1d9a5014a9f92b7d746fd41e584aaccde33dc4873c341b87de1229d9b`

Fresh native command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.
- PCB: 1 hard error, 0 warnings. The single error is J1 `footprint_holes`.
- Schematic: 0 electrical errors, 0 warnings.
- The J1 checker finding says the existing slots are 1.60 × 1.00 mm (pads 1/2) and 1.60 × 1.00 mm effectively for pad 3 after rotation, while the component card requires 3.50 × 1.00 mm for lead 1 and 3.00 × 1.00 mm for leads 2/3.
- The previous isolated slot-enlargement trial remains rejected: it introduced five J1 copper/zone clearance errors and a silkscreen/mask collision. No active board edit was made.
- Existing recorded evidence gaps remain: 68 PCB component/proximity checks, 74 schematic pinout evidence items and 14 supply-rating items. VIN_PROTECTED current-dependent track-width qualification remains partial because no continuous design current is declared.
- KiCad CLI library-configuration warnings are not treated as resolved target-workstation DRC/ERC sign-off.

## Manufacturer CAD availability

The current Same Sky PJ-202AH datasheet (rev 1.05, 24 July 2025) confirms the manufacturer-recommended PCB layout and a PCB-footprint resource link. The linked Same Sky footprint page routes its download through a CAPTCHA-protected SamacSys flow. SnapMagic/SnapEDA exposes a PJ-202AH CAD listing but explicitly says the footprint was not created by SnapMagic; no downloaded, source-verified KiCad footprint was obtained in this run. Therefore the canonical footprint recommendation cannot yet be adopted as a verified replacement.

Sources:
- https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- https://www.sameskydevices.com/product/resource/pcbfootprint/pj-202ah
- https://www.snapeda.com/parts/PJ-202AH/Same%20Sky/view-part/

## Adapter requirement conflict identified

The active `DESIGN.md` says the preferred regulated external input is 9 V. AMPUL AM4262 is listed as 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm, €5.86 ex-VAT and in stock. Its plug is dimensionally compatible with PJ-202AH, but the 8 V nominal output is not yet shown to meet the design's 9 V preferred input and L7805 headroom under worst-case load, cable drop and adapter tolerance. Keep AM4262 as a candidate only; do not mark it final. Continue initial bring-up with a current-limited, measured bench supply. Required adapter acceptance includes output tolerance, loaded ripple/regulation, safety documentation and Singapore landed cost.

- AMPUL listing: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

## Fresh supplier snapshot

- Same Sky PJ-202AH, DigiKey Singapore: S$1.18 ex-GST / S$1.2862 including displayed GST at quantity one; 33,477 listed in stock; 17-week standard manufacturer lead time. This is a listing snapshot, not reserved stock or a delivery promise. https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- Yuzu custom keycaps: official current tier US$1.10 per 1u for sets below 45u, so 20 × 1u is US$22 base. Custom sets have a 10-key minimum, are made to order within up to nine working days, and receive photo approval before dispatch. The exact 20 legends, KAM profile, installed MX/plate/case clearance and Singapore checkout/shipping/import total remain unapproved. https://yuzukeycaps.com/custom-keycaps · https://yuzukeycaps.com/faq · https://yuzukeycaps.com/guides/orders

## Enclosure and purchasing

The enclosure project's saved status still records the exact active PCB/program provenance match and 28/28 CAD geometry checks. It does not record a schematic hash. Geometry checks are not physical fit validation. Its thermal model remains a hold: U10 board hotspot 91.8 °C at 50 °C ambient versus an 85 °C model limit; heatsink envelope 90 °C; PETG base 63 °C versus a 70 °C reference. Physical thermal testing and material decision are required before printing.

The canonical BOM, order lists, inventory checklist and seven-sheet workbook were not modified. No purchasing quantity or supplier ownership was guessed. The generator remains known stale in J1 and SW21 metadata; do not regenerate canonical purchasing files from it until reconciled.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next actions:
1. Obtain a source-verified manufacturer/CAD footprint or physical sample for PJ-202AH; perform pad, slot, copper, mask, silkscreen and assembly-envelope checks in an isolated copy before changing the active board.
2. Reconcile adapter nominal voltage with the 9 V preferred input and regulator headroom; qualify output under load and Singapore delivery.
3. Declare the continuous VIN_PROTECTED current requirement and complete track/thermal qualification.
4. Close component evidence gaps and reconcile the generator before BOM/workbook changes.
5. Physically qualify enclosure fit and thermal behaviour; finish keycap artwork and fit proof.

No schematic, PCB, BOM, order list, inventory checklist, workbook, Gerber, enclosure geometry or manufacturing output was changed. No purchase, payment, supplier contact, factory submission or print job was made.
