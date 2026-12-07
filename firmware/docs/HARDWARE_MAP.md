# Rev P firmware hardware map

This document describes the existing `revP_7805_candidate_ttl5v/board.kicad_pcb` and matching `board.kicad_sch` in PCBKit project `pvooy7m2oxmlqdp6v`. Firmware work did not modify either electrical file.

## Processor, clocks and memories

- U1 is the Rockwell R65C02P3, nominal 1.000 MHz system clock.
- U2 is HM62256ALP-10, 32K x 8 SRAM, mapped `$0000-$7FFF`.
- U3 is AT28C256E, 32K x 8 parallel EEPROM in a 28-pin ZIF socket, mapped `$8000-$FFFF` except where the I/O overlays select U4/U5. `/WE` pin 27 is controlled by VIA PB7 (U4 pin 17) through `EEPROM_WE_N`; R11=10 kΩ pulls it high during reset and when PB7 is an input. External programming via the ZIF remains supported for initial programming and recovery.
- User-owned Y2 is a 1.000 MHz TTL oscillator connected directly to R65C02 PHI0. No CPU divide-by-two stage is fitted.
- User-owned Y1 is the separate 1.8432 MHz ACIA oscillator; both U11 SN74LS74AN stages divide it by four to produce 460.8 kHz on the shared ACIA TxCLK/RxCLK net.
- CPU PHI2 is the MC68B50 E/bus-enable input. The board timing audit checks the CPU clock and ACIA bus timing against the Rockwell and Motorola minimum pulse widths.

## Memory decode

| CPU address | Selected device | Firmware use |
|---|---|---|
| `$0000-$7FFF` | U2 SRAM | BASIC zero page, stack, buffers, program and variables |
| `$8000-$800F` | U4 W65C22 VIA | Register file |
| `$8010` | U5 MC68B50 | Read status / write control |
| `$8011` | U5 MC68B50 | Read RX / write TX data |
| `$8012-$FFFF` | U3 AT28C256E | 32 KiB EEPROM less the 18 overlaid I/O addresses |

The final binary is exactly 32,768 bytes. Its first `$12` bytes are `$FF`, because CPU addresses `$8000-$8011` are occupied by I/O. The linker payload begins at `$8012`; no Apple-1 memory map is assumed.

## MC68B50 ACIA — U5

Actual board nets and pin assignments:

- Pin 2 Rx Data -> TTL UART receive input.
- Pin 3 Rx CLK and pin 4 Tx CLK -> shared `ACIA_CLK` (460.8 kHz).
- Pin 6 Tx Data -> TTL UART transmit output.
- Pin 7 IRQ -> `IRQ_ACIA_N` with the board's pull-up/interrupt combining logic.
- Pins 8/10 CS0/CS1 high, pin 9 CS2 active low.
- Pin 11 RS is CPU A0: `$8010` control/status, `$8011` data.
- Pin 13 R/W is CPU R/W; pin 14 E is CPU PHI2.
- Pin 23 DCD and pin 24 CTS are tied low; pin 5 RTS is unused.

The BIOS writes `$03` master reset followed by `$15`. `$15` selects asynchronous clock `/16`, 8 data bits, no parity, one stop bit, and disabled TX/RX interrupts. `460,800 / 16 = 28,800` baud. `$1D` would select odd parity and is not used.

## VIA, keypad and display

U4 is the W65C22 VIA at `$8000-$800F`:

- PA0-PA4 drive keypad rows `KEY_ROW0..KEY_ROW4`.
- PB0-PB3 read keypad columns `KEY_COL0..KEY_COL3`; RP1-RP4 provide 10 kΩ pull-ups.
- Each of the 20 matrix keys has a 1N4148 diode, oriented from the pulled-up column toward the selected low row to isolate simultaneous key presses.
- PB4 -> MAX7219 DIN, PB5 -> MAX7219 CLK, PB6 -> MAX7219 LOAD.
- PB7 (U4 pin 17) drives U3 /WE (pin 27), active low; R11=10 kΩ pull-up to +5 V is fitted. PB7 is high-impedance during reset, so writes are inhibited by default. Monitor command P copies the page updater into SRAM before enabling PB7 writes.
- U6 is the MAX7219; its DIN/CLK/LOAD serial interface is modelled as 16-bit, MSB-first shift data latched on LOAD rising.

The simulator contains a register-level VIA/keypad/MAX7219 model and tests the pin assignments, diode-isolated row scan and MAX7219 register writes. The current executable monitor/BASIC console remains serial-only; keypad and display drivers are a later firmware feature, not silently claimed as implemented.

## Firmware memory allocation

The generated, authoritative map is `firmware/build/memory_map.txt`; it includes the linker map and symbol addresses. Current segment boundaries:

- `$A000-$A2FC`: clean-room Woz-style monitor (eight-byte examine display).
- `$C000-$E049`: Microsoft BASIC 6502 v1.1 code/tables; cold start `INIT=$DF7A`.
- `$F000-$F01D`: reset and ACIA initialization.
- `$F020-$F051`: BIOS TX.
- `$F060-$F09B`: BIOS blocking RX.
- `$F0A0-$F0E1`: BIOS nonblocking RX.
- `$F0E2-$F113`: BIOS Ctrl-C polling/pushback.
- `$F120-$F13D`: BIOS string/status and NMI/IRQ RTI stubs (BIOS_PUTS now propagates TX timeout; current labels BIOS_STATUS=$F138, NMI=$F13C, IRQ=$F13D).
- `$FFE4-$FFE7`: BASIC GET and CLOSE ALL hooks.
- `$FFFA-$FFFF`: NMI, RESET and IRQ vectors.

Zero page is partitioned so BIOS scratch does not overwrite Microsoft's `$0096` `CQSTAT` reservation. See `BIOS_API.md` for every allocated byte.

## Verification status

- `verify_rev_p.py` checks the candidate board's fixed parts, pins and clock/reset timing assumptions.
- `check_schematic_pcb_parity.py` reports 115 components, 539 connected pads and zero schematic/PCB mismatches.
- `check_decode.py` checks all 65,536 addresses and reports exactly one selected target for each.
- PCBKit's native device bench does not recognise the R65C02P3 as an executable processor; the independent py65 harness is therefore used for CPU execution.
- No physical board has been assembled or bench-tested. Oscillator waveforms, ACIA E timing, TTL UART levels, supply rails and EEPROM programming still require the bench procedure in `PROGRAMMING.md`.