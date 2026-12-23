# Rev P scheduled verification — 24 December 2026, 01:15 SGT

## Source review
- Re-read GitHub main. Latest commit before this audit: 65a7c189815e6c9710a779eb5dff7d17f7e48288.
- Re-read PCBKit status and reopened the authoritative Single Board Rev P project `pvooy7m2oxmlqdp6v`.
- Active root PCB SHA-256: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- Active root schematic SHA-256: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.

## Native KiCad CLI rerun
- `kicad-cli pcb drc board.kicad_pcb`: 22 warnings, all custom `parts` footprint-library-not-enabled warnings; 0 unconnected items and 0 footprint errors. No copper-clearance violation was reported.
- `kicad-cli sch erc board.kicad_sch`: 23 warnings, all custom `parts` footprint-library-link configuration warnings; 0 errors.
- Drill export completed successfully.
- These are configuration warnings, not a zero-warning DRC/ ERC pass. Register and package the custom library, then rerun before release.
- Existing PCBKit semantic status remains 0 errors / four H1–H4 mechanical-only warnings from the latest saved check. SW21 mapping remains pads 1+3 RESET_N and pads 2+4 GND. Minimum clearance requirement remains 0.25 mm.

## Enclosure and manufacturing
The separate enclosure board hash previously recorded as `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f` does not match the active PCB hash above. Historical STEP/STL and saved geometry checks therefore do not qualify the current active board. OCP/CadQuery dependency restoration and fresh source-based rebuild remain outstanding. No enclosure files were regenerated.

## Adapter sourcing refresh
A new Singapore public search did not establish an exact regulated 8 V DC, at least 1 A, centre-positive supply with a 5.5 mm OD × 2.00 mm ID plug:
- RS PRO 7.5 V / 2.82 A listing has 5.5 × 2.1 mm plug, S$43.13 incl. GST: https://sg.rs-online.com/web/p/ac-dc-adapters/2707400
- RS PRO 9 V / 3 A listing has 5.5 × 2.1 mm plug, S$28.25 incl. GST: https://sg.rs-online.com/web/p/ac-dc-adapters/2707405
- Unicell 5.5 V / 2 A listing has 5.5 × 2.5 mm plug and is wrong voltage: https://www.battery.com.sg/product/5v-2a-singapore-safety-mark-adapter
All are rejected as direct substitutes. Continue current-limited 8.0 V bench supply for initial bring-up. Do not change the BOM to any of these.

## Keycaps and remaining qualification
KAM/custom 1U keycaps remain a candidate only. Exact artwork proof, switch-stem fit, roof clearance, shipping and final checkout cost remain unconfirmed. No order-list or inventory quantity change is justified.

## Change control
No PCB, schematic, BOM, supplier order list, inventory checklist, workbook, Gerbers, drill outputs or enclosure files were changed. No purchase, payment, quote upload, fabrication submission or paid print. This audit records verified observations and unresolved gates only.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**
