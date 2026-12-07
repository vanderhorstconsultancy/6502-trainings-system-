# Rev P component datasheet audit — current 7 December 2026 design

This audit describes the active root KiCad Rev P schematic and PCB. Historical 2 MHz CPU / 921.6 kHz ACIA assumptions are obsolete.

## CPU clock — R65C02P3 U1

- User-owned Y2 is a 1.000 MHz TTL oscillator.
- Y2 drives R65C02 PHI0 directly. U11 is not in the CPU clock path; there is no CPU divide-by-two stage.
- CPU PHI2 is the 1 MHz system bus clock used by the VIA and MC68B50 E input.
- Verify PHI0, PHI2 and reset timing on assembled hardware; current checks are schematic/layout verification and simulation, not bench measurements.

## ACIA clock — MC68B50 U5

- User-owned Y1 is a separate 1.8432 MHz oscillator.
- U11 SN74LS74AN is configured as two cascaded toggle stages, dividing Y1 by four to 460.8 kHz.
- The 460.8 kHz signal drives MC68B50 RxCLK pin 3 and TxCLK pin 4.
- The MC68B50 asynchronous /16 and /64 modes require a clock no higher than 800 kHz and minimum high/low pulse widths of 600 ns. At 460.8 kHz, each nominal half-cycle is about 1.085 us, meeting these limits.
- The former /2 result of 921.6 kHz has a 542.5 ns half-cycle and exceeds the current 800 kHz / 600 ns limit; do not use it.
- BIOS writes $03 for master reset, then $15 for asynchronous /16, 8 data bits, no parity, one stop bit and interrupts disabled. The correct default terminal rate is 460,800 / 16 = 28,800 baud. A /64 configuration would produce 7,200 baud.

## TTL serial interface

- J3 is TTL UART only: pin 1 GND, pin 2 TX, pin 3 RX. It has no VCC pin.
- Use a 5 V TTL-compatible USB-UART adapter. Do not connect true RS-232 voltage levels or the adapter VCC pin to J3.

## Verification status

- Firmware regression tests validate the BIOS ACIA initialization value and polling behaviour in the simulator.
- The monitor banner and terminal/programming documentation report 28,800 baud.
- No physical board has been assembled or measured. Confirm 1.000 MHz CPU clock, 460.8 kHz ACIA clock, E timing and terminal operation with a scope/frequency counter on the first prototype.