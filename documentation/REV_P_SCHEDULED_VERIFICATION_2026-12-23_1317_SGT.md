# Rev P scheduled verification — 23 December 2026, 13:17 SGT

**Disposition: HOLD — first-prototype candidate only; not approved for fabrication or production.**

## Source review
- GitHub `main` HEAD inspected: `3ccc46d28ecaf01d6efacc6e24c58dee6f4b92da`.
- PCBKit projects: authoritative single-board `pvooy7m2oxmlqdp6v`; enclosure `pd3g6keqbojt7i36j`; TTL candidate `pznub46agzekyzja2` has no status and is not treated as authoritative.
- Current release status, source/enclosure reconciliation, price snapshot, purchasing README, project status records and source file inventory were reviewed.

## Native electrical check
Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` in the authoritative project. Exit status 1 is expected because findings remain; JSON result:
- **3 errors, 4 warnings**.
- Schematic: two joined-contact errors. SW21 B3F-1000 pins 1+3 are internally joined but assigned RESET_N and GND; pins 2+4 are internally joined but also assigned RESET_N and GND.
- PCB: one custom-footprint land mapping error. The part's land 3 is under pad 2 and land 2 under pad 3; checker recommends the set footprint `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural`.
- Four warnings: H1–H4 are board-only footprints.
- No stacked-track findings in this run.

SHA-256:
- `board.kicad_sch`: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`
- `board.kicad_pcb`: `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`

No electrical source changed. Physical switch continuity and orientation evidence are still absent, so no SW21 pin/net/footprint edit is justified.

## Enclosure
The separate case project still has source hashes different from the authoritative electrical project (last recorded board `dff3cb57...`, schematic `fa03841c...`). Python OCP import remains unavailable. Saved outputs are not a fresh ASA build. No enclosure geometry or manufacturing output was changed.

## Fresh public sourcing check
- [element14 Singapore SC56-11EWA](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441): page currently displays 430 in stock; S$2.650 ex GST at quantity 1 and S$2.170 ex GST at quantity 10. At 9% GST, eight at the single-unit tier = **S$23.108 incl GST** before delivery; ten at the quantity-10 tier = **S$23.653 incl GST** before delivery. Exact MPN, common cathode and 14.22 mm character height match.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps): current published rate for orders below 45u is **US$1.10/u**, so 20 × 1u = **US$22** before shipping. [Yuzu shipping guide](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations, but exact Singapore checkout quote was not obtained. KAM profile and custom legends are possible; keycap artwork, MX stem fit and physical case clearance remain unapproved.
- No exact regulated 8 V DC, >=1 A, centre-positive 5.5 mm OD × 2.00 mm ID adapter was found/qualified in this run. Do not substitute 2.1 or 2.5 mm plugs. Continue current-limited 8 V bench bring-up.

## Records and actions
- Existing purchasing workbook and CSVs were reviewed as present in the repository tree, but were not modified: no validated common source reconciliation was available and no order/ownership changes were justified.
- No BOM quantity, inventory ownership, adapter or keycap approval was invented.
- No purchase, payment, checkout, fabrication submission or paid print.
- Next gates: physical SW21 continuity/orientation; H1–H4 mechanical-only treatment; update authoritative KiCad archive and re-run outputs after electrical correction; synchronize and validate ASA case; reconcile workbook/BOM/order/inventory; complete first-article electrical, thermal and mechanical testing.
