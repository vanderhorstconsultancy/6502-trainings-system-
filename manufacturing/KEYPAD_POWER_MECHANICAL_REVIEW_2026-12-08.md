# Rev P keypad, power-input and mechanical verification — 8 Dec 2026

## Keypad legends confirmed

The user confirmed the 4×5 legend order:

```
0 1 2 3
4 5 6 7
8 9 A B
C D E F
R G S X
```

The active switch-value labels and the manufacturing/purchasing BOM exports now identify SW17–SW20 as R, G, S and X. The keycap procurement line specifies 20 standard 1U MX-cross-stem caps. A specific supplier/model and keycap profile have not been selected; verify that the chosen pre-printed set contains all 20 legends and that R/G/S/X are available as single-letter caps.

## Electrical CAD verification

- Active PCB file: `board.kicad_pcb`.
- PCB check: no syntax problems, no DRC violations and nothing unconnected.
- Schematic check: no syntax problems and no ERC violations.
- PCB/schematic comparison reports four extra PCB footprints only: H1–H4 at the four mounting-hole positions. These are intentional mechanical mounting features, not connected electrical parts.
- No routing, nets, footprints or electrical component values were changed for the key legend update.

## Power jack and adapter compatibility

The fitted jack is Same Sky/CUI PJ-102A. Its manufacturer drawing specifies a 2.00 mm centre pin, and DigiKey describes its mating interface as 2.00 mm ID × 5.50 mm OD. The matching adapter plug must therefore be 5.5 × 2.0 mm, centre positive. Do not assume a common 5.5 × 2.1 mm or 5.5 × 2.5 mm plug is interchangeable.

References:
- [Same Sky/CUI PJ-102A product data and dimensions](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425)
- [PJ-102A manufacturer datasheet](https://prod-parts-data.s3.amazonaws.com/PJ-102A/datasheet/1_PJ-102A-CUI-Devices-datasheet-137942634.pdf)

No 8 V, 1 A regulated adapter with a verified 5.5 × 2.0 mm centre-positive plug and credible Singapore availability was found in this review. Keep the adapter line as unresolved; do not buy an unverified 2.1 mm/2.5 mm plug. A suitable 8 V supply remains preferred to reduce 7805 dissipation; 9 V is only a fallback if the plug is exact and the loaded input remains adequate after D1.

## Enclosure recheck

All 36 enclosure checks pass against the active 240 × 200 mm, 1.6 mm board:
- Base: 245.8 × 205.8 × 14.1 mm.
- Top: 249.4 × 209.4 × 40.0 mm.
- Both parts fit a 256 × 256 mm printer bed.
- Minimum top-to-heatsink clearance: 2.50 mm.
- No board-part or enclosure-part overlaps; keypad cap clearance, display sightlines, connector access, ZIF access and M3 hardware checks pass.

These are CAD clearances only. Confirm the actual display body/lead height and the selected heatsink plus mounting hardware before printing the final case.

## Release integrity and outstanding work

- Current BOM files and the keycap supplier list were updated for SW17–SW20.
- The top-level status records this verification.
- The workbook and compressed source/manufacturing archives have not yet been regenerated from the latest active files. Older XLSX/ZIP packages must not be treated as the current release.
- The adapter remains an unresolved purchase decision.
- The PDN target and regulator thermal risk remain prototype validation items; no physical hardware has been tested.

**Disposition: CAD-checked first-prototype candidate only. Not a production release. No orders or payments were made.**
