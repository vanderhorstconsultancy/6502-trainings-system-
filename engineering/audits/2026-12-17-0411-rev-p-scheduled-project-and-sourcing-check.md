# Rev P scheduled engineering check — 2026-12-17 04:11 SGT

## Repository and project baseline
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, default branch `main`.
- GitHub repository metadata confirms `main` is the default branch and authenticated access has push permission.
- Latest commit found by descending commit search: `3235d2a807a54d6555e701210901f4412821463b` (`docs: record fresh Rev P checks and correct keycap sourcing basis`, committed 2026-12-16T18:16:20Z).
- PCBKit project listing still identifies active Rev P project `pvooy7m2oxmlqdp6v` (Single Board Rev P), last changed 2026-12-16 09:25. Other older Rev P/case projects were not substituted.
- Retrieved prior audit `engineering/audits/2026-12-17-0211-rev-p-active-check-thermal-pdn-keycap-correction.md`. It records the active root files as `board.kicad_pcb` and `board.kicad_sch`, prior zero DRC/ERC violations, 36/36 enclosure checks, and outstanding heat/PDN/procurement holds. Those results are historical, not re-run results in this check.
- Fetch of repository-root `DESIGN.md` via GitHub Contents API returned 404; no claim is made that this file was retrieved from GitHub.

## Fresh verification attempt and limitation
- PCBKit project listing succeeded.
- PCBKit `check` returned an internal tool error.
- PCBKit sandbox `bash` returned “Your computer went away. Try again.”
- Retried `check`; it again returned an internal error.
- Therefore no fresh ERC, DRC, net comparison, enclosure check, thermal/PDN analysis, or manufacturing export is claimed for this run. No PCBKit project files were modified.

## Keycap sourcing — current, directly listed Cherry text option
Current public listing:
- Krome “Create Your Own Custom Cherry Text Keycap”: US$5.00 per individual keycap, in stock at time of search. It states 1U Cherry profile, PBT, UV-printed custom text, Cherry MX-style compatibility, and R1/R2/R3/R4 row choice. Mock-up timing is stated as 1–3 working days; production after mock-up approval is stated as 5–7 working days. Custom text orders are non-returnable.
- At the listed unit price, 20 pieces calculate to US$100 before shipping/taxes. This is a calculated goods subtotal, not a Singapore landed quote.
- Listing: https://www.kromekeycaps.com/en-us/products/create-your-own-custom-cherry-text-keycap
- Separate image/design builder listing is US$12 and is not the same text-only listing: https://www.kromekeycaps.com/en-us/products/create-your-own-custom-cherry-keycap
- Required legends remain exactly `0–9, A–F, R, G, S, X` (20 keys); no Shift key and no additional letters. Uniform row profile should be specified only after checking the physical key positions and switch/keycap clearance. No order or artwork approval was made.

## Adapter sourcing recheck
- Singapore listing Soundteoh SPS-EU8 is S$20.40 and states regulated selectable outputs 3/5/6/9/12/15 V, maximum 1.5 A, interchangeable plugs, 5 in stock at search time: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1
- It does not provide the required 8 V output. The search result also does not establish that its supplied tips include a 5.5 x 2.0 mm plug or confirm the needed polarity. It is therefore not a qualified adapter and is not recommended as a drop-in purchase.
- Cytron 12 V/2 A at S$3.80 is explicitly 5.5 x 2.1 mm and not compatible with the current 5.5 x 2.0 mm requirement: https://sg.cytron.io/cytron-oem/p-adapter-12v-2a-uk-plug
- Retain the existing adapter hold: regulated 8 V DC preferred; 9 V only after regulator headroom/thermal review; >=1 A; centre-positive; 5.5 x 2.0 mm mating plug for the existing CUI PJ-102A. No plug substitution or adapter purchase approved.

## U5 socket and manufacturing
- Prior audit's E-TEC LOP-624-S083-95 candidate remains unqualified commercially: RS Singapore listing says currently unavailable and may be removed: https://sg.rs-online.com/web/p/dil-sockets/6154967
- Single-piece supply, exact tail compatibility with the active 0.80 mm drill, and delivered Singapore price remain unconfirmed.
- Prior audit's 46/112 factory placement-code gap and manufacturing/order-pack version mismatch were not re-audited because the PCBKit computer was unavailable. Do not treat the older fabrication export as newly validated.

## Release disposition
Controlled first-prototype engineering candidate only. Previous modelled U10 heat and +5V PDN concerns remain open pending a working PCBKit session and physical first-article measurements/review. Adapter, U5 socket, keycap artwork/shipping, factory placement mapping and document reconciliation remain unresolved. No BOM, workbook, purchasing CSV, inventory, manufacturing package, schematic or PCB was changed. No orders, payments, supplier commitments or irreversible external actions were made.
