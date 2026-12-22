# Rev P fresh review — 22 Dec 2026, 13:17 SGT

## Active electrical project recheck
- PCBKit active electrical project: `pvooy7m2oxmlqdp6v`, root `board.kicad_sch` and `board.kicad_pcb`.
- Reran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` in the saved project.
- Result unchanged: **3 errors, 15 warnings**.
- SW21 schematic: B3F-1000 pins 1+3 are internally joined but assigned RESET_N and GND; pins 2+4 likewise assigned different nets.
- SW21 PCB: custom footprint land mapping is reversed for pads 2 and 3; checker recommends `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural`.
- H1–H4 are four board-corner mounting-hole footprints absent from the schematic; eleven same-net stacked-track warnings remain.
- No schematic, PCB, footprint or routing change was made. Correct the SW21 symbol/net/pad/copper as one controlled change, then rerun PCBKit check and KiCad ERC/DRC.

## Enclosure project separation confirmed
- Inspected PCBKit enclosure project `pd3g6keqbojt7i36j` files and machine-readable output.
- Its manifest and build output explicitly specify **PETG**; the saved build reports 28 checks passed.
- The thermal summary reports U10 board hotspot 91.8 °C against an 85 °C model reference, heatsink envelope 90 °C, PETG base 63 °C against a 70 °C reference.
- The separate GitHub ASA package is not this project. Do not print these PETG outputs as the current ASA case. Rebase the case on the active board and rerun fit, mechanical and thermal checks.

## Fresh sourcing check
### Yuzu custom keypad caps
- Current official custom pricing is US$1.10 per 1u for sets below 45u. Twenty 1u keys therefore cost **US$22** before shipping.
- Official shipping page states **US$15 to most destinations**, including Singapore as a generally under-one-week transit after dispatch; exact checkout country quote and any Singapore import charges remain unconfirmed.
- Custom sets accept 10+ keys, take up to 9 working days to produce, and receive a photo proof before dispatch.
- Fixed legend set remains `0–9, A–F, R, G, S, X`.
- Candidate total is **US$37 indicative**, not a final delivered quote or approved order line. Confirm the exact MX stem/profile and installed case clearance before approval.
- Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq

### B32 reset keytop
- Current Element14 Singapore listing for ARATAS B32-1260 shows S$0.519 before GST / **S$0.5657 including GST** at quantity 1; quantity 10 is S$0.5112 incl. GST. Listed stock: 1,000. Manufacturer standard lead time: 28 weeks.
- Datasheet identifies B32 keytops for B3F/B3FS/B3W tactile switches. Shape/colour and exact cap height still need selection and physical clearance check.
- Source: https://sg.element14.com/aratas/b32-1260/keycap/dp/6984927 ; https://www.aratas.com/eu-en/system/files/datasheet_pdf/A077-E1.pdf

### Adapter
- Fresh Singapore search did not find a fully qualified 8 V / >=1 A / centre-positive / 5.5 mm OD × 2.0 mm ID supply.
- SoundTeoh SPS-UK15 is a local regulated multi-voltage candidate at S$30.60, with 7.5 V and 9 V settings and 3.5 A maximum, but the listing does not establish that a supplied plug is 5.5 × 2.0 mm. Not approved.
- RS listings surfaced 7.5 V and 9 V adapters with 5.5 × 2.1 mm plugs; rejected for the current PJ-102A 2.0 mm centre pin.
- Sources: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-sps-uk15 ; https://sg.rs-online.com/web/p/ac-dc-adapters/2707400 ; https://sg.rs-online.com/web/p/ac-dc-adapters/2707401
- Continue current-limited bench-supply bring-up. Do not use a 2.1 mm plug in the 2.0 mm jack.

## Release and procurement disposition
- Release remains **HOLD — first-prototype candidate only; not production-approved**.
- No orders, payments, fabrication uploads or irreversible changes.
- No BOM, supplier order list, inventory checklist or workbook update: SW21, H1–H4, adapter connector/polarity, cap profile/proof and physical case clearance remain unresolved.
- Next: fix SW21 and validate; classify H1–H4 as mechanical-only in a controlled schematic/BOM update; reconcile ASA enclosure; qualify adapter plug/polarity; then update all procurement artifacts from one approved source list.
