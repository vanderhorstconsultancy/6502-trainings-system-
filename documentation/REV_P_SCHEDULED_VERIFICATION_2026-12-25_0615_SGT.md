# Rev P scheduled verification — 25 December 2026, 06:15 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Source and project review
- Queried GitHub repository `vanderhorstconsultancy/6502-trainings-system-` and PCBKit project list before work.
- GitHub `main` latest commit at start of this run is `c85ca10e0e5b6a0133298195252378da026ace5f` (21:14:42 UTC, 25 Dec Singapore time), not the `6fa38935...` starting SHA stated in the prior 05:13 report. The earlier report's claimed starting HEAD therefore did not match the repository history returned by GitHub.
- Reopened authoritative PCBKit single-board project `pvooy7m2oxmlqdp6v` and read its saved status.
- Re-read `manufacturing/RELEASE_STATUS.md` and `release/05_purchasing/README.md`. Purchasing workbook and source CSVs exist in the GitHub release tree; `purchasing/` is the canonical editable source. Seven U5-related workbook cells remain discrepant; no binary workbook was overwritten.

## Fresh active-root native check
Command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all` (exit 0).
- Errors: **0**.
- Warnings: **4**, exactly the intentional board-only mounting-hole footprints H1–H4.
- Schematic findings: **0**.
- SHA-256 schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- SHA-256 PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- SHA-256 project: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.
- The 69 `not_in_the_set` messages are parts-catalogue/MPN coverage gaps, not electrical errors.

## Manufacturing and placement
- Reconfirmed the 05:13 dated factory candidate contains 112 electrical BOM references grouped into 81 BOM lines and 116 placement rows with `--through-hole`.
- Placement rows comprise 113 top and 3 bottom; bottom-side placements include C14, C31 and C32. All four H1–H4 mechanical mounting holes are additional to the 112 electrical references.
- The 116-row export is not approved: 74 placements remain flagged for visual review, H1–H4 are not classified in the schematic BOM, and many THT parts have no factory code. The previous default factory command without `--through-hole` emitted zero placements and must not be used as a placement release.
- Attempted to render a full-board 3D preview. Rendering completed, but the image-inspection handoff did not return a view in this run; therefore no placement is marked visually approved. No manufacturing files were promoted.

## Fresh public sourcing check
- [Element14 Singapore exact Kingbright SC56-11EWA](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441) appears in the current Kingbright listing at S$2.570 ex-GST (S$2.8013 incl. GST) at 1+, S$2.050 ex-GST (S$2.2345 incl. GST) at 10+, S$1.880 ex-GST (S$2.0492 incl. GST) at 25+. Planning totals: 8 at 1+ = S$22.4104 incl. GST; 10 at 10+ = S$22.345 incl. GST, before delivery. The listing search result did not establish an exact current stock count for SC56-11EWA; prior counts are not treated as current.
- [Ktechs White on Black with Sublegends](https://ktechs.store/collections/workshopkeycaps/products/white-on-black-with-sublegends-keycaps) currently lists S$35 and Cherry profile/PBT, 143 keys. The listed language sublegend variants do not prove the exact required 20 labels (0–F, R, G, S, X) or that the exact 20 selected caps are 1U/MX-cross. It is a possible local inspection candidate, not an approved substitute.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) remains the better path for exact 20 custom 1U legends at US$1.10 each below 45 units (US$22 base). Exact Singapore checkout/shipping, final profile, MX stem and photo proof remain unconfirmed.
- [Jex 8 V / 1 A adapter listing](https://www.jex-electronics.com/pa8v1a.html) is out of stock and has a 5.5 × 2.1 mm plug. It is explicitly rejected for the 5.5 × 2.00 mm PJ-102A jack. No exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm adapter was qualified. Continue current-limited bench-supply bring-up.

## Other gates
- U5 socket candidate conflict and physical sample/body clearance remain unresolved; preserve existing 0.80 mm drill and procurement hold.
- Enclosure project remains hash-mismatched to the active PCB. Saved STEP/STL/GLB outputs are historical; no rebuild or qualification was performed.
- Adapter and keycap final proofs remain open.
- No schematic, PCB, BOM quantity, order list, inventory row, workbook, Gerber release, placement release or enclosure output changed.
- No orders, payments, external quote uploads, fabrication submissions or paid print jobs.
