# Rev P scheduled verification — 2 January 2027, 16:19 SGT

## Source and repository review

Reopened PCBKit project **6502 Hexadecimal Microcomputer Trainer — Single Board Rev P** and GitHub repository `vanderhorstconsultancy/6502-trainings-system-` on `main`.

Active source SHA-256:
- `board.kicad_pcb`: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

No electrical source was changed.

## Fresh native check

A new `pcbkit check board.kicad_pcb --json --all` completed:
- 0 errors
- 2 warnings
- 41 enabled DRC checks evaluated in the current project record

The two warnings are non-blocking native design warnings; the check does not establish configured KiCad library sign-off. The VIN_PROTECTED continuous-current bound remains unspecified, so current-dependent track/protection qualification is still incomplete. The saved broader component-card, pinout and supply-rating evidence gaps remain open.

## Manufacturing package regenerated locally

Before regeneration, `pcbkit factory board.kicad_pcb --status --json` reported `missing`. I regenerated the local package without `--quote`, upload or external submission. The subsequent status reports `current`.

- 2-layer rigid board, 1.6 mm nominal thickness.
- Gerber ZIP SHA-256: `cbbe713ac700a28a1e6c6a70acfad256c4a37b13dc44ad0f9395f1b1abca055c`
- ZIP integrity: `unzip -t` passed, no compressed-data errors.
- BOM: 112 component references, 81 grouped lines.
- Placement CSV: header only, **zero automated placements**. All 112 fitted parts are through-hole and remain hand-solder items; this is not an assembled-board package.
- Factory report: 45 references lack factory numbers. Current report calls out R3, DS3 and DS4 as zero-stock in the checked factory catalogue. Do not carry forward the older nine-entry count without a fresh catalogue snapshot.
- The factory package is local and current against the active board. No factory quote was requested and no files were uploaded to JLCPCB.

This corrects the previous run's status: the factory package was not registered at the start of this run, but it is now regenerated and registered as current.

## Sourcing refresh

- **AMPUL AM4262:** current accessible product listing still shows €5.86 excluding VAT and in-stock status. Published output is 8 V DC / 1 A / 8 W, centre-positive, 5.5 × 2.1 mm, 1 m cable, IP22. This is nominal compatibility only; loaded regulation, ripple/noise, relevant safety evidence and Singapore landed cost remain unqualified. Continue first bring-up with a current-limited 8.0 V bench supply. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- **Yuzu custom keycaps:** current pricing is US$1.10 per 1u below 45u, so 20 keys have a US$22 base arithmetic cost. Standard shipping is US$15 to most destinations; Singapore usually takes under a week after dispatch, but exact Singapore checkout cost and import charges remain destination/checkout-dependent. Custom sets take up to 9 working days and require photo approval. Profile, artwork, MX-stem/plate/case clearance and final checkout are not approved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq

## Purchasing and enclosure

No BOM quantities, order lines, inventory quantities or workbook cells were changed. The seven-sheet workbook and all parallel purchasing records have not been reconciled byte-for-byte against this regenerated package in this run. The S$250 total project budget remains unproven.

The separate enclosure project still has saved geometry results, but those do not constitute thermal or physical-fit approval. The previously recorded U10 hotspot (91.8 °C at 50 °C ambient), heatsink/material discrepancy and PETG/ASA documentation conflict remain open. No enclosure was printed.

## Disposition

**BARE-BOARD PROTOTYPE CANDIDATE — FULL ASSEMBLY AND ENCLOSURE HOLD.**

Open gates include the protected-input current specification, KiCad custom-library configuration, component sourcing and hand-assembly purchasing reconciliation, adapter qualification, keycap artwork/fit approval, enclosure thermal/physical testing and complete landed-cost proof.

No orders, payments, supplier contact, factory quote, factory upload, manufacturing submission or printing occurred.
