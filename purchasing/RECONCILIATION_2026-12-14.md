# Rev P purchasing reconciliation — 14 December 2026

## Authority and synchronization

- Canonical editable purchasing source: `purchasing/`.
- Release mirror: `release/05_purchasing/`.
- The five release CSVs were copied from the current purchasing source set on 14 December 2026 and verified by fetching them back from GitHub after commit.
- `release/01_manufacturing/BOM_from_current_PCB.csv` is a distinct PCB-derived BOM; it is intentionally preserved and must not be replaced with the sourcing/inventory CSV.
- The GitHub workbook copies in `purchasing/`, `release/01_manufacturing/`, and `release/05_purchasing/` share the same Git blob. The PCBKit working-copy workbook is a different size and remains to be synchronized separately.

## Assembly scope

- Factory fits empty sockets only; it must not source or install IC chips.
- Owner installs loose ICs and oscillator after initial power, polarity and clock checks.
- U3's 28-pin ZIF socket is owner-supplied.
- Fourteen other socket positions are to be sourced; U5 DIP-24 remains on hold until a supply source and fit are confirmed.
- Use the assembly socket BOM tab for the factory's socket-only scope.

## Purchasing decisions still open

- U5: E-TEC LOP-624-S083-95 is the dimensional lead for the 0.80 mm board drill, but no confirmed Singapore landed quote is available. CNC Tech and unqualified Mill-Max candidates remain rejected/hold.
- Key switches: CHERRY MX2A-11NW remains provisional pending user feel confirmation.
- Keycaps: Ktechs White on Black with Sublegends is listed at S$35 but exact 1U legend inventory and MX-cross stem fit need seller confirmation.
- Adapter: regulated 8 V DC, >=1 A, centre-positive, exact 5.5 × 2.0 mm plug; no exact SKU qualified. Singapore catalogue results found common 5.5 × 2.1 mm units, which are not substitutes.

## Prototype risks

Historical active-board verification records zero schematic ERC violations, zero PCB DRC violations and no unconnected pads. The comparator reports four intentional mounting-hole footprints. Enclosure CAD recorded 36/36 checks passed. Thermal/PDN simulations remain concerns: U10 board-under-part temperature 93.2 C at 50 C ambient, and U6 supply impedance peak 3.2 ohm versus 1.64 ohm target. These are models, not measurements; test temperatures and ripple on the first article. PCBKit's computer was unavailable during the 14 December reconciliation run, so no fresh check is claimed here.

**Disposition:** first-prototype engineering candidate only; not manufacturing-approved. No orders, payments or irreversible actions.
