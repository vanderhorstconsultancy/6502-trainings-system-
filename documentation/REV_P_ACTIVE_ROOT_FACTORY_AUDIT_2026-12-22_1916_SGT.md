# Rev P active-root and factory verification — 22 December 2026, 19:16 SGT

## Baseline
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest reviewed GitHub main commit before this report: `dbc8c5c0a90831a1de7e4be49fb39ca94f0a3241`.
- Authoritative PCBKit project: `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Root source hashes unchanged: `board.kicad_sch` SHA-256 `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.

## Fresh native checks
- PCBKit semantic check: **3 errors / 15 warnings**. SW21 has two `joined_apart` errors: B3F-1000 internal contacts are pins 1+3 and 2+4, while the active schematic separates each pair across RESET_N and GND. One `footprint_lands` error: custom `PB_OMRON_B3F-1000` swaps pads 2 and 3 against the canonical part land mapping. Four warnings are board-only mounting holes H1–H4; eleven are short overlapping same-net track segments. No schematic, footprint, net or copper edits were made.
- KiCad CLI 10.0.9: ERC **0 errors / 23 warnings**; DRC **0 errors / 22 warnings / 0 unconnected pads / 0 footprint errors**. All reported warnings are local `parts` footprint-library configuration/lookup warnings in this sandbox, not a warning-free target-workstation sign-off.
- Local factory generation with through-hole placement produced a 2-layer, 1.6 mm package, Gerber/drill ZIP, **112 BOM references across 81 kinds**, and **116 placement rows**. 42 placements use factory-footprint orientation; **74 need visual placement/rotation review**. Factory package is blocked by the SW21 land-map error and H1–H4 footprints missing from the BOM. No factory preview, quote or upload was submitted.

## Newly surfaced sourcing blockers
- DS1–DS8: Kingbright SC56-11EWA, 0.56-inch red common-cathode displays, LCSC C6671987. The factory parts check reported **0 stock** for this part. No replacement is qualified. Any alternative must match digit height, colour, common-cathode pinout, body dimensions, footprint and optical/brightness expectations.
- R3: Yageo MFR-25FTE52-63K4, 63.4 kΩ, 1%, LCSC C1371014. The factory parts check reported **0 stock**. Any alternative must preserve resistance, tolerance, power rating and through-hole lead spacing.
- These are factory-part availability findings, not proof the manufacturer parts are discontinued or unavailable from all distributors. Keep current MPNs in the design until substitutes are fully qualified.
- Current public Yuzu custom keycap pricing: US$1.10 per 1U below 45U; 20 keys = US$22 plus US$15 shipping to most destinations (indicative US$37; exact Singapore checkout/import charges remain unconfirmed). Production up to nine working days and photo approval before shipping. KAM remains a candidate only; exact 20-legend proof and installed case/adjacent-key clearance remain open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping.
- Adapter search remains unresolved. SoundTeoh SPS-EU8 is S$20.40 / five listed in stock but only outputs 3/5/6/9/12/15 V; SPS-UK15 is S$30.60 / 15 listed in stock but outputs 5/6/7.5/9/12/13.5/15 V. Both product pages omit exact interchangeable tip dimensions and polarity. Neither is an 8 V candidate. Continue first power-up with the documented current-limited 8.0 V bench supply; do not force a 5.5 × 2.1 mm plug into the PJ-102A 5.5 × 2.0 mm jack. Sources: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1 and https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-sps-uk15.

## Enclosure and release
- Separate PCBKit case project remains the older PETG artefact (28 checks, modelled U10 hotspot 91.8 °C vs 85 °C reference), not the separate GitHub ASA package. Do not use PETG outputs as the current ASA print package. Printed fit, strength and thermal performance remain unverified.
- BOM, procurement addendum, inventory, order lists and workbook were not edited because no safe MPN/quantity/price substitutions or H1–H4 BOM policy have been approved.
- PCBKit `DESIGN.md` and `manufacturing/RELEASE_STATUS.md` received this dated addendum. No electrical source or manufacturing release files changed.
- No orders, payments, supplier submissions or manufacturing uploads.
- **Disposition: FABRICATION HOLD.** Next tasks: coordinated SW21 symbol/footprint/net/copper correction; decide/document H1–H4 as mechanical-only BOM exceptions; review 74 factory placement rows and SW21 pin-1 orientation; qualify display/resistor replacements if assembly is desired; rebase and validate ASA enclosure; obtain keycap proof and adapter plug/polarity evidence; then reconcile purchasing records.
