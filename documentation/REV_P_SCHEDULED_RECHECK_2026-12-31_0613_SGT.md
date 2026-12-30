# Rev P scheduled engineering recheck — 31 December 2026, 06:13 SGT

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

This run reopened PCBKit Single Board Rev P (`pvooy7m2oxmlqdp6v`) and enclosure project (`pd3g6keqbojt7i36j`), inspected current project status and files, and ran native KiCad and PCBKit checks. GitHub `main` was at `536c834792fb2334bf610c62ad1d253104218c51` before this report.

## Active schematic and PCB

The authoritative PCBKit root files remain unchanged. A fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all` reports:

- PCB: **1 hard error, 0 warnings**. The sole error is J1 `footprint_holes`.
- Schematic: **0 native electrical errors, 0 warnings**.
- Enabled PCB DRC coverage: **41/41**.
- VIN_PROTECTED track-width evidence: partial; its maximum design current is not specified.
- Component-card/pinout evidence: **68 unresolved**.
- Supply-rating evidence: **14 unresolved**, including VIN_PROTECTED/U10 missing voltage evidence.
- Factory package status: `{"state":"missing"}`.

Independent KiCad 10.0.9 CLI checks were also run. The PCB DRC reports **0 unconnected pads and 0 footprint errors**, but emits **22 warnings** because the custom `parts` footprint library is not considered enabled in the CLI configuration. Schematic ERC reports **0 electrical errors and 23 footprint-link warnings** for the same custom library. Copying the project's `fp-lib-table` and `sym-lib-table` into a temporary KiCad user configuration did not remove these warnings. Treat these as unresolved KiCad library-configuration warnings, not as a clean configured-library sign-off. They are distinct from the native PCBKit result.

J1 is the local footprint `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`, linked on the board as `parts:BarrelJack_Pin2mm_PJ-202AH`. It is not the old PJ-102A footprint, but its hole geometry was retained from the PJ-102A pattern. Current pad centres and nets are:
- Pad 1: (225.0, 175.0) mm, VIN_RAW, drill 1.60 × 1.00 mm.
- Pad 2: (219.0, 175.0) mm, GND, drill 1.60 × 1.00 mm.
- Pad 3: (222.0, 179.7) mm, switched contact intentionally unconnected, drill 1.00 × 1.60 mm.

Same Sky PJ-202AH datasheet revision 1.05, dated 24 July 2025, page 2, specifies recommended plated slots: terminal 1 1.00 × 3.50 mm, terminals 2 and 3 1.00 × 3.00 mm. The existing holes are not qualified. A previous isolated replacement-footprint trial created copper, clearance, solder-mask and shorting findings; no trial geometry was copied into the active board. [Manufacturer mechanical drawing](https://www.sameskydevices.com/product/resource/pj-202ah.pdf#page=2).

## Enclosure and manufacturing

The enclosure project's root PCB and schematic source hashes remain the same as the active Single Board project:
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

The saved `enclosure/out_active_20261227/report.json` reports 28 CAD geometry checks, including closed solids, printer-bed fit, board clearances, display sight lines, ZIF access, keycap envelope, barrel plug access and insert/screw geometry. The base and top are each closed solids and fit a 256 × 256 × 256 mm build volume. This report does not bind the exports to the current source hashes and is not a physical fit test.

Thermal warning remains: U10 modelled hotspot 91.8 °C at 50 °C ambient versus an 85 °C model limit; PETG base 63 °C versus the cited 70 °C softening reference. Do not print. PETG versus ASA and physical thermal/fit validation remain open.

## Current public sourcing snapshot (31 December 2026)

- **J1 — Same Sky PJ-202AH:** DigiKey Singapore listing shows S$1.18 ex-GST / S$1.2862 including displayed GST at quantity one, with 17-week manufacturer standard lead time and a stock snapshot of 33,547. The part is active, 5 A, 24 VDC, 2.00 mm actual centre ID and 5.50 mm outer diameter. This does not qualify the PCB footprint or guarantee delivery. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- **Adapter — AMPUL AM4262:** current supplier page shows €5.86 ex-VAT, in stock, 8 V DC/1 A/8 W, centre-positive 5.5 × 2.1 mm, 1 m cable, IP22. The page displays shipping from €2.05 to selected Czech delivery methods; this is not a Singapore landed quote. Loaded regulation/ripple, thermal behaviour and safety-document review remain unqualified. Use a current-limited 8.0 V bench supply for first bring-up. [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- **Keycaps — Yuzu custom:** official pricing currently states US$1.10 per 1U for sets below 45U; 20 × 1U = **US$22**. Standard shipping is US$15 to most destinations; Singapore is usually under a week after dispatch, with published general delivery range 4–18 days. Custom production may take up to nine working days, followed by photo approval. Singapore-specific checkout cost and any import charges remain unconfirmed. KAM profile, MX-cross fit, the 20 legends and installed clearance are still candidates, not approved. [Yuzu custom pricing](https://yuzukeycaps.com/custom-keycaps) · [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping) · [Yuzu compatibility FAQ](https://yuzukeycaps.com/faq).

## Records and next gates

The canonical BOM, procurement addendum, pick/place files, order quantities, inventory records and seven-sheet workbook were not changed. No Gerbers or factory package were generated or submitted. No PCB, schematic or enclosure geometry was changed.

Next gates:
1. Specify VIN_PROTECTED maximum design current and complete current-dependent track-width/supply-rating checks.
2. Redesign J1 locally in a disposable board, preserving pad/net intent while meeting manufacturer slot geometry and passing copper, annular-ring, solder-mask, edge, enclosure and full native DRC checks.
3. Resolve the KiCad CLI custom-library configuration warnings and close the 68 component-card and 14 supply-rating evidence gaps.
4. Bind enclosure export provenance to exact source hashes, resolve thermal/material concerns and physically validate fit/temperature before printing.
5. Qualify AM4262 under load and obtain a Singapore delivered quote; approve keycap artwork and physical fit.

No orders, payments, supplier contact, factory uploads, manufacturing submissions or print jobs were made.
