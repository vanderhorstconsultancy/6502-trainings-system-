# Rev P fresh review — 22 December 2026, 06:12 SGT

## Scope and current source

Reviewed GitHub `main`, the active PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, and the separate enclosure project `pd3g6keqbojt7i36j` before any edits.

The active PCBKit project names `board.kicad_pcb` as its board. Its current SHA-256 is:
- PCB: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- Schematic: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`

The PCBKit project is not a Git checkout and is not automatically synchronized with GitHub. These hashes identify the live PCBKit files, not the archived KiCad bundle in GitHub.

## Fresh active-root native check

Ran `pcbkit check board.kicad_pcb board.kicad_sch --json` against the active board and schematic.

- **3 errors remain**: two schematic `joined_apart` errors on SW21 and one PCB `footprint_lands` error on SW21.
- The schematic splits each internally joined pair (pins 1/3 and 2/4) between RESET_N and GND.
- The custom PCB footprint swaps the physical positions of lands 2 and 3 compared with the PCBKit B3F-1000 part card.
- **15 warnings**: four intentional board-only mounting-hole footprints H1–H4 and eleven same-net stacked/overlapping track segments.
- No electrical edits were made. SW21's symbol pin numbering, contact pairs, physical view and footprint coordinates still need to be reconciled as one correction. Do not fix only the footprint or simply swap two schematic wires without validating the symbol orientation.

## Important correction: B32 cap compatibility

The earlier project notes incorrectly implied that Omron B32 key tops were not applicable to B3F-1000. The official Omron/Aratas B32 datasheet explicitly lists B3F-1000 among the compatible 6 × 6 mm switches. Therefore:
- B32 caps are a valid accessory family for the **SW21 reset switch**, subject to checking the installed plunger and actual mechanical fit.
- DigiKey Singapore currently lists B32-1000 at S$0.53 before VAT, with 335 in stock and a stated manufacturer standard package of 1,000; RS Singapore lists a pack of five at S$2.70 including GST, with 110 units shown ready to ship. These are current listing snapshots, not a purchase or guaranteed allocation.
- This B32 accessory is **not** the solution for the 20-key keypad. SW1–SW20 are the separate MX-cross keypad switches and need standard MX-compatible keycaps.

Sources:
- Omron/Aratas B32 datasheet: https://components.omron.com/us-en/system/files/2023-01/datasheet_pdf/A077-E1.pdf
- DigiKey B32-1000: https://www.digikey.sg/en/products/detail/aratas-formerly-omron-components/B32-1000/10824
- RS Singapore B32-1000: https://sg.rs-online.com/web/p/tactile-switch-caps/7944036

## Twenty MX keypad keycaps

The 20 required legends remain `0–9, A–F, R, G, S, X`.

A stronger, lower-cost candidate than the earlier Krome option is Yuzu:
- Yuzu's current custom pricing is US$1.10 per 1U for orders below 45U. Twenty 1U keys therefore indicate US$22.
- Its shipping guide lists US$15 to most countries, including Singapore's route; the country-specific checkout amount and any Singapore import charges still need confirmation.
- Yuzu states its keycaps use a standard MX cross mount, supports custom profiles/legends, and provides a photo approval before shipping.
- Indicative total: US$37 before any applicable Singapore taxes/import charges. This is a research estimate, not a checkout quote or approved purchase.

Krome remains an alternative at £9.60 each (20 = £192 before shipping). Its listing is explicitly MX-style, but custom orders are non-returnable and the final Singapore delivery total is not established. No order was placed.

Sources:
- Yuzu custom pricing and options: https://yuzukeycaps.com/custom-keycaps
- Yuzu MX compatibility FAQ: https://yuzukeycaps.com/faq
- Yuzu shipping: https://yuzukeycaps.com/guides/orders/shipping
- Krome custom 1U listing: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap

## Power adapter

The active design note says first bring-up is to use a current-limited bench supply; the owner has also directed that the existing 8 V input/protection/regulator design remain unchanged. Therefore an external adapter is not a blocker for the first bench evaluation.

No complete regulated 8 V DC, at least 1 A, centre-positive supply with the exact 5.5 mm OD / 2.0 mm ID plug and verified Singapore delivered price was found in this search. A surfaced 8 V / 1 A adapter uses a 5.5 × 2.1 mm plug and is rejected. Do not force it into the PJ-102A. Keep the adapter line open for later use.

## Enclosure and manufacturing

The separate enclosure project is confirmed to remain PETG:
- `enclosure/enclosure.py` sets FDM material to PETG and labels both shells PETG.
- `enclosure/out/manifest.json` specifies PETG for the process, base and top.
- `enclosure/PRINT_NOTES.md` specifies PETG.
- The saved build reports 28/28 geometry checks passed, and its source-board hash matches the active PCB. Those checks apply to the PETG build only; they do not validate an ASA rebuild.
- The current source baseline in GitHub calls for ASA. Rebuild the enclosure program, process, manifest, outputs and print notes together before printing. No enclosure files were changed in this review.

The active PCBKit check still has SW21 errors. The four mounting holes and eleven stacked-track warnings remain open. The latest archived factory candidate has 112 BOM components, 81 grouped kinds, zero automated placement rows and 116 through-hole parts for manual assembly. Inspect the factory preview after electrical corrections; do not submit the current package.

## Release disposition

No schematic, PCB, BOM, inventory checklist, order list, workbook, enclosure geometry or manufacturing files were changed. No purchase, payment, fabrication submission or external quote request was made.

Release remains **first-prototype candidate only; not production-approved**.

Next engineering gates:
1. Reconcile SW21 symbol contact pairs and physical footprint mapping together; rerun native checks.
2. Decide how to represent H1–H4 mechanical mounting holes in the schematic/BOM or document their intentional exclusion.
3. Rebuild the enclosure from the authoritative PCB using ASA and rerun geometry checks.
4. Obtain a Yuzu proof for all 20 MX-cross legends and final Singapore checkout total; consider the B32 reset cap separately for SW21.
5. Inspect factory Gerber/placement preview after corrections.
6. Physically test 5 V ripple, U10/heatsink/case temperatures, clocks, UART, keypad, display and EEPROM timing/readback.
