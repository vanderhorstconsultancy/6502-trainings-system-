# Rev P scheduled verification — 22 December 2026, 17:14 SGT

## Active schematic and PCB

- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`; active root files remain `board.kicad_sch` and `board.kicad_pcb`.
- Re-ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **3 errors / 15 warnings**. Schematic: 2 SW21 `joined_apart` errors. PCB: 1 SW21 `footprint_lands` error, 4 extra-footprint/mounting-hole warnings, 11 stacked-track warnings. Exit status 1.
- Active source SHA-256 remains schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- SW21 schematic symbol is `parts:PB SPST 12NO-34NO`; its current pin-pair semantics conflict with the B3F-1000 internal pairs (1+3 and 2+4). PCB custom footprint still has a pad-land mapping error. No symbol, footprint, net or copper edit was made.

## Keypad fit — new measured result

- Used KiCad `pcbnew` to read the actual active PCB switch-centre coordinates for SW1–SW20.
- X columns: 120.00, 139.05, 158.10, 177.15 mm. Y rows: 108.00, 127.05, 146.10, 165.15, 184.20 mm. Thus the complete 4×5 switch grid is exactly **19.05 mm pitch** in both axes.
- CHERRY's official MX2A Black datasheet identifies MX2A-11NW as the **5-pin PCB-fixing** variant. Yuzu's current KAM profile page specifies an MX cross stem, standard MX spacing, uniform 9.05 mm height and PBT construction. Its profile guide states Cherry, KAM and PBS fit standard-height MX-style switches at 19.05 mm spacing.
- Therefore Yuzu KAM is now a **dimensionally and stem-family compatible candidate** for the active grid and provisional CHERRY MX2A-11NW switches. This does not prove clearance against the plate, case, adjacent caps, or the user's final artwork. The 20 required legends remain `0–9, A–F, R, G, S, X`.
- Yuzu custom pricing is currently US$1.10 per 1u below 45u: **US$22 base for 20 keys**. Its shipping guide says US$15 to most destinations, exact country total at checkout; production up to 9 working days and photo approval before dispatch. Singapore landed total remains unconfirmed.
- Sources: https://www.cherry.de/fileadmin/media/Industrial/Switch/MX_BLACK/Data_sheet_MX2A_Black.pdf ; https://yuzukeycaps.com/guides/keycap-profiles/kam ; https://yuzukeycaps.com/guides/keycap-profiles ; https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping

## Adapter search — still no qualified SKU

- SoundTeoh SPS-EU8: current product page S$20.40, 5 listed in stock, regulated, 1.5 A max; selectable 3/5/6/9/12/15 V (no 8 V). Tip size and output polarity are not stated.
- SoundTeoh SPS-UK15: product page says S$30.60 and 15 in stock, but the collection page reports sold out. Its outputs are 5/6/7.5/9/12/13.5/15 V (no 8 V); tip size and polarity are not stated. Treat availability as conflicting.
- Robot R Us 9 V / 1 A DC candidate is centre-positive but specifies 5.5×2.1 mm; rejected because the PJ-102A requires a 2.0 mm centre pin.
- Unicell 9 V / 1 A candidate is AC/AC (not DC) and has a 5.5×2.5 mm plug; rejected.
- No exact regulated 8 V DC, ≥1 A, centre-positive 5.5×2.0 mm adapter was verified. The user's existing first-power plan remains **8.0 V current-limited bench supply**; adapter sourcing does not block bench bring-up.
- Sources: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1 ; https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-sps-uk15 ; https://soundteoh.sg/collections/ac-dc-adaptor ; https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector ; https://www.battery.com.sg/product/ac-9v-1a-ac-ac-adapter-voltage-converter

## Enclosure and disposition

- Separate PCBKit enclosure project remains PETG, with 28 geometry checks and a modelled U10 hotspot of 91.8 °C against an 85 °C reference. It is not the GitHub reinforced ASA artefact; no rebase was performed.
- Disposition remains **FABRICATION HOLD — first-prototype engineering candidate only**. Remaining gates: SW21 symbol/footprint/net/copper correction and native pass; H1–H4 treatment; 11 stacked-track warnings; factory preview/placement review; ASA enclosure reconciliation and physical fit/thermal checks; keycap proof and clearance; physical electrical first-article testing.
- No schematic, PCB, BOM, order list, inventory checklist, workbook or enclosure source was changed. No orders, payments, quote requests or manufacturing submissions were made.
