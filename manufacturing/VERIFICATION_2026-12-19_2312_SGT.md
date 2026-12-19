# Rev P sourcing and project status refresh — 19 December 2026, 23:12 SGT

This is a fresh public-listing review and project-state check, not a supplier quotation or purchase approval.

## Project identity and verification boundary

- Designated PCBKit source: `pvooy7m2oxmlqdp6v` — “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- PCBKit also contains separate copies `pd3g6keqbojt7i36j` (3D-printed case) and `pznub46agzekyzja2` (TTL 0.20 mm release candidate). They are not promoted or reconciled.
- The saved source's last recorded engineering report is `manufacturing/VERIFICATION_2026-12-19_2015_SGT.md`. It records unchanged active schematic/PCB hashes, KiCad 10.0.9, ERC 0 errors / 23 warnings and DRC 0 unconnected / 0 footprint errors / 22 warnings. Warnings concern project-local footprint-library registration and the blank R11 footprint identifier.
- On this run PCBKit project inventory and saved view were read. The authoritative computer was asleep; an open request started it, but subsequent view and shell attempts still reported startup in progress. No new live schematic, PCB, enclosure or manufacturing inspection was possible. The 20:15 report remains the last actual KiCad check; it is not represented as a fresh pass here.

## U5 — E-TEC LOP-624-S083-95

- RS Singapore's listing remains “currently unavailable” and says RS intends to remove it from range: https://sg.rs-online.com/web/p/dil-sockets/6154967.
- Enrgtech's UK listing says pre-order, asks for lead-time confirmation and shows £5.05 each for 18 (£90.90 ex VAT): https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95.
- Enrgtech's US listing shows US$6.95 each at 18 and simultaneously displays “Pre-order” / “not in stock” wording: https://us.enrgtechglobal.com/product/dil-sockets/ET14136318/lop-624-s083-95.
- No confirmed physical stock, Singapore delivery, lead time or landed quotation was found.
- Geometry remains supported by the manufacturer's catalogue and the existing 0.80 mm drill. Keep U5 on HOLD; do not alter the footprint or treat either displayed price as an approved landed price.

## Keycaps — updated profile guidance

- Yuzu's current custom page lists US$1.10 per 1U below 45U. Twenty 1U caps therefore cost US$22. PBS adds US$0.10 per unit, making the 20-key PBS option US$24.
- Yuzu's shipping page says US$15 to most destinations, with exact destination price calculated at checkout. Singapore is usually under a week after dispatch; the general reported range is 4–18 days after dispatch. Production takes up to 9 working days and customs/import fees may apply outside its prepaid-duty destinations.
- Pricing pages: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping.
- Yuzu's FAQ describes Cherry as the common, low sculpted profile; KAM and PFF as uniform-height alternatives; PBS as taller and flat/uniform. It says PFF is the low-profile option compatible with both standard MX and specified low-profile switches; Cherry, KAM and PBS can collide with low-profile switch housings. FAQ: https://yuzukeycaps.com/faq.
- For the project's conventional Cherry MX2A switch choice, Cherry is the conservative familiar profile candidate, but actual switch/keycap compatibility and stem fit still need supplier confirmation and physical validation. This is a recommendation, not user approval.
- Legends remain `0–9, A–F, R, G, S, X`. The full 20-key artwork and photo proof remain outstanding.
- Indicative totals before Singapore-specific checkout/import adjustments: standard/Cherry profile US$37 including typical US$15 shipping; PBS US$39. Neither is a confirmed delivered price or approved order.

## Power adapter

- Requirement remains regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for the CUI/Same Sky PJ-102A.
- PJ-102A manufacturer data confirms 2.0 mm centre pin, 5.5 mm mating plug diameter and 2.5 A jack rating: https://www.cuidevices.com/ (PJ-102A datasheet; see also https://www.alldatasheet.com/html-pdf/819426/CUI/PJ-102A/114/2/PJ-102A.html).
- This run did not verify an exact Singapore-stocked 8 V adapter. 5.5 × 2.1 mm and 5.5 × 2.5 mm plugs remain rejected. Use the current-limited 8 V bench supply for first bring-up; do not use 12 V.

## Release and records

No schematic, PCB, enclosure, Gerber/drill/placement output, BOM quantity, supplier order CSV, inventory ownership or workbook was changed. No orders or payments were made. Existing thermal/PDN model concerns and workbook synchronization discrepancy remain open as recorded in the 20:15 report.

**Disposition: first-prototype candidate only; not production-approved or turnkey-assembly-ready.**
