# Rev P scheduled verification — 25 December 2026, 12:12 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state and source review
- Queried repository commit history on GitHub `main`; latest head before this audit was `0e2009d34f11379dce18c70af809627fe7aed603` (11:11 SGT).
- Read the prior 11:10 audit from GitHub and read saved status for both PCBKit projects before work.
- Active electrical project: `pvooy7m2oxmlqdp6v`; enclosure project: `pd3g6keqbojt7i36j`.

## Active schematic and PCB
Ran on the active PCBKit root:
```
pcbkit check board.kicad_sch board.kicad_pcb --json --all
```
Result: exit 0, **0 errors, 4 warnings**. All four warnings are board-only mechanical mounting-hole footprints H1–H4. The schematic has no findings. The 69 `not_in_the_set` entries are parts-set/MPN catalogue coverage gaps, not electrical errors.

Verified source hashes:
- PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- Schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`

No electrical source, net, footprint, BOM quantity or clearance setting changed.

## Placement candidate integrity
Inspected `audit_20261225_0513/factory_tht/positions.csv`:
- 116 rows and 116 unique designators; no duplicate designators.
- 113 top-side and 3 bottom-side entries.
- H1–H4 appear as top-side mounting-hole records; they are mechanical, not electrical BOM parts.
- This is a candidate placement export, not a visually approved factory file. The repository's older `manufacturing/PICKPLACE_ALL_FRONT.csv` remains stale at 109 references and omits C14, C31 and C32. Do not replace it until placement preview review and mechanical-hole handling are complete.

## 3D visual inspection — new limitation found
Rendered the active PCB from top, bottom and isometric views using KiCad 10. The 3D model load shows the board/footprint geometry, but most component bodies are absent; the regulator is among the few visible 3D bodies. In particular, the U5 socket and R3 do not have usable component 3D models in this render. Therefore the image cannot establish U5/R3 body clearance or hand-solder access. The previous 2D footprint-envelope gap of 3.23 mm to R3 remains only a 2D result. **Physical sample inspection or correct 3D models are still required.**

## U5 socket — current public listing refreshed
Rapid Electronics' current product page lists TruConnect 22-1727:
- 24 pins, 0.6-inch row spacing, 15.24 mm row pitch, 2.54 mm lead pitch.
- 30.5 × 17.7 mm body; 4.3 mm height above PCB.
- Six listed in stock; order multiples of five.
- £1.12 each at 5+ excluding VAT; additional-quantity lead time shown as five months.
The manufacturer's drawing specifies Ø0.80 ±0.03 mm recommended PCB holes and 15.24 mm row pitch, matching the active U5 footprint's nominal 0.80 mm drills and 24-pin geometry.
Sources: https://www.rapidonline.com/truconnect-low-profile-turned-pin-dil-sockets-63764 and https://static.rapidonline.com/pdf/63764_v1.pdf
This is drawing/land-pattern qualification only. Body clearance, solder access, sample fit and Singapore landed cost remain unverified. Keep E-TEC comparison and purchasing hold; no order.

## Keycaps — current official Yuzu evidence
Checked official Yuzu pages 25 Dec:
- Custom 1U keys under 45u: US$1.10/u; 20 keys = **US$22 base**.
- KAM is a selectable uniform profile; standard MX cross stem compatibility is documented in Yuzu's profile guidance.
- Made to order, up to nine working days; custom sets receive photo approval before shipping.
- Shipping page states US$15 to most destinations and says Singapore is usually under a week after dispatch; exact Singapore checkout shipping and import charges are not stated in the captured page.
Sources:
https://yuzukeycaps.com/custom-keycaps
https://yuzukeycaps.com/guides/orders/shipping
https://yuzukeycaps.com/guides/keycap-profiles/kam
The custom KAM route remains the best-matched candidate for the nonstandard 20-key legend set. Final 20-key artwork and installed clearance remain open. No cart or order action.

## Adapter
Current web search did not establish a compliant exact adapter: regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID plug. A surfaced Singapore 9 V/1 A listing is 2.1 mm and therefore not an approved substitute. Continue current-limited 8.0 V bench-supply bring-up; do not use 2.1 or 2.5 mm plugs.

## Enclosure and manufacturing
- Enclosure project PCB hash remains `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the active PCB hash above.
- Python environment: build123d present; OCP and CadQuery absent.
- No current-board STEP/STL/GLB was generated. Historical enclosure outputs remain unqualified.
- H1–H4 factory treatment, R3 and DS1–DS8 manual-source reconciliation, and 74 placement visual reviews remain open.
- BOM quantities, order lists, inventory and workbook were not altered because component and manufacturing facts are not yet sufficiently reconciled.

## Next gates
1. Add correct 3D models or physically inspect U5/R3 and solder access.
2. Review all 116 placement entries in factory preview and explicitly separate H1–H4 mechanical records.
3. Reconcile R3 and display manual sourcing.
4. Complete Yuzu's exact 20-key KAM artwork proof and case clearance.
5. Qualify the exact adapter.
6. Restore OCP/CadQuery, rebase the enclosure to the active PCB, and repeat mechanical/thermal checks.
7. Reconcile workbook, BOM, order lists and inventory only after source facts are verified.

No orders, payments, quote uploads, fabrication submissions or paid prints. **Release remains HOLD.**
