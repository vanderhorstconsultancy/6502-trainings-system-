# Rev P serial terminal setup

## Adapter and settings

Use a USB-to-TTL UART adapter compatible with the board's 5 V logic levels. Connect only:

| J3 pin | Board signal | Adapter |
|---:|---|---|
| 1 | GND | GND |
| 2 | TX | RX |
| 3 | RX | TX |

Do not connect a true RS-232 port. Do not connect the adapter's VCC pin to J3; J3 is signal-only. Power the board through its designated power input as described in the board assembly notes.

Terminal settings:

- 28,800 baud
- 8 data bits
- No parity
- 1 stop bit
- No hardware or software flow control
- Send CR or CRLF; firmware ignores LF after CR

The baud comes from Y1=1.8432 MHz, divided by four at U11 to 460.8 kHz, then the MC68B50's `/16` mode. BIOS writes `$03` master reset and `$15` for 8N1. `$1D` is not correct for 8N1 (it selects odd parity).

## Power-up

After a correctly programmed U3 and board power-up, the serial console should show:

```text
REV P 6502 HEX MONITOR
28800 8N1  |  B=MICROSOFT BASIC
*
```

The physical board has not yet been bench-tested; this expected transcript is verified in the py65 simulator, not on assembled hardware.

## Monitor commands

| Command | Action |
|---|---|
| `AAAA` | Examine eight bytes starting at hexadecimal address `AAAA` |
| `AAAA:DD DD ...` | Deposit bytes to RAM or memory-mapped I/O |
| `AAAA.R` or `AAAAR` | Run code at address `AAAA` |
| `B` | Enter Microsoft 6502 BASIC |
| `?` or `H` | Help |

EEPROM addresses `$8012-$FFFF` are read-only; the monitor responds `ROM` rather than claiming that a deposit succeeded. `$8000-$8011` are I/O overlays, so writes there access the VIA/ACIA, not EEPROM.

## BASIC smoke test

At the monitor prompt, type `B`. Then try:

```basic
PRINT 2+2
A$="HELLO":PRINT A$
IF 2>1 THEN PRINT "OK"
10 FOR I=1 TO 3
20 PRINT I
30 NEXT I
RUN
```

`INPUT` is a program statement, so use a stored program:

```basic
NEW
10 INPUT A
20 PRINT A*2
RUN
```

Enter a number when BASIC displays `?`. For a single-character serial GET:

```basic
NEW
10 GET A$
20 PRINT A$
RUN
```

Then send one character. Ctrl-C is consumed by the BIOS break poll and routed into Microsoft's BREAK path; it is checked during statement processing and LIST. In the interactive py65 terminal, type `CTRL-C` or `^C` to inject the control byte.

## Simulator instead of hardware

For an interactive software run, use `python3 firmware/sim/run_revp.py`. For automated checks, use `python3 firmware/tests/test_bios.py`. Both use the actual Rev P memory map and the register-level ACIA/VIA/keypad/MAX7219 model.