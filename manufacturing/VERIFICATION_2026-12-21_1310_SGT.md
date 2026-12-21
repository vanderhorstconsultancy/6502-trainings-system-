# Rev P native PCBKit verification — 21 December 2026, 13:10 SGT

## Source identity

- GitHub `main` was reopened at HEAD `f6cc4208d3b0a428efc28f62de62ddf25a63bacb`.
- Active electrical source remains PCBKit project `pvooy7m2oxmlqdp6v`, root `board.kicad_pcb`, `board.kicad_sch`, `DESIGN.md`.
- Current live SHA-256: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; DESIGN `b1dad65ec93ebda1180e29e875fc72ab8904b8bb170e8cb9f78ac7b505dbef6a`. These match the previously recorded live PCBKit source hashes.
- The separate enclosure project `pd3g6keqbojt7i36j` remains the saved case project. Its saved STL, 3MF, STEP and GLB exports are present; the current shell contains `out/report.json` with the prior 28-check report, not the older 36-check case snapshot described in some earlier notes. No fresh rebuild or physical test was performed.

## Fresh KiCad CLI checks

- KiCad CLI 10.0.9: schematic ERC exit 0 with 23 footprint-library configuration warnings; PCB DRC exit 0 with 22 footprint-library configuration warnings, zero unconnected pads and zero footprint errors.
- These CLI reports do not establish the PCBKit schematic-part semantic checks or factory package acceptance.

## Fresh native PCBKit parity and factory checks

- `pcbkit check board.kicad_sch board.kicad_pcb --json --all` exits 1.
- PCB findings: **one error** — SW21's active custom footprint has factory land numbering reversed at pads 2 and 3 relative to the PCBKit canonical B3F-1000 part footprint. The same check reports four intentional schematic-absent mechanical holes H1–H4 and 11 stacked-track warnings.
- Schematic findings: **two errors** — the PCBKit B3F-1000 part card models pins 1/3 as internally joined and pins 2/4 as internally joined, while the schematic assigns RESET_N and GND across each pair. This is a part-card semantic conflict with the reset-switch representation. It must be resolved using a verified switch model/pin-pair interpretation; do not arbitrarily merge RESET_N and GND or alter the electrical nets.
- `pcbkit factory board.kicad_pcb --through-hole` generated a local review package only (no quote, upload, fabrication or purchase). It exits 1. It reports 112 BOM references / 81 grouped kinds and 116 THT-inclusive placement rows. It blocks on the SW21 land error and H1–H4 missing from the schematic BOM.
- Factory package also identifies zero-stock JLCPCB codes for resistor network R3/R5/R6/R7/R8/R9/R10/R11 and DS1–DS8 (as reported by the parts catalogue at this run), plus 46 references without LCSC numbers. This is not a turnkey assembly package; through-hole parts and manually sourced components remain.
- Factory preview/polarity review has not been performed.

## Procurement recheck

- Yuzu's current public custom-keycap page prices sets below 45 units at US$1.10 per 1U. Twenty 1U Cherry-profile caps calculate to US$22. Shipping guide lists US$15 to most destinations and says Singapore is usually under a week after dispatch; custom production may take up to nine working days. Indicative amount US$37 before local import/tax charges. Exact Singapore checkout, final 4×5 legend artwork, and physical MX-stem fit are still unapproved. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping (checked 21 Dec 2026).
- Mouser's live B3F-1000 listing shows S$0.462 each at quantity one and 28,002 stock at time checked. This is a current supplier alternative, not a BOM substitution or purchase approval: https://www.mouser.sg/en/ProductDetail/Omron-Electronics/B3F-1000 (checked 21 Dec 2026).
- Exact regulated 8 V DC, >=1 A, centre-positive supply with 5.5 mm OD × 2.00 mm ID plug remains unqualified. Do not substitute 2.1 or 2.5 mm inner-diameter plugs.
- U5 24-pin socket remains unqualified against the active 0.80 mm drill until manufacturer post diameter / recommended finished hole is confirmed.

## Release disposition

- **HOLD: do not submit the current factory package.** New native semantic errors are now recorded in addition to the known factory issues.
- Required next work: reconcile the B3F-1000 part-card contact-pair semantics with the schematic, then validate SW21's physical orientation/continuity and canonical factory pad mapping; classify H1–H4 as mechanical no-fit for the factory deliverables; rerun native checks and regenerate/inspect the factory preview.
- Source archive still requires refresh and reassembly against the current live root hashes; do not use the stale multipart archive as the authoritative editable source.
- Physical first-article thermal/ripple, clock, UART, keypad, display, EEPROM and enclosure-fit/strength tests remain outstanding.
- No schematic, PCB, BOM quantity, inventory ownership, workbook or purchasing approval was changed. No order, payment, quote upload, fabrication submission or paid print job was made.

**Disposition: first-prototype candidate only; not production-approved, and current factory package is blocked.**
