# Rev P engineering follow-up — 2026-12-17 02:11 SGT

## Scope and baseline
Reviewed PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P) before making any project changes. The active board is explicitly `board.kicad_pcb`; the active schematic is `board.kicad_sch`. The project contains many archived boards, so checks were run against the named active root files only.

GitHub history lookup for `vanderhorstconsultancy/6502-trainings-system-` on main returned latest commit `0e6fa6eec04e9bb5538c04648e938bde2c1168b6` (2026-12-16T17:22:47Z). GitHub Contents API fetch of root `DESIGN.md` returned 404 in this run; no claim is made that repository files were reviewed through that endpoint. PCBKit project files were inspected directly.

## Fresh electrical checks
- `board.kicad_pcb`: no syntax problems; KiCad DRC reports no violations and nothing unconnected.
- PCB/schematic comparison reports four extra footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6). These are the four mechanical mounting holes; confirm they remain intentionally excluded from the schematic.
- `board.kicad_sch`: no syntax problems; KiCad ERC reports no violations.

## Fresh enclosure check
Explicitly checked enclosure against `board.kicad_pcb`. All 36 checks pass:
- ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm printer envelope.
- No overlaps (largest reported overlap 0.0000 mm3).
- Minimum top-to-heatsink clearance 2.50 mm.
- ZIF lever, eight display sightlines, headers, barrel plug, 1U keycap clearance, switch and M3 insert/screw access pass CAD checks.
- Physical print, actual component tolerances, strength and thermal performance remain unverified.

## Fresh heat and PDN analysis
PCBKit normal-detail analysis of the active board:
- Heat: board under U10 reaches 93.2 C in 50 C still air (model limit 85 C); U10 modelled dissipation 1.13 W. Model includes the enclosure geometry but assumes still air. Regulator junction temperature is higher than board temperature; no measured temperature exists.
- PDN: +5V peak impedance 3.2 ohm at 37.6 MHz at U6 against 1.64 ohm target (1.9x); modelled 152 mA step corresponds to 487 mV. C29 loop inductance 4.6 nH and resonance 50 MHz.
- Several +5V bypass capacitors are modelled far from loads: U13 28.4 mm, U3 13.0 mm, U5 9.94 mm, U1 9.39 mm, U7/U8 8.39 mm and U9 10.8 mm.
These are simulation/model findings, not physical measurements. No copper, placement, schematic or BOM changes were made. Keep thermal and PDN release holds open pending a measured first article or a reviewed power-section redesign.

## Keycap sourcing correction
Fresh public product search no longer supports treating the Krome custom PBT offer as £3 per individually custom-printed cap:
- Krome's current Custom PBT Keycaps collection shows customisable PBT keyboard sets at £83.99, with CHERRY/OEM/XDA profile choices. It does not establish a 20-piece single-cap custom legend price: https://www.kromekeycaps.com/collections/custom-pbt-keycaps
- Krome's single blank OEM PBT cap is £1.07 each, tax included, minimum 3; it is blank, not printed with custom legends: https://www.kromekeycaps.com/collections/blank-keycaps/products/blank-pbt-keycaps-any-row-lots-of-colours
- Singapore retailer ktechs lists Keyreative blank Cherry-profile ABS caps at S$9 for an add-on kit, also blank and not a verified 20-cap fit/quantity: https://ktechs.store/collections/keycaps/products/keyreative-blank-cherry-profile-keycaps
Therefore custom keycaps remain unpriced until the supplier confirms the exact 20 individual legends, stem compatibility, profile/row choice, and Singapore shipping. Required legends remain 0–9, A–F, R, G, S, X; no Shift key and no extra letters. Do not carry forward £60 or £72 as a confirmed price.

## Other procurement / manufacturing holds
- Adapter: no qualified source confirmed in this run. Keep requirement at regulated 8 V DC preferred (9 V only after regulator headroom/thermal review), >=1 A, centre-positive, 5.5 x 2.0 mm mating plug for the existing CUI PJ-102A. Do not substitute 2.1/2.5 mm.
- U5 socket: E-TEC LOP-624-S083-95 remains a dimensional candidate only; individual quantity, Singapore stock, tail fit and delivered price remain unconfirmed.
- Prior factory placement-code backlog (46/112) and old manufacturing/order-pack version discrepancy have not been re-audited in this run. Do not treat the prior export as a newly verified turnkey assembly package.

## Release disposition
Controlled first-prototype engineering candidate only. Not approved for manufacture or turnkey assembly. No supplier commitments, orders, payments, or irreversible external changes. No PCBKit design files, BOM, purchasing CSVs, inventory, workbook, or manufacturing package were modified in this run.
