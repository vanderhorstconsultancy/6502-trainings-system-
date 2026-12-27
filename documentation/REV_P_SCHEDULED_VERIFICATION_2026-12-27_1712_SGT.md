# Rev P scheduled verification — 27 December 2026, 17:12 SGT

## Starting state reviewed

- GitHub repository: vanderhorstconsultancy/6502-trainings-system-, branch main; latest reviewed prior commit 33b46e5143345b9a35d812321e809f3002329349.
- Active PCBKit electrical project: pvooy7m2oxmlqdp6v; enclosure project: pd3g6keqbojt7i36j. Both saved statuses were read before checks.
- Recomputed active electrical source hashes:
  - PCB: b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1
  - Schematic: bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8
  - DESIGN.md: b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580
- No electrical source file was changed.

## Fresh native PCBKit check

Ran pcbkit check board.kicad_sch board.kicad_pcb --json --all in the active electrical project.
- Exit code 1; exactly one design error and zero design warnings.
- The single error is J1 (PJ-202AH) footprint hole mismatch. Current footprint BarrelJack_Pin2mm_PJ-202AH has 1.60 x 1.00 mm holes; checker identifies required lead envelopes 3.50 x 1.00 mm for lead 1 and 3.00 x 1.00 mm for leads 2 and 3.
- Schematic electrical check: zero errors and zero warnings.
- 68 not-in-the-set notices remain. These include existing manufacturer parts and do not mean all are missing purchases.
- Existing J1 pad centres/orientation were not changed. The suggested PCBKit footprint substitution is not promoted because prior temporary testing caused 17 DRC findings.

## Manufacturer evidence and J1

The current [Same Sky PJ-202AH datasheet, revision 1.05 dated 24 July 2025](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) confirms a 2.0 mm centre pin, 5.5 mm mating plug outside diameter, right-angle THT kinked terminals, and the manufacturer recommended PCB layout on page 2. It lists 5 A / 24 V ratings. The datasheet page advertises separate 3D-model and PCB-footprint resources, but this run did not retrieve a native CAD file. Do not claim native CAD has been obtained.

The J1 blocker remains a land-pattern engineering task: compare manufacturer recommended geometry with current pad centres, plated-slot dimensions, copper, mask and nearby nets, then run full DRC and physical insertion check. Do not alter the active footprint by guess.

## Fresh enclosure check

Read enclosure project files enclosure/out_active_20261227/manifest.json and report.json.
- PETG manifest and report exist; manifest SHA-256 99e518475dc6f80abaa32ca088134723f47813c996cfa42362e4be78da9168db; report SHA-256 07d7e8ad2f2f2bf1f511ba945d3fd9136f7b9f3b999929d2e15851c562fd55f5.
- Report lists 28 passed checks and zero failed findings.
- Base and top STEP/GLB files exist. Manifest describes the 240 x 200 x 1.6 mm board envelope.
- CAD-only result: no physical print, connector insertion, custom keycap, strength or thermal test has been performed. PETG versus older ASA package remains undecided.

## Current public sourcing recheck

- [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf), checked 27 Dec: exact connector geometry/specification source. [JLCPCB exact MPN listing C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395) identifies the correct part and shows indicative US$1.306 at qty 1 / 136 stock snapshot; its library stock is for PCBA and cannot be shipped separately. No new reliable DigiKey Singapore price snapshot was surfaced this run.
- [Yuzu current homepage](https://yuzukeycaps.com/), checked 27 Dec: advertises US$64 for a standard 65% custom set and themed mini kits from US$54. It does not publish a verifiable price for this exact 20-key custom layout. Prior US$22 base and US$37 delivered figures are withdrawn as current quotes. The site says custom caps are made to order, photo-approved and printed within 9 working days. KAM appears among themed-set profiles, but exact KAM availability in the custom 20-key builder is not established. Exact quote, MX cross stem, artwork proof, clearance and Singapore checkout/import cost remain open.
- AMPUL AM4262: no new reliable current price or electrical qualification evidence was surfaced this run. Retain as an unqualified nominal candidate only; ripple/regulation, safety documentation and Singapore landed cost remain open.
- Existing DS1-DS8 SC56-11EWA and R3 Yageo MPN external distributor routes remain in the procurement addendum. No substitute MPNs selected.

## Purchasing/manufacturing status

- Re-fetched GitHub workbook purchasing/6502_RevP_Order_and_Inventory.xlsx; it exists (blob SHA deb84f7c74b09a8c5cf0ab2bf2c8d4861125a0f0). It was not decoded or edited. Workbook-to-BOM/order/inventory reconciliation is not claimed.
- Fresh PCBKit project check confirms the active electrical sources and J1 blocker. No new Gerber or pick-and-place package was promoted: prior through-hole factory output remains blocked by J1 and 69 placement records needing preview.
- KiCad CLI custom-library configuration warnings remain unresolved from the last configured-library checks; no clean configured-library DRC/ERC sign-off.
- Y2 exact physical marking/output verification, adapter qualification, custom keycap proof/fit, archive refresh, and full workbook/order/inventory reconciliation remain open.

## Disposition

ENGINEERING CANDIDATE — FABRICATION HOLD. No PCB/schematic change, BOM quantity change, workbook edit, Gerber release, purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing was made. The only repository change this run is a verified correction to the keycap procurement estimate: the old US$22 estimate is no longer presented as current pricing.