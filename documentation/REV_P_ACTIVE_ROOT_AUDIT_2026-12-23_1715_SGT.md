# Rev P active-root and sourcing audit — 23 December 2026, 17:15 SGT

## Source and authority
Reviewed GitHub `main` (HEAD `f622a0711e985432ccdf290b3069db594accfee1`) and active PCBKit project `pvooy7m2oxmlqdp6v`. The active PCBKit root files remain the engineering source. GitHub's compressed KiCad archive and old manufacturing ZIP have not been rebuilt from these files.

Active PCBKit source SHA-256:
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

## Active schematic and PCB checks
Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` on only the active root files, plus KiCad 10 PCB DRC and schematic ERC.

| Check | Result |
|---|---:|
| PCBKit semantic errors | 0 |
| PCBKit PCB warnings | 4 |
| PCBKit schematic errors/warnings | 0 / 0 |
| KiCad DRC copper-clearance violations | 0 |
| KiCad DRC unconnected pads | 0 |
| KiCad DRC footprint errors | 0 |
| KiCad DRC warnings | 22 |
| KiCad ERC errors | 0 |
| KiCad ERC warnings | 23 |

The 22 DRC and 23 ERC warnings are custom `parts` footprint/symbol library configuration-link warnings in this command-line environment. The library tables need to be made portable and checks rerun. PCBKit's four warnings are the intentional board-only mounting-hole footprints H1–H4. The global minimum clearance and all eight net classes (Default, AddressBus, Bus, Clock, Control, DataBus, Power and PowerRail) are each 0.25 mm.

### SW21 — retained for external wired reset
The existing four-pad SW21 footprint is retained. Direct inspection of the active board confirms:
- Pad 1 = RESET_N
- Pad 3 = RESET_N
- Pad 2 = GND
- Pad 4 = GND

This matches the Omron B3F-1000 internal contact pairs 1+3 and 2+4. The external momentary switch is to be wired between one RESET_N pad (1 or 3) and one GND pad (2 or 4). The two pads in each group are internally common. No footprint removal is required.

## Local factory package audit (no external upload)
Generated a local package from the active root board. It contains 12 Gerber/drill/job outputs, a Gerber ZIP, a 112-reference / 81-kind BOM and 116 placement rows. The package is held against the board by PCBKit.

It remains blocked because H1–H4 are present on the board but absent from the schematic/BOM. The placement file has 74 placements that need visual review in the factory preview; 42 are auto-oriented using factory footprints. SW21's pin-1 orientation still needs visual confirmation if the footprint is assembled; for the user's external wired switch, the board's four pads are the intended solder landing points. Multiple parts have no factory number and are therefore not turnkey-assembly candidates. The factory output also reports zero stock for R3's LCSC C1371014 and the SC56-11EWA display code C6671987 at the time of this local snapshot. This is a local package audit only: no JLCPCB upload, quote or order was submitted.

## Enclosure
GitHub's ASA enclosure report records 36 checks passed and zero failed, with two closed solids, printer-bed fit, 18 mm 1U keycap envelopes, ZIF/display/connector access, and four M3 insert/screw positions. However, its recorded board source hash is `aabbb9731f09f333112d3d6bbeb38aaf2ebc8dd52990d4973101e5c5166cdd76`, which does not match the current active PCB hash above. Treat the ASA report as a previous geometry result, not a fresh verification of the current PCB. The separate PCBKit enclosure project remains the older PETG artefact; it must not be confused with the GitHub ASA files. Rebase and rerun the ASA enclosure against the current active board before using its outputs.

## Accessory sourcing — public listings checked 23 Dec 2026
### Keycaps
Yuzu's current custom page lists US$1.10 per 1U below 45U; 20 custom 1U caps therefore have a US$22 base price. Its shipping page states US$15 to most destinations and says Singapore is usually under a week after dispatch; exact shipping is calculated at checkout and import charges may apply. Production is up to 9 working days and the custom set receives a photo approval before dispatch. Yuzu's FAQ states custom sets start at 10 keys. Sources:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping
- https://yuzukeycaps.com/faq

**Recommendation, not purchase approval:** use a custom uniform-height KAM profile for the 4×5 orthogonal keypad, with exactly 20 1U MX-cross-stem caps and legends `0–9, A–F, R, G, S, X`. Indicative cost is US$22 plus approximately US$15 shipping, before checkout-specific charges. Obtain the exact 20-key artwork proof and verify physical clearance before approving the photo. Do not substitute a generic full-size set unless its complete 1U legend inventory is confirmed.

Local alternatives checked: ktechs has a S$35 143-key Cherry-profile PBT set; MechPulse lists a 136-key set at S$46.90. Neither listing proves the exact 20 required legends and layout. They are not approved alternatives.

### Power adapter
No exact adapter was found for the J1 requirement: regulated 8 V DC preferred, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID plug.
- AMPUL AM4262 is 8 V / 1 A centre-positive, €5.85, but uses a 5.5 × 2.1 mm plug and is rejected.
- Robot R Us Singapore lists 9 V / 1 A at S$9.80, centre-positive 5.5 × 2.1 mm, and is rejected for plug mismatch and the 9 V fallback thermal concern.
- SoundTeoh SPS-EU8 is S$20.40 and regulated, but its selectable voltages omit 8 V and the listing does not establish exact tip dimensions/polarity.

Sources:
- https://ampul.eu/en/adapter-power-supply/3857-power-supply-socket-8v-1a-55x21mm
- https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector
- https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1

**Disposition:** adapter remains unqualified. Use the current-limited 8.0 V bench supply for first bring-up; do not force a 2.1 mm plug into the 2.0 mm PJ-102A centre pin.

## Procurement record consistency
The existing BOM, supplier order lists, inventory checklist and workbook were not changed because no new adapter SKU or complete exact-legend keycap quote is approved, and the 74 placement-review items and four mounting-hole BOM exceptions remain open. Do not treat the local factory output as turnkey assembly: many parts lack LCSC/JLCPCB codes, and some current stock is zero. Existing price snapshots are historical, not checkout quotes.

## Release disposition
**HOLD — engineering candidate for first prototype only; not approved for fabrication or production.**

Next gates:
1. Add/resolve H1–H4 as explicit mechanical-only items so the factory package no longer blocks on BOM parity.
2. Make the custom parts symbol/footprint library tables portable; rerun KiCad DRC/ERC without library-link warnings.
3. Rebuild the GitHub KiCad archive and Gerbers from the active PCBKit hashes above, then review JLCPCB's actual DFM and all 116 placements. No quote upload was made.
4. Rebase and rerun the ASA enclosure against the current PCB source.
5. Obtain Yuzu's exact 20-key proof and final Singapore checkout amount; physically verify keycap clearance.
6. Continue adapter sourcing; bench-powered bring-up remains the safe path.
7. Complete first-article thermal, ripple, reset-wire, UART, keypad, display, EEPROM and mechanical fit tests.

No orders, payments, paid prints, external quote uploads or fabrication submissions were made.
