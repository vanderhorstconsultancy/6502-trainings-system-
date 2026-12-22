# Rev P scheduled review — 22 Dec 2026, 14:11 SGT

## Source state re-opened
- GitHub `main` latest observed commit before this note: `3e02a1ed876afdc4fc4a051fd8ce9aaa4c5e0800` (13:17 sourcing and active-root audit).
- PCBKit active electrical project: `pvooy7m2oxmlqdp6v`, root `board.kicad_sch` and `board.kicad_pcb`.
- Reopened PCBKit project status and reran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.
- Root source SHA-256: schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Native checker remains **3 errors, 15 warnings**: 2 SW21 joined-contact errors, 1 SW21 footprint-land mapping error, 4 intentional board-only mounting-hole H1–H4 comparison warnings, and 11 stacked-track warnings.
- SW21's B3F-1000 internal pairs are 1+3 and 2+4; schematic currently puts each pair across RESET_N/GND. Its custom footprint swaps lands 2 and 3; canonical footprint is `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural`.
- The native checker also lists 60+ MPN/library parts not in the PCBKit set. This is a sourcing/library mapping limitation, not evidence that all those parts are unavailable for manual procurement.

## Adapter sourcing refresh
- SoundTeoh SPS-EU8 current page: S$20.40 incl. tax, 5 listed in stock; regulated, selectable 3/5/6/9/12/15 V, 1.5 A max, EU two-round-pin mains. **It does not output 8 V**. It could only be considered as a 9 V fallback if its supplied DC tip is confirmed 5.5 mm OD × 2.0 mm ID and centre-positive. Neither exact DC tip dimensions nor polarity are stated on the product page; not approved.
- SoundTeoh SPS-UK15 page: S$30.60 incl. tax, 15 listed in stock; selectable 5/6/7.5/9/12/13.5/15 V, 3.5 A max, UK 3-pin mains. It also has no 8 V output; 9 V fallback remains conditional on exact tip and polarity confirmation.
- Do not treat an advertised interchangeable-plug adapter as qualified until tip dimensions and polarity are verified. Do not use 2.1 mm plugs in the PJ-102A 2.0 mm centre-pin jack.
- Continue current-limited bench-supply bring-up. Exact adapter remains unqualified.

## Keycap sourcing refresh
- Yuzu official custom pricing currently states US$1.10 per 1u for orders under 45u. Twenty 1u keys = **US$22**. Official shipping page says US$15 to most destinations, and Singapore transit is usually under one week after dispatch; production is up to 9 working days with photo approval. Thus US$37 is an indicative subtotal, not a verified Singapore checkout/import total.
- Fixed legends remain `0–9, A–F, R, G, S, X`. MX cross-mount is stated in the current FAQ, but exact selected profile, cap dimensions, installed clearance and actual proof are not yet checked against the PCB/case.
- Official pages: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping
- The separate reset cap is a B32-family tactile cap, not one of the 20 MX keypad keys. Official ARATAS datasheet confirms B32 keytops for projected-plunger B3F switches. Select exact shape/colour and check clearance before listing as approved.

## Enclosure and manufacturing disposition
- Separate PCBKit case project `pd3g6keqbojt7i36j` remains PETG, 28/28 checks for its own saved board copy, and reports U10 board hotspot 91.8 °C against an 85 °C model reference. Its schematic hash differs from the active electrical project.
- GitHub README describes a separate ASA package with 36/36 checks on 11 Dec 2026. Do not conflate these builds; the PCBKit PETG case is not the current ASA release.
- Do not print or submit the PETG output as the ASA case. Rebase on the active board and rerun mechanical, clearance and thermal checks.
- Current active electrical project still has unresolved SW21/H1–H4/stacked-track findings. No schematic, PCB, BOM, inventory, order CSV, workbook, enclosure or manufacturing output was modified in this review.

## Release
- **HOLD — first-prototype candidate only; not production-approved.**
- No orders, payments, fabrication uploads or irreversible external changes.
- Next engineering action: controlled SW21 symbol/net/footprint/copper correction with native PCBKit check and KiCad ERC/DRC; then resolve H1–H4 documentation, remove/review stacked tracks, rebase ASA enclosure, confirm adapter tip/polarity, and physically check keypad cap profile/clearance.
- Update BOM, supplier order lists, inventory checklist and workbook only after component choices and engineering changes are verified from one controlled source of truth.
