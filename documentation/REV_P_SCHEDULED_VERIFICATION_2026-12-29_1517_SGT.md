# Rev P scheduled verification — 29 December 2026, 15:17 SGT

## Scope and source integrity
Reopened the active PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, read its saved status, and fetched the current GitHub `main` release status, 14:18 audit and canonical purchasing workbook before checking anything.

Active electrical source hashes are unchanged:
- PCB `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- Project design notes `DESIGN.md`: `6b2d23a971f0bcb7906d5f40ceeafe971b25c19eebd9b4dc6bb7de556e664ba2`

No PCB, schematic, footprint, copper, Gerber, BOM quantity, workbook cell or enclosure geometry was changed.

## Fresh electrical checks
- Native PCBKit `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **1 hard PCB error**, **0 PCB warnings**. The sole error is J1 / PJ-202AH plated-hole/lead geometry. The check also reports **68 unresolved component-card coverage items**; this is incomplete semantic verification, not 68 electrical faults.
- KiCad 10.0.9 CLI: **0 unconnected items**, **0 footprint errors**, **22 DRC warnings**, **23 ERC warnings**, **0 ERC errors**. The warning reports identify the local custom `parts` footprint library as absent from the current KiCad library configuration. This configuration must be repaired before sign-off; the zero footprint-error result does not clear the PCBKit J1 error.
- The J1 active board pads remain: pad 1 = VIN_RAW, pad 2 = GND, pad 3 = intentionally unused switched contact. No pin or net remapping was made.
- J1 still cannot be approved by renaming the footprint: the existing pad positions/lands differ from the PCBKit catalogue candidate. A separate placement/routing trial and full copper, mask, edge, enclosure and DRC review are required.

## New public-source clarification
Same Sky's current PJ-202AH datasheet (revision 1.05 dated 24 July 2025) explicitly identifies the connector's mating plug as 5.5 mm OD / 2.1 mm ID. This confirms the AMPUL AM4262's nominal 5.5×2.1 mm plug dimension is the correct mating standard; the earlier uncertainty about 2.0 versus 2.1 mm should not be treated as a mismatch. The jack's internal centre contact is specified as Ø2.0 mm, while the mating plug standard is 2.1 mm ID. Datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf

AMPUL AM4262 is listed as 8 V DC, 1 A, centre-positive, 5.5×2.1 mm. Its current public product sheet does not establish loaded regulation, ripple, thermal performance or suitability for this board, and a current Singapore landed quotation / applicable safety-mark status was not established. Keep it as the preferred adapter candidate, not electrically qualified. Initial bring-up remains on a current-limited 8.0 V bench supply. Source: https://ampul.eu/en/module/producttopdf/view?id_product=3857

Yuzu's current custom-keycap page lists US$1.10 per 1U for sets below 45U; 20 × 1U is US$22 base. Its current FAQ says custom sets start at 10 keys, so 20 keys meet the minimum. KAM profile is available; production takes up to 9 working days and custom sets receive photo approval before dispatch. Published shipping is US$15 to most destinations, but exact Singapore checkout, import fees, legends and physical clearance remain unconfirmed. Sources:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/faq
- https://yuzukeycaps.com/guides/orders/shipping

## Manufacturing and release
The separate enclosure project `pd3g6keqbojt7i36j` remains at its previously recorded 28/28 CAD geometry checks with STEP/GLB/STL/3MF outputs. Its U10 model hotspot remains 91.8°C at 50°C ambient against a stated 70°C PETG softening reference. This is a CAD model, not physical thermal qualification. Do not print until thermal/fit checks and PETG-versus-ASA decision are resolved.

Still open:
1. J1 separate footprint/layout trial and full DRC.
2. Configure and validate the custom KiCad `parts` library.
3. Resolve 68 missing PCBKit component-card coverage items sufficiently for semantic checks.
4. Review 69 factory placement previews and define H1–H4 manufacturing treatment.
5. Verify Y2 identity and measured 1 MHz TTL output.
6. Qualify adapter under load and confirm Singapore compliance/landed cost.
7. Approve exact 20-key legends, keycap proof and physical clearance.
8. Physically qualify enclosure thermal behaviour and material.

Canonical seven-sheet workbook remains the synchronized copy verified in the prior audit; its GitHub blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb` matches the recorded local Git blob hash. No workbook update was needed this run.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchase, payment, supplier contact, factory upload, manufacturing submission or printing was performed.
