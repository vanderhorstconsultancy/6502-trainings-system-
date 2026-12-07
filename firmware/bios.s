; Rev P serial BIOS for R65C02 / MC68B50 ACIA.
; ACIA clock: 460.8 kHz, async /16 = 28,800 baud, 8N1.
; J3 is TTL only: pin 1 GND, pin 2 TX, pin 3 RX.
.setcpu "6502"

ACIA_STATUS = $8010
ACIA_DATA   = $8011
BIOS_PTR    = $90          ; BIOS_PUTS NUL-terminated pointer
BIOS_BREAK  = $95
BIOS_ERROR  = $9A          ; 0=none, 1=TX timeout, 2=RX framing/overrun/parity
BIOS_PENDING= $9B          ; one-byte pushback flag for break polling
BIOS_RX     = $9C
BIOS_TX     = $9D

.export RESET, BIOS_INIT, BIOS_PUTC, BIOS_GETC, BIOS_TRY_GETC
.export BIOS_CHECK_BREAK, BIOS_PUTS, BIOS_STATUS, NMI_HANDLER, IRQ_HANDLER
.import MONITOR

.segment "BIOS_INIT"
RESET:
        SEI
        CLD
        LDX #$FF
        TXS
        JSR BIOS_INIT
        JMP MONITOR

BIOS_INIT:
        LDA #$03                ; MC68B50 master reset
        STA ACIA_STATUS
        LDA #$15                ; async /16, 8N1, IRQs disabled
        STA ACIA_STATUS
        LDA #$00
        STA BIOS_ERROR
        STA BIOS_PENDING
        STA BIOS_BREAK
        RTS

.segment "BIOS_PUTC"
; Input A=character. Preserves A/X/Y. Carry clear=sent, set=timeout.
BIOS_PUTC:
        STA BIOS_TX
        TXA
        PHA
        TYA
        PHA
        LDX #$00
BIOS_TX_WAIT:
        LDA ACIA_STATUS
        AND #$02                ; TDRE
        BNE BIOS_TX_READY
        DEX
        BNE BIOS_TX_WAIT
        LDA #$01
        STA BIOS_ERROR
        JMP BIOS_TX_RESTORE
BIOS_TX_READY:
        LDA #$00
        STA BIOS_ERROR
        LDA BIOS_TX
        STA ACIA_DATA
BIOS_TX_RESTORE:
        PLA
        TAY
        PLA
        TAX
        LDA BIOS_ERROR
        BNE BIOS_TX_TIMEOUT
        CLC
        LDA BIOS_TX
        RTS
BIOS_TX_TIMEOUT:
        SEC
        LDA BIOS_TX
        RTS

.segment "BIOS_GETC"
; Blocking input. Preserves X/Y; returns valid received character in A.
; Framing/overrun/parity errors are discarded and recorded in BIOS_ERROR.
BIOS_GETC:
        TXA
        PHA
        TYA
        PHA
        LDA BIOS_PENDING
        BEQ BIOS_RX_POLL
        LDA #$00
        STA BIOS_PENDING
        LDA BIOS_RX
        STA BIOS_TX             ; private return-byte scratch
        JMP BIOS_RX_RESTORE
BIOS_RX_POLL:
        LDA ACIA_STATUS
        AND #$01                ; RDRF
        BEQ BIOS_RX_POLL
        LDA ACIA_STATUS
        AND #$70                ; framing, overrun, parity errors
        BEQ BIOS_RX_GOOD
        LDA ACIA_DATA            ; read data to clear receive error latch
        LDA #$02
        STA BIOS_ERROR
        JMP BIOS_RX_POLL
BIOS_RX_GOOD:
        LDA ACIA_DATA
        STA BIOS_TX
        LDA #$00
        STA BIOS_ERROR
BIOS_RX_RESTORE:
        PLA
        TAY
        PLA
        TAX
        LDA BIOS_TX
        CLC
        RTS

.segment "BIOS_TRY_GETC"
; Nonblocking input. A=byte/C=0 when available; C=1 when empty or bad.
BIOS_TRY_GETC:
        TXA
        PHA
        TYA
        PHA
        LDA BIOS_PENDING
        BEQ BIOS_TRY_STATUS
        LDA #$00
        STA BIOS_PENDING
        LDA BIOS_RX
        STA BIOS_TX
        CLC
        JMP BIOS_TRY_RESTORE
BIOS_TRY_STATUS:
        LDA ACIA_STATUS
        AND #$01
        BEQ BIOS_TRY_EMPTY
        LDA ACIA_STATUS
        AND #$70
        BEQ BIOS_TRY_GOOD
        LDA ACIA_DATA
        LDA #$02
        STA BIOS_ERROR
        SEC
        JMP BIOS_TRY_RESTORE
BIOS_TRY_GOOD:
        LDA ACIA_DATA
        STA BIOS_TX
        LDA #$00
        STA BIOS_ERROR
        CLC
        JMP BIOS_TRY_RESTORE
BIOS_TRY_EMPTY:
        SEC
BIOS_TRY_RESTORE:
        PLA
        TAY
        PLA
        TAX
        LDA BIOS_TX
        RTS

.segment "BIOS_CHECK_BREAK"
; MC68B50 replacement for a legacy ISCNTC call. Ctrl-C is consumed as break;
; any other polled byte is pushed back for the next BASIC GETC.
; Preserves A/X/Y; carry set means Ctrl-C.
BIOS_CHECK_BREAK:
        PHA
        TXA
        PHA
        TYA
        PHA
        LDA #$00
        STA BIOS_BREAK
        JSR BIOS_TRY_GETC
        BCS BIOS_BREAK_RESTORE
        CMP #$03
        BEQ BIOS_BREAK_FOUND
        STA BIOS_RX
        LDA #$01
        STA BIOS_PENDING
        JMP BIOS_BREAK_RESTORE
BIOS_BREAK_FOUND:
        LDA #$01
        STA BIOS_BREAK
BIOS_BREAK_RESTORE:
        PLA
        TAY
        PLA
        TAX
        PLA
        STA BIOS_TX             ; preserve caller A while setting carry
        LDA BIOS_BREAK
        BEQ BIOS_BREAK_CLEAR
        SEC
        LDA BIOS_TX
        RTS
BIOS_BREAK_CLEAR:
        CLC
        LDA BIOS_TX
        RTS

.segment "BIOS_MISC"
; Input pointer at $90/$91; sends NUL-terminated string.
BIOS_PUTS:
        LDY #$00
BIOS_PUTS_NEXT:
        LDA (BIOS_PTR),Y
        BEQ BIOS_PUTS_DONE
        JSR BIOS_PUTC
        BCS BIOS_PUTS_ERROR
        INC BIOS_PTR
        BNE BIOS_PUTS_NEXT
        INC BIOS_PTR+1
        JMP BIOS_PUTS_NEXT
BIOS_PUTS_DONE:
        CLC
        RTS
BIOS_PUTS_ERROR:
        SEC
        RTS

BIOS_STATUS:
        LDA ACIA_STATUS
        RTS

NMI_HANDLER:
        RTI
IRQ_HANDLER:
        RTI

.segment "VECTORS"
        .word NMI_HANDLER
        .word RESET
        .word IRQ_HANDLER