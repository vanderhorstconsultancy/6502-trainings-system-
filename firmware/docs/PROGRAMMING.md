# Rev P EEPROM programming and first-boot procedure

**Software updater verification: simulated only. Physical EEPROM timing and readback still require the first assembled-board bench test.**

## 1. Build and verify the image

From the project root run:

    python3 firmware/build_revp.py
    python3 firmware/tests/test_revp_rom.py
    python3 firmware/tests/test_eeprom_updater.py
    python3 firmware/tests/test_flash_protocol.py
    python3 firmware/tools/verify_ihex.py

The image must be exactly 32,768 bytes. Its SHA-256 is recorded in firmware/build/revp_ms_basic.sha256. The raw binary is the source for the host flasher. The Intel HEX image is loaded at EEPROM address $8000 and is checked byte-for-byte against the binary.

Do not strip or prepend anything. The first $12 bytes are $FF because CPU addresses $8000-$8011 are decoded as VIA/ACIA I/O, not EEPROM. The updater skips those 18 bytes and writes the remaining 32,750 bytes.

## 2. Program U3 externally for the first boot or recovery

U3 is the AT28C256E-15PU, a 28-pin 32K x 8 parallel EEPROM in the 28-pin ZIF socket. On Rev P, /WE (U3 pin 27) is controlled by W65C22S PB7 (U4 pin 17) through EEPROM_WE_N. R11=10 kΩ pulls it high during reset and whenever PB7 is an input. The monitor rejects ordinary ROM deposits.

The in-circuit updater is stored in the ROM itself. Therefore the first firmware image must be installed with an external programmer; the in-circuit updater is for later updates and recovery after the board can boot.

1. Power the board fully off and disconnect all power and the UART adapter.
2. Release the ZIF lever and lift U3 straight out. Note the notch orientation; never force the chip or operate the lever while the board is powered.
3. Select the exact AT28C256E/AT28C256 device and correct 28-pin package in the programmer.
4. Load firmware/build/revp_ms_basic.bin as a raw binary. Confirm 32,768 bytes and address range $0000-$7FFF.
5. Erase if required by the programmer/device state, program, then run full verify/readback.
6. If possible, save the readback and compare it byte-for-byte with the binary or compare SHA-256.
7. Refit U3 with the notch matching the PCB silkscreen. Never insert or remove EEPROM while the board is powered.

## 3. In-circuit update using the SRAM-resident programmer

The updater copies its 680-byte page engine from ROM into SRAM at $4000 before enabling EEPROM writes. It then uses local UART routines in SRAM, so it can overwrite the BIOS, monitor and its own ROM source without executing code from the EEPROM while it is busy.

The host sends 512 packets. Each packet is 68 bytes:
- Page index: 2 bytes, big-endian, from 0 to 511.
- Page data: 64 bytes.
- CRC: 2 bytes, big-endian CRC-16/CCITT-FALSE over the page index and 64 data bytes (polynomial $1021, initial $FFFF).

The updater validates page order and CRC before enabling PB7. Page 0 must begin with 18 bytes of $FF; those bytes are hidden by the I/O overlay and are not written. The updater uses 64-byte AT28C256 page writes, CE-controlled pulses with /WE held low, and writes each data byte to VIA ORA as the CE-high data-latch pulse. DDRA is set to input during this operation so the ORA write does not drive keypad rows. The loop between successive bytes is approximately 21 CPU cycles (about 21 µs at 1 MHz), below the EEPROM's 150 µs page byte-load interval. After each page it ends the write window, polls DQ7 with a bounded timeout and reads every writable byte back before sending an acknowledgement.

Host preparation:

    python3 -m pip install pyserial

Connect a 5 V TTL-compatible USB-UART adapter to J3:

| J3 pin | Signal | Adapter |
|---:|---|---|
| 1 | GND | GND |
| 2 | TX | RX |
| 3 | RX | TX |

J3 has no VCC pin. Do not connect adapter VCC or true RS-232 voltage levels. Keep the board powered from its designated input. Set the terminal/adapter to 28,800 baud, 8 data bits, no parity, 1 stop bit, no flow control.

Run the host utility with the serial port and current raw ROM binary:

    python3 firmware/tools/flash_eeprom.py --port /dev/ttyUSB0 firmware/build/revp_ms_basic.bin

On Windows, replace the port with COM5 (or the actual COM port). The utility waits for the monitor prompt, sends P automatically, waits for READY, then transfers all 512 pages and waits for one acknowledgement per page. It retries a CRC NAK up to three times. A successful update reports DONE on the terminal and resets the board.

Updater replies:
- + — page programmed and read back successfully.
- N — page CRC mismatch; host retries the same page.
- S — page number out of sequence; updater aborts.
- F — the first 18 bytes were not all $FF; updater aborts.
- E — EEPROM DQ7 polling timed out; updater aborts.
- V — page readback mismatch; updater aborts.

The write-enable pin is restored high and the saved VIA direction registers are restored on success or controlled abort. If the host is disconnected before a full page and CRC arrive, the updater has not enabled PB7. If a transfer fails, stop, record the response, and use an external programmer for recovery rather than repeatedly power-cycling during an uncertain write.

## 4. First-boot checks (physical board)

These checks are for the first assembled-board bench session; simulator success is not a substitute.

1. With U3 removed, check for shorts and verify the regulated +5 V rail before inserting the EEPROM.
2. With the board powered and U3 fitted, verify reset is asserted at power-up and released cleanly.
3. With an oscilloscope or frequency counter, verify the CPU clock is nominally 1.000 MHz and the ACIA clock is 460.8 kHz at U5 pins 3/4. The expected ACIA half-cycle is about 1.085 µs.
4. Verify U5 pin 14 E follows CPU PHI2 and meets MC68B50 bus timing.
5. Connect TTL UART and check for the monitor banner. If silent, verify common ground, TX/RX crossover, reset, +5 V and clocks before changing firmware.
6. Enter B, then PRINT 2+2. Check that the terminal displays 4 and returns to READY.
7. Exercise a stored FOR/NEXT program, INPUT, GET and Ctrl-C as shown in TERMINAL.md.
8. Only after the first-article board is stable, try one in-circuit EEPROM update using the exact binary that was externally verified.

## 5. Power, signal and thermal bench validation

No physical board has been assembled or bench-tested. The firmware tests use py65 and a register-level board model. They prove the updater's logic and PB7 write interlock in simulation, not the electrical timing of the real EEPROM bus.

On the prototype, verify CE and /WE pulses, /OE high during writes, data setup/hold, the 64-byte page-load interval, DQ7 polling and full-image readback with a logic analyser or oscilloscope. Also measure CPU/ACIA clocks, 5 V ripple at U6, 7805/heatsink temperature and case temperature at full display load. Do not approve production until these measurements and the remaining thermal/PDN checks are signed off.