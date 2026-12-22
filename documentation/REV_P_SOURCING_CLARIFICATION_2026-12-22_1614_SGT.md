# Rev P sourcing and active-root clarification — 22 December 2026, 16:14 SGT

## Active source and native check

- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. Active root source files are `board.kicad_sch` and `board.kicad_pcb`.
- Reran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **3 errors, 15 warnings**. Source SHA-256 unchanged: schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- SW21 schematic has two joined-contact errors: B3F-1000 internal pairs are pins 1+3 and 2+4, but current symbol/wiring splits them across RESET_N and GND. PCB has one footprint land error: custom `PB_OMRON_B3F-1000` interchanges lands 2 and 3. Four PCB-only mounting-hole footprints H1–H4 and eleven stacked-track segments remain warnings.
- No electrical source, footprint, PCB copper, BOM, order list, inventory checklist or workbook was changed.

## Power connector and adapter

- Official CUI PJ-102A datasheet confirms a **2.0 mm centre pin** and **5.5 mm mating plug diameter**. This confirms the project's required 5.5 mm OD × 2.00 mm ID barrel plug. Datasheet: https://m.media-amazon.com/images/I/81ZaJNEQ5JL.pdf
- SoundTeoh SPS-EU8 product page currently lists **S$20.40**, **5 in stock**, regulated output, **1.5 A maximum**, selectable 3/5/6/9/12/15 V (no 8 V). It does not state the interchangeable DC tip dimensions or output polarity. It is therefore **not qualified** for this board despite its selectable 9 V option. Product page: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1
- Keep the existing preference for regulated 8 V DC, at least 1 A, centre-positive. 9 V is a documented fallback subject to the board's input/thermal checks. Do not accept a 5.5 × 2.1 mm or 2.5 mm tip as a substitute. Continue current-limited bench-supply bring-up.

## Keycaps

- Yuzu custom pricing currently lists **US$1.10 per 1U** for sets below 45u. Twenty 1U caps therefore have a **US$22 base estimate**. Its shipping guide lists US$15 to most destinations; exact Singapore checkout cost and any import fees remain unconfirmed. Custom production is up to nine working days, followed by photo approval. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- Yuzu's FAQ/profile guide confirms standard MX cross-mount compatibility for Cherry, KAM and PBS profiles and standard-height MX-style switches. Cherry is sculpted by row; KAM is uniform-height. For this 4×5 keypad, **KAM is a reasonable preferred candidate** to keep all keys at a common height, but this is not a user-approved final profile. Sources: https://yuzukeycaps.com/faq and https://yuzukeycaps.com/guides/keycap-profiles
- Required legends remain `0–9, A–F, R, G, S, X`. The design's provisional CHERRY MX2A-11NW switch family is standard MX-style, so the stem family is supported by Yuzu's compatibility statement. Actual installed clearance, exact 20-legend proof and delivered price still need checking. No order or artwork approval was made.

## Enclosure and release

- Separate PCBKit enclosure project `pd3g6keqbojt7i36j` remains a different PETG artefact: saved build reports 28 checks and a modelled U10 hotspot of 91.8 °C against an 85 °C reference; its schematic hash differs from the active board. Do not treat it as the GitHub reinforced ASA enclosure. No ASA rebase was done.
- Disposition remains **FABRICATION HOLD — first-prototype engineering candidate only**. Remaining gates include SW21 correction and full native check, H1–H4 manufacturing/BOM treatment, eleven stacked-track warnings, review of 74 unqualified placement rows, enclosure rebase/thermal and fit validation, exact adapter tip/polarity, keycap proof/clearance, factory Gerber preview and physical first-article tests.
- No orders, payments, external manufacturing uploads, quote requests or submissions were made.
