# Rev P EEPROM programming and first-boot procedure

**Bench procedure — not yet performed on a physical board.**

## 1. Build and verify the image

From the PCBKit project root:

```sh
python3 firmware/build_revp.py
python3 firmware/tests/test_bios.py
(cd firmware/build && sha256sum -c revp_ms_basic.sha256)
# Windows PowerShell: Get-FileHash .\firmware\build\revp_ms_basic.bin -Algorithm SHA256
```

The image must be exactly 32,768 bytes. The current SHA-256 is recorded in `firmware/build/revp_ms_basic.sha256`; the linked addresses are in `firmware/build/revp.map` and `firmware/build/memory_map.txt`.

Do not strip or prepend anything. The first `$12` bytes are `$FF` because the CPU's `$8000-$8011` range is decoded as VIA/ACIA I/O, not EEPROM. Program the complete raw binary starting at EEPROM offset zero.

## 2. Program U3 externally (initial programming and recovery)

U3 is the board's AT28C256E-15PU, a 28-pin 32K x 8 parallel EEPROM fitted in the 28-pin ZIF socket. On Rev P, `/WE` (U3 pin 27) is controlled by W65C22S PB7 (U4 pin 17) through `EEPROM_WE_N`, with R11=10 kΩ pulling it high during reset and whenever PB7 is an input. External programming remains the recommended first programming method and recovery method: release the ZIF lever, remove U3, program and verify it in an external programmer, then reinstall it. The monitor remains read-only in normal operation. In-circuit BIOS flashing requires the separate protected updater described below; its firmware and bench validation are still pending.

1. Power the board fully off and disconnect all power and the UART adapter.
2. Release the ZIF lever and lift U3 straight out. Note the notch orientation; never force the chip or operate the lever while the board is powered.
3. In the programmer software, select the exact AT28C256E/AT28C256 device and the correct 28-pin package. Do not select an unrelated 28C-series part merely because its name looks similar.
4. Load `build/revp_ms_basic.bin` as a raw binary. Confirm the programmer shows 32,768 bytes and address range `$0000-$7FFF`.
5. Erase if required by the programmer/device state, program, then run the programmer's full verify/readback operation.
6. If possible, read the chip back to a file and compare it byte-for-byte with `revp_ms_basic.bin` or compare its SHA-256.
7. Refit U3 with the notch matching the PCB silkscreen. Never insert or remove the EEPROM while the board is powered.

## 3. Connect the terminal

Use a 5 V TTL-compatible USB-UART adapter:

| J3 | Connect to |
|---:|---|
| 1 GND | Adapter GND |
| 2 TX | Adapter RX |
| 3 RX | Adapter TX |

J3 has no VCC connection. Do not connect adapter VCC and do not connect an RS-232 voltage-level port. Power the board only through its designated input and the board's assembly/power notes.

Terminal: 28,800 baud, 8 data bits, no parity, 1 stop bit, no flow control. Send CR or CRLF.

## 4. First-boot checks (physical board)

The following checks are for the first assembled-board bench session; simulator success is not a substitute for them.

1. With U3 removed, check for shorts and verify the regulated +5 V rail before inserting the EEPROM.
2. With the board powered and U3 fitted, verify reset is asserted at power-up and released cleanly.
3. With an oscilloscope or frequency counter, verify the CPU clock is nominally 1.000 MHz and the ACIA clock is 460.8 kHz at the actual U5 pins 3/4. The board timing audit's expected half-cycle for the ACIA clock is about 1.085 us.
4. Verify U5 pin 14 E follows the CPU PHI2 bus-enable clock and meets the MC68B50 bus timing. Do not infer this from the UART baud alone.
5. Connect the TTL UART and check for the monitor banner. If silent, verify common ground, TX/RX crossover, reset, +5 V and the clock before changing firmware.
6. Enter `B`, then `PRINT 2+2`. Check that the terminal displays `4` and returns to `READY.`.
7. Exercise a stored `FOR/NEXT` program, `INPUT`, `GET`, and Ctrl-C as shown in `TERMINAL.md`.

## 5. Bench-only status

No physical PCB has been assembled, no EEPROM has been programmed, and no oscilloscope/UART measurements have been taken. The ROM, BIOS, monitor, BASIC and peripheral register model have passed software simulation only. The keypad and MAX7219 are not yet driven by the executable firmware; their bus model has separate tests.

## 6. In-circuit BIOS update hardware and firmware status

The Rev P board includes the hardware path: U3 `/WE` pin 27 connects to VIA PB7 (U4 pin 17) on `EEPROM_WE_N`, and R11=10 kΩ pulls it to +5 V. During reset PB7 is high-impedance, so writes remain inhibited. Firmware must write a 1 to the PB7 output latch before setting DDRB bit 7 to output, keep PB7 high normally, and drive it low only in the updater. The simulator now enforces this PB7 gate; a software regression verifies that writes are blocked during reset/input and while PB7 is high, and accepted only when PB7 is output-low.

The updater must receive the complete 32 KiB image over ACIA into SRAM, validate length and checksum before enabling writes, execute entirely from SRAM, program 64-byte pages without crossing page boundaries, respect AT28C256E byte-load timing, poll completion with bounded timeouts, read back and compare the full image, then restore PB7 high and input/high-impedance. `/OE` must remain high during intentional write cycles.

**Status:** Hardware connectivity has been added but final routing/DRC and schematic parity are pending. The simulator now models PB7-gated EEPROM write protection and has regression coverage for default inhibit and controlled write enable. The SRAM-resident updater, serial transfer protocol, AT28C256 byte/page timing model and full-image verify path are not yet implemented. No physical EEPROM write/readback test has been performed. External programming remains the first-programming and recovery method.