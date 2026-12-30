# Rev P scheduled verification — 31 December 2026, 02:20 SGT

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

This run began from GitHub `main` at `4dd941a70ed23b9dea6485c535c8d94e9179bb46` (latest commit returned by the repository's commit search) and reopened the PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and separate enclosure project `pd3g6keqbojt7i36j`.

## Active schematic and PCB

A fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all` completed against the active PCBKit root:

- PCB: **1 hard error, 0 warnings**. The sole error is J1 `footprint_holes`: PJ-202AH leads require slots 3.50 × 1.00 mm (terminal 1) and 3.00 × 1.00 mm (terminals 2 and 3); active footprint drills are 1.60 × 1.00 mm on pads 1/2 and 1.00 × 1.60 mm on pad 3.
- Schematic ERC: **0 errors**.
- Enabled PCB DRC coverage: 41/41. Two project-policy checks are disabled (footprint-type mismatch and missing courtyard).
- Track-width coverage is partial: +5V_REG evaluated; VIN_PROTECTED is unresolved because its design current is not specified.
- Parts-set `far_from_pin` coverage is partial with **68 unresolved missing-card checks**. These are component-evidence/library gaps, not proof that 68 parts are unsourced.
- `pcbkit factory board.kicad_pcb --status --json` reports `{"state":"missing"}`: no current root factory package is registered for the active board.

The active PCB and schematic were not modified. The prior isolated PJ-202AH footprint trial remains non-qualifying: it introduced copper, hole-clearance, solder-mask and shorting conflicts. Do not substitute the larger footprint without a full local copper/mask/edge review and complete clean DRC.

## Current public sourcing check

- **J1 — Same Sky PJ-202AH:** DigiKey Singapore currently displays S$1.18 ex-GST (S$1.2862 with displayed GST) at quantity one and a 17-week manufacturer standard lead time; its stock count is a live snapshot and is not reserved. JLCPCB C7435395 is the same MPN but its listing says parts are held for PCBA and cannot be shipped separately. These listings do not qualify the PCB footprint. Sources: [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450), [JLCPCB C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395), [Same Sky datasheet rev 1.05, 24 July 2025](https://www.mouser.com/datasheet/2/1628/pj_202ah-3510324.pdf#page=2).
- **Adapter — AMPUL AM4262:** current supplier page lists €5.86 ex-VAT and in-stock, 8 V DC / 1 A / 8 W, centre-positive 5.5 × 2.1 mm plug, 1 m cable and IP22. The plug size and polarity match PJ-202AH nominally. The listing does not provide adequate measured loaded regulation/ripple evidence, nor a verified Singapore landed quote. Keep as a candidate only; first bring-up remains on a current-limited 8.0 V bench supply. Source: [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- **Keycaps — Yuzu custom:** current official pricing is US$1.10 per 1U below 45U; 20 × 1U gives US$22 base. Its shipping guide says US$15 to most destinations and 4–18 days after dispatch; Singapore is usually under a week after dispatch, but destination checkout/import charges remain unconfirmed. Custom production may take up to nine working days and includes photo approval before shipping. KAM/MX-cross is still a candidate, not a final selection: exact 20-legend artwork and installed stem/plate/case clearance are not approved. Sources: [Yuzu custom pricing](https://yuzukeycaps.com/custom-keycaps), [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping), [Yuzu FAQ](https://yuzukeycaps.com/faq).

## Enclosure and release records

The separate enclosure project's saved status still identifies dated PETG STEP/GLB/STL/3MF outputs and 28/28 CAD checks. Its U10 model hotspot remains 91.8 °C at 50 °C ambient against the stated PETG 70 °C softening reference. This is not physical thermal or fit validation; do not print. The PETG-versus-ASA decision and synchronization with the active PCB remain open.

The PCBKit project contains the canonical BOM, procurement addendum, pick/place records, release status and seven-sheet purchasing workbook. No purchasing quantities, workbook cells, BOM, order list, inventory checklist, Gerbers or enclosure geometry were changed in this run. No current factory package is registered for the active root board, so no manufacturing output is claimed as current.

## Next gates

1. Specify VIN_PROTECTED design current and complete the current-dependent track-width check.
2. Resolve the J1 slot/copper/mask/edge geometry on a disposable board and require a clean complete check before any active-board edit.
3. Close the 68 missing component-card evidence gaps and verify MPN, footprint and ratings.
4. Reconcile enclosure material/revision and perform physical fit and thermal validation before printing.
5. Test adapter regulation/ripple under representative load and confirm Singapore landed cost; approve keycap artwork/photo proof and physical clearance.

No purchases, payments, supplier contact, factory uploads, manufacturing submissions or print jobs were made.
