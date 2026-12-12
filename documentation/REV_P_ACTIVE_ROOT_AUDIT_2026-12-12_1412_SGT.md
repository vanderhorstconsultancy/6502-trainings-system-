# Rev P active-root verification — 2026-12-12 14:12 SGT

Project: PCBKit `pvooy7m2oxmlqdp6v`  
Active files: `board.kicad_sch`, `board.kicad_pcb`  
GitHub baseline reviewed: `main` at `c2aa3e4e7db57cfe9edb8ea9aaf1032077995900`.

## Fresh checks

- PCBKit schematic check: syntax clean; KiCad ERC reports no violations.
- PCBKit PCB check: syntax clean; KiCad DRC reports no design-rule violations and no unconnected pads. The schematic/PCB comparison reports only H1–H4 as extra PCB footprints; these are the four intentional mounting holes at (6,194), (229,6), (6,6), and (229,194) mm.
- Independent KiCad CLI run on the same active files: ERC 0 errors / 23 warnings; DRC 0 unconnected pads / 22 warnings. All listed warnings are missing local footprint-library table configuration for the custom `parts` library (not copper, clearance, short, or unconnected-pad faults). Do not describe these CLI reports as warning-free.
- Enclosure check: ALL 36 CHECKS PASS. Base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; 256 mm printer envelope; maximum solid overlap 0.0000 mm3; minimum top-to-heatsink gap 2.50 mm; M3 insert and screw checks pass.

## Fresh physical analysis

- Heat: modelled board temperature under U10 is 93.2 °C at 50 °C ambient, above the 85 °C model limit. U10 dissipation assumed 1.13 W. This is a simulation, not a measurement.
- PDN: +5V impedance peaks at 3.2 ohm near 37.6 MHz at U6 versus 1.64 ohm target (1.9x); modelled 152 mA step gives 487 mV. Several IC bypass capacitors are physically distant from their loads; U1 9.39 mm, U8/U7 8.39 mm, U9 10.8 mm, U13 28.4 mm, U3 13 mm, U5 9.94 mm. Treat as model findings requiring bench correlation.
- DC: modelled 305 mA on +5V; +5V_REG drop to JP1 is 6.29 mV. Copper voltage drop is not the primary identified concern.

## Clock / power configuration observed

- Y2 is the user-owned 1.000 MHz TTL oscillator and net `PHI0_IN` connects directly to U1.37. No CPU divide-by-two stage is present in this path.
- U11 and nets `ACIA_DIV2`, `ACIA_DIV2_N`, `ACIA_DIV4`, `ACIA_CLK` remain the separate ACIA clock-conditioning path; do not confuse these with the CPU oscillator.
- J1 is CUI PJ-102A, 5.5 mm OD / 2.0 mm ID. External adapter remains unresolved: regulated 8 V DC, centre-positive, exact 5.5 x 2.0 mm plug, current capacity to be confirmed against startup/display load. No substitute adapter approved.
- U5 DIP-24 socket: 15.24 mm row spacing and 2.54 mm pitch are required; PCB drill is 0.80 mm. Candidate lead/post diameter still needs primary manufacturer confirmation. No SMD substitute approved.
- Keycap candidate still needs exact confirmation of 20 English 1U legends: 0–9, A–F, R, G, S, X.

## Release decision

No schematic, PCB, BOM, workbook, order list, or inventory files changed in this audit. No orders placed. The project remains a first-prototype candidate, not production-approved. Before extended operation, measure regulator/heatsink temperature and +5V ripple at U6 under worst-case display load; inspect factory placement/rotation; verify actual adapter plug fit and polarity; verify U5 lead diameter; and physically test printed enclosure fit/strength.
