# Rev P scheduled verification — 24 December 2026, 14:16 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Source of truth and native check

Reopened the live PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. Its root files are `board.kicad_sch`, `board.kicad_pcb` and `board.kicad_pro`.

SHA-256:
- Schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- Project: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four warnings are the board-only H1–H4 mounting-hole footprints at (6,194), (229,194), (6,6), (229,6) mm. The electrical parts-set audit reports 68 references whose assigned MPN/LCSC records are absent from PCBKit's local parts set; these are sourcing/library coverage gaps, not native electrical-check errors.

KiCad 10.0.9 DRC: 22 warnings, 0 unconnected pads, 0 footprint errors. ERC: 23 warnings, 0 errors. The warnings are custom `parts` library lookup/configuration messages. Both project-local library tables point to `${KIPRJMOD}/parts.pretty` and `${KIPRJMOD}/parts.kicad_sym`, and both files exist. A clean isolated KiCad user configuration with the project library explicitly registered was also tested; the CLI still emitted the same custom-library warnings. Therefore portable KiCad library resolution remains **unverified**, and the warning count is not represented as cleared.

SW21 PCB pad-net mapping remains: pad 1 RESET_N, pad 2 GND, pad 3 RESET_N, pad 4 GND. This preserves the user's four-pad external wired reset arrangement. Global and all eight net-class minimum clearance settings remain 0.25 mm. No schematic or PCB file was changed.

## Adapter connector and supply

The actual board jack is Same Sky (formerly CUI Devices) PJ-102A. Its current manufacturer datasheet explicitly specifies a 2.00 mm centre pin and 5.50 mm mating outer diameter. DigiKey's PJ-102A listing identifies the same 2.00 mm ID / 5.50 mm OD through-hole jack, with 35,090 listed stock and a 17-week manufacturer lead time at the observed listing. This confirms the **board jack**, not a suitable external power adapter.

No exact regulated 8 V DC, at least 1 A, centre-positive supply with a 5.5 × 2.00 mm plug has been verified. The Singapore SoundTeoh SPS-UK5 listing is S$16.11 but its selectable outputs are 3, 4.5, 5, 6, 9 and 12 V, so it has no 8 V setting and is not suitable. Do not use 5.5 × 2.1 mm or 2.5 mm plugs as substitutes. Continue current-limited 8.0 V bench-supply bring-up.

## Keycaps

Yuzu custom 1U remains the only candidate identified for the exact custom 20-key legends. The current planning basis remains US$1.10 per 1U under 45 units (US$22 for 20), before shipping. The seller's shipping page says US$15 to most destinations but calculates the actual country amount at checkout; Singapore landed cost and import charges are not confirmed. Artwork/photo proof, profile confirmation and installed clearance remain open. Generic local keycap sets are not equivalent to the exact 20 legends and are not approved substitutions.

## Enclosure and manufacturing

The separate PCBKit enclosure project still has board hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, which does not match the active PCB hash above. Its current sandbox still lacks both Python OCP and CadQuery. Existing STEP/STL outputs remain historical and unqualified; no rebuild was performed.

Existing factory review remains blocked by H1–H4 not being in the schematic-derived BOM, 74 of 116 through-hole placement entries requiring visual review, missing factory codes (46/112 in the prior package), and zero factory stock previously reported for R3 and DS1–DS8. No new Gerbers, BOM, placement file, workbook, order list or inventory checklist was generated or altered because those source records are not reconciled to the current board.

## Actions and release

- No electrical source, BOM quantities, order list, inventory checklist, workbook, Gerbers, placement files or enclosure outputs changed.
- No orders, payments, quote uploads, fabrication submissions or paid prints.
- Next gates: resolve custom-library portability; refresh factory outputs from the active board; review placements and source-code gaps; rebase and rebuild the enclosure in a reproducible CAD environment; qualify the exact adapter; approve keycap proof/fit; complete first-article electrical, thermal and mechanical tests.

**HOLD — first-prototype engineering candidate only; not production-approved.**
