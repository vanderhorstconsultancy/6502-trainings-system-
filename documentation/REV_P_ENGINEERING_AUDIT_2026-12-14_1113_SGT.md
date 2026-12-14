# Rev P engineering audit — 14 Dec 2026, 11:13 SGT

## Repository and active project
- Re-read GitHub `main`. Latest commit at start of this run: `d48401fecf4d69da5e7191c5e541a417818bf4c2` (`docs: record U5 socket lead and fresh thermal/enclosure audit`).
- Repository README confirms the active integrated 240 x 200 mm, two-layer through-hole Rev P baseline and the current first-prototype-only disposition.
- PCBKit project inventory identifies `pvooy7m2oxmlqdp6v` as the active Single Board Rev P project.
- Independently re-hashed active root files in the PCBKit project: `board.kicad_sch` SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `DESIGN.md` SHA-256 `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`. All three match the hashes in the previous audit; no design-file changes.

## Fresh mechanical check
- Explicitly selected active `board.kicad_pcb` because the project contains 148 PCB files/alternates.
- Enclosure check completed: **ALL 36 CHECKS PASS**.
- Board 240.0 x 200.0 mm, 1.6 mm thick. ASA base 245.7 x 205.7 x 14.1 mm and top 250.0 x 210.0 x 40.0 mm; both fit 256 x 256 x 256 mm printer envelope and are closed solids.
- Zero overlap across 10 placed components and 135 board solids; zero part-to-part overlaps.
- Minimum roof-to-Aavid 523002B00000G heatsink clearance 2.50 mm. JP1 clearances 3.60 mm to base / 4.20 mm to top. Display sightlines (8), ZIF access, keypad/keycap clearance, connectors, barrel plug, reset switch, four M3 heat-set inserts and M3 x 8 screws all pass.
- This is CAD/build validation only. Printed fit, dimensional tolerance, impact strength, ventilation/airflow and real thermal behaviour remain untested.

## Fresh thermal and power-integrity analysis
- Re-ran active-root `board.kicad_pcb` analysis at normal detail for heat and PDN.
- At 50 C still-air scenario, U10/ST L7805ABV dissipates 1.13 W; board directly beneath U10 reaches **93.2 C** (model reference 85 C). Modelled heatsink warmest outside surface is about 93 C. Total board dissipation 2.83 W. D1 board temperature 69.6 C; U6/MAX7219 66.4 C.
- +5 V at MAX7219 U6 peaks at **3.2 ohm at 37.6 MHz**, 1.9x the 1.64 ohm target. A modelled 152 mA load step corresponds to 487 mV. C29's 2.2 nF network resonates at 50 MHz; model notes 4.6 nH copper/package behind it. Nearest +5 V bypass distances include U13 28.4 mm, U3 13 mm, U9 10.8 mm, U1 9.39 mm, U8/U7 8.39 mm, U5 9.94 mm.
- A fast-detail solve also returned U10 98.4 C and +5 V 2.32 ohm at 100 MHz. The normal-detail solve is the primary reported result above; detail/grid settings differ, so do not combine these as one measurement.
- These are model predictions, not bench measurements. Keep thermal and PDN OPEN. First article requires logging U10/heatsink/case temperatures and measuring +5 V ripple at U6 under full eight-display load. The 50 C ambient assumption is deliberately severe; the regulator junction will be hotter than its board pad.

## Socket sourcing — no new qualified part
- Repeated PCBKit library search for a DIP-24 through-hole socket, 15.24 mm row spacing, 2.54 mm pitch and compatibility with the existing 0.80 mm finished holes.
- The nearest new result, Nextron 100-246-100-1001-00 (LCSC C2846071, extended, stock 0, catalogue US$0.361), claims DIP-24 / 15.24 mm / 2.54 mm but its actual KiCad footprint is `DIP-24_W8.89mm_SMDSocket_LongPads`: SMD pads, 8.89 mm row spacing. Rejected; do not use.
- Previously identified Mill-Max 115-43-624-41-001000 remains rejected: #0501 tail requires at least 0.864 mm finished hole, while the active board uses 0.80 mm.
- Mill-Max 110-44-624-41-001000 remains only a qualification lead, not approved: its datasheet states a 0.610 mm nominal mounting hole, but does not establish that a 0.80 mm finished hole gives acceptable solder retention. Catalogue price/stock snapshots are not delivered quotes. Do not promote it into BOM or change drill without written manufacturer confirmation.
- Keep CNC Tech 245-24-1-06 marked REJECTED — DO NOT BUY.

## Adapter and keycaps
- Current active design baseline from root DESIGN.md, schematic and README remains regulated 8 V DC preferred, 9 V fallback only after headroom/thermal review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No exact adapter SKU is qualified. Do not use 12 V or substitute a 5.5 x 2.1 mm plug.
- Key legends remain exactly 20 x 1U: 0–9, A–F, R, G, S, X. Yuzu remains the strongest quotation lead at an indicative US$1.10 per 1U (about US$22 base for 20 before shipping/tax), but written confirmation of MX-cross stem geometry, profile, exact legend proof and delivered Singapore price is still required. No keycap SKU or price is approved for BOM.

## Verification limitations and release
- PCBKit explicit `check` calls for the project returned transient “computer went away” errors in this run. An independent KiCad CLI check also exceeded the 20-second sandbox command limit. Therefore this run does **not** claim a fresh ERC/DRC pass. The last successful explicit active-root ERC/DRC remains the 14 Dec 08:18 SGT audit recorded in `REV_P_STATUS.md`: zero ERC, zero DRC violations, no unconnected pads; the comparator reports four intentional PCB-only mounting-hole footprints H1–H4.
- No PCB, schematic, enclosure source, BOM, supplier CSV, inventory checklist or workbook was changed. No orders, payments or irreversible external actions.
- Remaining blockers: qualified U5 socket; exact 8 V adapter; exact 20-key keycap proof/quote; 46/112 factory placements without LCSC/JLCPCB codes; factory placement/rotation preview; physical thermal, PDN ripple, clocks, UART, keypad, display, EEPROM timing/readback and printed enclosure tests.
- **Disposition: first-prototype engineering candidate only. Not approved for manufacture, production or turnkey assembly.**
