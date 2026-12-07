# Rev P firmware simulator

## What runs

`build/revp_ms_basic.bin` is the exact 32 KiB AT28C256 image. The py65 6502 emulator executes the assembled ROM, with a register-level bus model transcribed from the actual Rev P board:

- SRAM `$0000-$7FFF`.
- W65C22 VIA `$8000-$800F`.
- MC68B50 ACIA `$8010-$8011`.
- EEPROM `$8012-$FFFF`; the first 18 physical EEPROM bytes are `$FF` because I/O overlays `$8000-$8011`.
- AT28C256 writes are modelled through the actual VIA PB7 `/WE` control: writes are blocked while PB7 is input/high and accepted only when PB7 is configured as an output and driven low. The simulator tests the PB7 protection path and the SRAM updater end-to-end with 512 CRC-checked page packets, immediate memory writes and full readback. It does not electrically model the AT28C256 150 µs byte-load window, 10 ms write-cycle timing, CE/WE edge waveforms or real bus setup/hold; these still require bench verification.
- MC68B50 status exposes TDRE/RDRF and receive FE/OVRN/PE flags; the BIOS is exercised through the real memory-mapped registers.
- VIA model: PA0-PA4 keypad rows, PB0-PB3 pulled-up columns, PB4/PB5/PB6 MAX7219 DIN/CLK/LOAD.

The monitor is at `$A000`; Microsoft BASIC is linked at `$C000` and cold-starts at the linked `INIT` symbol `$DF7A`; the BIOS occupies `$F000-$F138`; vectors are `$FFFA-$FFFF`. Exact current ranges are generated in `build/memory_map.txt` and `build/revp.map`.

## Build and test

From the PCBKit project root:

```sh
python3 firmware/build_revp.py
python3 firmware/tests/test_bios.py
python3 revP_7805_candidate_ttl5v/scripts/verify_rev_p.py revP_7805_candidate_ttl5v/board.kicad_pcb
python3 revP_7805_candidate_ttl5v/scripts/check_schematic_pcb_parity.py revP_7805_candidate_ttl5v/board.kicad_pcb revP_7805_candidate_ttl5v/board.kicad_sch
python3 revP_7805_candidate_ttl5v/scripts/check_decode.py
```

`test_bios.py` runs three suites:

1. `test_revp_rom.py`: ROM size/I/O hole/vectors, ACIA reset and `$15` mode, monitor examine/deposit/run, RAM top boundary, ROM write protection, BASIC boot, integer/floating-point arithmetic, strings, IF/THEN, stored programs, FOR/NEXT, INPUT, GET and Ctrl-C BREAK.
2. `test_bios_edgecases.py`: TX timeout, nonblocking RX, FE/OVRN/PE discard, ordinary-character pushback and Ctrl-C result.
3. `test_io_peripherals.py`: VIA keypad row/column model and MAX7219 serial register latching.

## Interactive terminal emulator

```sh
python3 firmware/sim/run_revp.py
```

This opens a text console. Type monitor commands or `B` to enter BASIC. Type `CTRL-C` (or `^C`) to inject byte `$03` into the serial input while a BASIC program is running. It runs the same ROM and bus model as the regression tests; it does not require the PCB to be assembled.

## Native PCBKit simulator limitation

The actual board was submitted to PCBKit's device planner. It did not recognise the Rockwell R65C02P3 as a supported executable processor, so its native device bench cannot run this 6502 ROM. The py65 harness is the independent CPU simulator required for this design. It is instruction-level rather than a cycle-accurate transistor model: it does not validate oscillator waveforms, bus setup/hold margins, analog signal integrity, real ACIA sampling, switch bounce, LED current or EEPROM programming.

## What is not yet in the executable firmware

The VIA/keypad/MAX7219 register model is tested independently, but the current monitor and BASIC use the serial ACIA console only. A keypad scanner and display driver are not claimed as implemented. Disk/file LOAD/SAVE/VERIFY and machine-specific SYS services are also not implemented.

See `TERMINAL.md`, `PROGRAMMING.md` and `DATASHEET_AUDIT.md` for physical setup and verification.