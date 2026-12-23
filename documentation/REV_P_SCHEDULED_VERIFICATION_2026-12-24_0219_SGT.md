# Rev P scheduled verification — 24 December 2026, 02:19 SGT

## Scope and source identity
Reopened the authoritative PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and the separate enclosure project `pd3g6keqbojt7i36j`. GitHub `main` history was queried independently; the newest commit present at the start of this run was `c185db97e395eaf67d46e20db084857250ff99de` (the two 01:16 documentation commits were newer than the previously quoted 65a7c189).

Active PCBKit root SHA-256:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `DESIGN.md`: `384e9e6ec9248b54b497defa812f35fa64ce5416abbc1086e61172a76bf43222`

## Fresh native checks
- PCBKit semantic checker: 0 errors; 4 warnings, exactly the intentional board-only mounting footprints H1–H4.
- KiCad CLI 10.0.9 DRC: 22 warnings, all `parts` custom footprint-library configuration warnings; 0 unconnected pads; 0 footprint errors.
- KiCad CLI ERC: 23 warnings, all `parts` custom footprint-library link/configuration warnings; 0 errors.
- Direct pcbnew inspection confirms SW21 footprint `PB_OMRON_B3F-1000`: pad 1 = RESET_N, pad 2 = GND, pad 3 = RESET_N, pad 4 = GND. This preserves the user's four-pad external momentary reset arrangement.
- The project-wide 0.25 mm clearance requirement remains unchanged. These results do not constitute JLCPCB DFM approval or physical validation.

## Enclosure
The separate enclosure project still contains its own PCB copies and historical STEP/STL outputs. Its CAD runtime does not have the `OCP` or `cadquery` Python modules. Although `build123d` imports, that alone does not establish that the existing project rebuild script can regenerate the case. The enclosure source must be reconciled against the active PCB hash above and the build command must be proven before any STEP/STL is treated as current. No enclosure output was regenerated.

## Public sourcing refresh
- Element14 Singapore currently displays the exact Kingbright SC56-11EWA at 430 in stock, with 9-week manufacturer lead time. Its price table shows S$2.650 at quantity 1 and S$2.170 at quantity 10 (the page's parenthetical values are S$2.8885 and S$2.3653 including GST respectively). Eight at the single-unit tier = S$23.108 including GST before delivery; ten at the 10-unit tier = S$23.653 including GST before delivery. Stock and price are unreserved snapshots. [Element14 listing](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441)
- Yuzu's current custom-keycap page lists US$1.10 per 1u below 45u; 20 custom 1u keys = US$22 before shipping. It supports selecting a profile and legends, made-to-order production (up to 9 working days), and photo approval before shipment. Its current shipping page says US$15 to most destinations, Singapore usually under a week after dispatch, with exact price determined at checkout. KAM remains a candidate, not a fit-approved selection. [Custom keycaps](https://yuzukeycaps.com/custom-keycaps) · [Shipping](https://yuzukeycaps.com/guides/orders/shipping)
- The fresh search did not establish a fully matching regulated adapter SKU: 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID for CUI PJ-102A. Do not substitute 2.1 mm or 2.5 mm plugs. Use current-limited bench supply for bring-up.

## Disposition and actions
No electrical source, BOM quantities, order lists, inventory checklist, workbook, enclosure outputs or manufacturing package were changed. No purchase, payment, quote upload or fabrication submission was made. GitHub KiCad binary archive remains to be synchronized from the active PCBKit root only after library and release checks are resolved.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** Remaining gates include portable custom KiCad libraries, mechanical-only H1–H4 BOM treatment, 116-entry placement visual review, fresh enclosure rebuild against active PCB, exact adapter qualification, keycap artwork/fit approval, and first-article thermal, power, clock, UART, keypad, display and EEPROM testing.
