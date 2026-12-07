# Rev P BIOS API — implemented ROM

The firmware uses the MC68B50 at `$8010/$8011`. Monitor and Microsoft BASIC call this BIOS; neither reads nor writes ACIA registers directly. Entry addresses below are from the current linked image (`build/revp.map` and `build/revp.lbl`).

## Fixed entry points

| Address | Symbol | Inputs | Result |
|---|---|---|---|
| `$F000` | `RESET` | — | Sets stack, initializes ACIA, jumps to the monitor |
| `$F00B` | `BIOS_INIT` | — | Writes `$03` master reset, then `$15` asynchronous `/16`, 8N1, interrupts disabled |
| `$F020` | `BIOS_PUTC` | A=character | Blocking TX poll with finite timeout; preserves A/X/Y; C=0 sent, C=1 timeout |
| `$F060` | `BIOS_GETC` | — | Blocking RX; preserves X/Y; returns valid byte in A; discards FE/OVRN/PE bytes |
| `$F0A0` | `BIOS_TRY_GETC` | — | Nonblocking RX; C=0 byte available, C=1 empty or receive error |
| `$F0E2` | `BIOS_CHECK_BREAK` | — | Polls for Ctrl-C; C=1 on Ctrl-C, C=0 otherwise; non-Ctrl-C bytes are pushed back for the next GETC |
| `$F120` | `BIOS_PUTS` | `$90/$91` -> NUL-terminated string | Sends string through `BIOS_PUTC`; stops on first TX timeout; C=0 success, C=1 timeout |
| `$F138` | `BIOS_STATUS` | — | Returns raw MC68B50 status byte in A |
| `$A000` | `MONITOR` | — | Clean-room Woz-style hexadecimal monitor |
| `$DF7A` | BASIC `INIT` | — | Microsoft BASIC cold-start entry; monitor command `B` jumps through the linked symbol |
| `$FFE4` | `CZGETL` | — | BASIC `GET` reads one serial character through `BIOS_GETC` |
| `$FFE7` | `CQCALL` | — | BASIC CLOSE ALL compatibility no-op; no file channels exist |
| `$F13C` | `NMI_HANDLER` | — | RTI stub; no NMI service is enabled |
| `$F13D` | `IRQ_HANDLER` | — | RTI stub; interrupts are disabled in this BIOS baseline |

## Zero-page allocation

| Address | Owner | Purpose |
|---|---|---|
| `$0000-$008B` | Microsoft BASIC | 140-byte interpreter workspace |
| `$008C-$008F` | Free | Reserved |
| `$0090-$0091` | BIOS | `BIOS_PUTS` string pointer |
| `$0092-$0094` | Free | Reserved |
| `$0095` | BIOS | Break flag |
| `$0096` | BASIC | `CQSTAT` reservation; unused by this build, deliberately not overwritten |
| `$0097-$0099` | Free | Reserved |
| `$009A` | BIOS | Error: 0 none, 1 TX timeout, 2 RX FE/OVRN/PE |
| `$009B` | BIOS | One-byte RX pushback pending flag |
| `$009C` | BIOS | Pushed-back RX character |
| `$009D` | BIOS | I/O scratch / saved accumulator |
| `$009E-$009F` | Free | Reserved |
| `$00A0-$00A8` | Monitor | Hex parser and command workspace |

The BASIC input buffer is `$0200`; the monitor line buffer is `$0300-$033F`; BASIC program text begins at `$0400` and is bounded by `$7FFF`. The interpreter uses the hardware stack page `$0100-$01FF` and sets its stack top to `$01FB` at cold start.

## ACIA configuration

The board's Y1 oscillator is 1.8432 MHz and U11 divides it by four, giving 460.8 kHz to both MC68B50 TxCLK and RxCLK. Control divider `/16` gives exactly 28,800 baud. Control `$15` is the correct 8N1 configuration: CR1:CR0=`01` (/16), CR4:CR2=`101` (8 data bits, no parity, one stop), CR6:CR5=`00` (RTS low, TX interrupt disabled), CR7=`0` (RX interrupt disabled). `$03` is the master-reset value.

Status bits: bit 0 RDRF, bit 1 TDRE, bit 2 DCD, bit 3 CTS, bit 4 FE, bit 5 OVRN, bit 6 PE, bit 7 IRQ. The board ties CTS and DCD low. BIOS receive code reads status before data and discards characters flagged by `$70`.

## Microsoft BASIC adaptation

- `CQINCH=$F060`, `OUTCH=$F020`, `ISCNTC=$F0E2`.
- The two Microsoft `ISCNTC` call sites branch to the interpreter's native `STOPC`/BREAK path when the BIOS returns carry set. Other polled bytes are pushed back so break polling does not lose normal input.
- BASIC `GET` uses `$FFE4`; the serial GET hook reads exactly one byte.
- LOAD/SAVE/VERIFY/SYS and disk/file channels are not implemented; the corresponding token paths report the interpreter's normal unsupported-command error. The build does not include Apple-1 Integer BASIC.

The BIOS is polling-based. `BIOS_GETC` intentionally blocks until a valid character arrives. `BIOS_PUTC` has a bounded transmit wait; `BIOS_PUTS` stops and returns carry set if any character times out, leaving `BIOS_ERROR=1`. There is no interrupt-driven console, keypad scanner or MAX7219 display driver in this baseline; the monitor and BASIC console are serial-only.