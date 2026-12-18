# Rev P fabrication placement audit — 18 December 2026, 08:13 SGT

Source: regenerated KiCad factory archive from PCBKit project `pvooy7m2oxmlqdp6v`, active root `board.kicad_pcb`.
Archive: `audit_20261218_0813/board-fab.zip`
SHA-256: `bd21fc7e3962c809fabbe7d43f8389ce9c98fe13e1ee68c87f15bfff1e33e2f3`

## Independent placement comparison
- `board-CPL.csv`: 112 rows, 112 unique references, no duplicates.
- Layer counts: 109 Top, 3 Bottom.
- Compared every placement against KiCad `pcbnew` footprint reference, X/Y and rotation. X matches; exported Y is the negative of board-file Y (factory coordinate convention); rotation matches modulo 360° for all 112 rows. Zero coordinate/rotation mismatches.
- Four active-board footprints absent from CPL: H1–H4, the four intentional mechanical mounting holes; they are not populated components.
- This is a file-to-source placement audit, not the factory's rendered preview. It does not prove physical orientation/part image acceptance in the manufacturer's viewer.

## BOM cross-check
- `board-BOM.csv`: 81 grouped lines and 112 unique component references, matching the active PCB populated footprint count.
- Factory codes are absent for 46/112 references. Bare-board fabrication and owner/manual through-hole assembly only; not turnkey PCBA.
- All 14 archive members pass `unzip -t`.

## Remaining factory and prototype gates
- Human inspection of the factory-rendered Gerber/CPL preview remains outstanding; do not represent this independent coordinate check as factory preview approval.
- Confirm through-hole assembler acceptance and assembly scope (sockets only; no ICs; U3 ZIF owner-supplied).
- First-article testing remains required: U10 L7805 thermal rise and heatsink temperature, +5 V ripple at MAX7219 U6 under full display load, CPU/ACIA clocks, UART levels, keypad, EEPROM timing/readback.
- Fresh model on 18 Dec 08:13: U10 board temperature 93.2 °C at 50 °C still-air scenario (1.13 W; model threshold 85 °C); +5 V at U6 peaks 3.2 Ω at 37.6 MHz against 1.64 Ω target. Model outputs, not measurements.

Disposition: placement export internally consistent with the active PCB, but factory preview and physical first-article validation are still required. Not production-approved.