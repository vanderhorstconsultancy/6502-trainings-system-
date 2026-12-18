# Rev P active verification — 19 December 2026

## Source and checks
- Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P) and GitHub `main` before work. GitHub head before this record: `a45cb5688fed3dd7b913f4ca125f1bd300a4936f`.
- Active PCBKit root source hashes:
  - `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb980212dd0427`
  - `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- Explicit schematic check: no syntax problems; ERC reports no violations.
- Explicit PCB check: no syntax problems; DRC reports no violations and nothing unconnected. The wrapper reports four additional PCB-only footprints H1–H4 at the board corners; these are the intentional mounting holes, not connected-pad mismatches.
- Active-board enclosure check (explicitly selecting `board.kicad_pcb`): all 36 checks pass. Board 240 × 200 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm. Both printed parts fit a 256 mm printer envelope. Largest modelled overlap 0.0000 mm³; minimum roof-to-Aavid 523002B00000G heatsink clearance 2.50 mm. ZIF access, eight display sightlines, J3/J4/JP1 access, 1U keycap clearance, barrel-plug access and M3 inserts/screws pass. CAD-only: physical fit, strength, airflow and thermal performance are not proven.
- Existing enclosure outputs are present: base/top STL, STEP, 3MF plates and build/report manifests. This run used check-only and did not regenerate them.
- Existing fabrication ZIP was not regenerated in this run. The latest previously recorded export remains dated 18 Dec and its 112/112 coordinate/rotation/side CPL comparison is historical evidence, not a new export or factory visual polarity approval.

## Thermal and power integrity model refresh
- Fresh normal-detail PCBKit heat and PDN analysis on the active root PCB:
  - U10 L7805 board-under-part temperature: 93.2 °C in the 50 °C still-air scenario, with 1.13 W dissipated; model reference limit 85 °C. Modelled heatsink exterior is about 93 °C.
  - +5 V at MAX7219 U6: impedance peak 3.2 Ω at 37.6 MHz against 1.64 Ω target (1.9×); modelled 152 mA step response 487 mV.
  - PDN model also flags long decoupling paths at U1, U3, U5, U7, U8, U9 and U13.
- These are simulation outputs, not measurements. Retain the first-prototype evaluation decision, but measure regulator/heatsink/case temperatures and U6 +5 V ripple under full display load before extended operation.

## Sourcing recheck
- U5 E-TEC LOP-624-S083-95: manufacturer catalogue evidence describes the 24-way, 2.54 mm pitch / 15.24 mm row socket and standard Ø0.8 mm PCB holes; the catalogue drawing identifies the 0.75 mm solder-tail dimension. This supports retaining the existing 0.80 mm drill. RS Singapore currently lists the part unavailable and says it may be removed from range. Enrgtech lists pre-order pricing of US$6.95 each at 18, with a stated two-week dispatch estimate on its US page, but the UK listing states pre-order and asks to confirm lead time; neither is a confirmed Singapore landed quotation. Keep U5 commercially on HOLD. Sources: https://www.e-tec.cn/documents/catalogs/IC-10.pdf ; https://sg.rs-online.com/web/p/dil-sockets/6154967 ; https://us.enrgtechglobal.com/product/dil-sockets/ET14136318/lop-624-s083-95
- Yuzu custom keycaps: current published price US$1.10 per 1U below 45u; 20 × 1U = US$22. Published shipping is US$15 to most destinations, so US$37 is indicative only, before exact Singapore checkout/import charges. Up to 9 working days production; custom sets receive photo approval before shipping. The current page does not establish that a specific artwork/proof has been prepared or approved. Required legends: 0–9, A–F, R, G, S, X. Confirm Cherry/MX-cross stem, profile and all 20 legends in the proof before purchase. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq
- Adapter: no verified Singapore-stocked regulated 8 V DC, at least 1 A, centre-positive supply with the exact 5.5 mm OD × 2.0 mm ID plug was found. Reject 5.5 × 2.1 mm and 5.5 × 2.5 mm substitutes. Keep adapter HOLD and use the current-limited bench supply for first bring-up.

## Purchasing and release disposition
- No source, PCB geometry, schematic, BOM quantity, inventory ownership, workbook, supplier order list or approval status was changed. No order/payment or irreversible external action.
- The manufacturing export is bare-board/manual sourcing only: previous export records show 46 of 112 placements without JLCPCB/LCSC codes. Factory rendered placement/polarity preview remains required.
- First-prototype tests still required: L7805/heatsink/case temperature, U6 rail ripple at full display load, CPU and ACIA clocks, UART levels, keypad, MAX7219 and EEPROM CE/OE/WE timing and full-image readback.
- **Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**
