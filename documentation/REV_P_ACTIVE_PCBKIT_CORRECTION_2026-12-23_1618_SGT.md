# Rev P active PCBKit correction audit — 23 December 2026, 16:18 SGT

## Scope and authority
Reviewed GitHub `main` and the active PCBKit project `pvooy7m2oxmlqdp6v`. GitHub HEAD at start of this run was `476b4f9bd6f04a233586d7eda6235bab1bd2e491`. The PCBKit working copy is the current engineering source for this correction. The GitHub KiCad archive and manufacturing package have **not** yet been rebuilt from these new working-copy files; this note does not authorize fabrication.

## Verified SW21 correction
The user explicitly wants the existing four-pad SW21 footprint retained as solder landing points for an external momentary reset switch. The physical four-pad layout was retained; no pad was removed or moved.

- Corrected the custom B3F-1000 schematic symbol so its internally joined contact groups are pins 1+3 and pins 2+4.
- Swapped PCB pad numbers 2 and 3 in place to match the canonical B3F-1000 land numbering while retaining the physical land coordinates.
- Verified active PCB pad map: pad 1 at (10.0, 35.0) RESET_N; pad 3 at (16.5, 35.0) RESET_N; pad 2 at (10.0, 39.5) GND; pad 4 at (16.5, 39.5) GND.
- The external switch should connect between one RESET_N pad (1 or 3) and one GND pad (2 or 4). The two pads within each group are internally common in the on-board B3F footprint; confirm actual solder/wire routing and enclosure access on the first article.

## Active-root verification after correction
Explicit check of `board.kicad_pcb` and `board.kicad_sch`:

| Check | Result |
|---|---:|
| PCBKit board errors | 0 |
| PCBKit board warnings | 4 |
| PCBKit schematic errors | 0 |
| PCBKit schematic warnings | 0 |
| KiCad PCB unconnected pads | 0 |
| KiCad PCB clearance violations | 0 |
| KiCad PCB footprint errors | 0 |
| KiCad DRC warnings | 22 |
| KiCad ERC errors | 0 |
| KiCad ERC warnings | 23 |

The 22 DRC and 23 ERC warnings are local custom `parts` footprint-library configuration/link warnings in the current command-line environment; the library tables/configuration still need to be made portable and the checks rerun. The four PCBKit board warnings are the intentional board-only H1–H4 mounting holes, still awaiting explicit mechanical classification. No via-in-pad error was found on the active root board; that finding was in archived trial-board results, not the active root.

The global minimum clearance and all eight net classes are set to 0.25 mm. The active board DRC reports no copper-clearance violations. This is a KiCad/PCBKit check, not a JLCPCB DFM approval.

## Active PCBKit source hashes
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`
- `parts.kicad_sym`: `6dde08e13936c41793dac8d8a54dcac9b7d4084e7a00d666bc0ad41c55ddc265`

## Sourcing refresh
- Yuzu's current custom keycap pricing page still states US$1.10 per 1u below 45u. Twenty 1u caps therefore indicate US$22 before shipping. Its shipping page states US$15 to most destinations, but exact Singapore checkout shipping and taxes are not verified; do not treat US$37 as a confirmed delivered price. KAM remains a provisional profile choice; exact legends, artwork proof, stem fit and enclosure clearance still require review.
- No exact regulated 8 V DC, at least 1 A, centre-positive adapter with the required 5.5 mm OD / 2.00 mm ID plug was verified. Do not substitute 5.5 × 2.1 mm or 5.5 × 2.5 mm. Use the current-limited bench supply for initial bring-up.

Sources checked 23 Dec 2026:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping
- https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector (rejected: 9 V, 5.5 × 2.1 mm)

## Still open
1. Make custom footprint/symbol library configuration portable and rerun ERC/DRC without library-link warnings.
2. Classify H1–H4 as mechanical-only mounting holes.
3. Rebuild and hash the GitHub KiCad source archive from the active PCBKit source; regenerate Gerbers/drills and inspect JLCPCB DFM and placement preview.
4. Rebase the enclosure project on the active schematic/PCB and regenerate the ASA package; previous PETG case output is not a current ASA release.
5. Reconcile BOM, order CSVs, inventory checklist and workbook against the verified source; do not alter quantities without evidence.
6. Perform first-article electrical, thermal, reset-switch wiring, keycap clearance and mechanical fit tests.

**Disposition: HOLD — first-prototype candidate only; not approved for fabrication or production.** No orders, payments, fabrication submissions or paid prints were made.
