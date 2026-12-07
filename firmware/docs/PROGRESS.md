# Current firmware baseline — 7 December 2026

The active hardware uses Y2 1.000 MHz directly on CPU PHI0 and a separate Y1 1.8432 MHz oscillator divided by four by U11 to 460.8 kHz for the MC68B50 ACIA. BIOS control value $15 selects asynchronous /16, 8N1, so the correct terminal setting is 28,800 baud. Old 2 MHz CPU oscillator, 921.6 kHz ACIA clock and 57,600 baud entries in the dated history below describe superseded revisions and must not be followed.

# Firmware progress — 2 December 2026

## Completed in initial run

- Read the active Rev P design map and ACIA pin/clock wiring. Confirmed SRAM `$0000–$7FFF`, VIA `$8000–$800F`, MC68B50 ACIA `$8010–$8011`, EEPROM `$8000–$FFFF` with the I/O overlay, and 57,600 baud from 921.6 kHz ACIA clock divided by 16.
- Installed `py65==1.2.0` and created an independent 6502 emulator smoke test.
- Created `src/monitor.s` with an initial BIOS bring-up scaffold. That first draft incorrectly used MC68B50 control `$1D`; the later datasheet audit corrected the final 8N1 value to `$15`.
- Created a deterministic Python assembler/linker in `build.py`, a 32 KiB ROM image at `build/revp_bios_test.bin`, listing and memory map.
- Emulator test passes reset-vector loading, ACIA control write, banner transmit, receive/echo and prompt loop.

## Not complete at the end of the initial scaffold run (historical; superseded by later entries)

- This is explicitly a bring-up scaffold, **not** the original Woz Monitor or Apple-1 BASIC.
- At that time source provenance was unresolved; later entries document the MIT-licensed Microsoft BASIC source and the clean-room Woz-style monitor. Apple-1 Integer BASIC was not included.
- Need final zero-page/workspace allocation, monitor/BASIC ROM layout, monitor command tests, BASIC runtime tests, error/timeout handling and physical UART bench verification.

## 2 December 2026 — immediate follow-up run

- Re-inspected the authoritative `revP_7805_candidate_ttl5v/board.kicad_pcb`, matching schematic and current nested `DESIGN.md`; confirmed the exact RAM/ROM/I/O overlay, ACIA and VIA mapping, independent oscillator domains, J3 TTL UART pinout, keypad rows/columns and MAX7219 connections.
- Re-ran `python3 firmware/build.py` and `python3 firmware/tests/test_bios.py`: PASS, 32 KiB ROM image and ACIA init/TX/RX echo smoke test. Re-ran the authoritative address-decode test: PASS for all 65,536 addresses.
- Added `docs/HARDWARE_MAP.md`, `docs/BIOS_API.md` and `docs/PROVENANCE.md` to separate verified hardware facts from provisional firmware allocations and target API behaviour.
- Provenance decision: the 1976 Apple-1 manual catalogue identifies Apple Computer Company as copyright owner; SB-Projects provides a listing/archive but no clear reuse licence. No historical Woz Monitor or Apple-1 BASIC source has been copied. Plan is clean-room compatible monitor plus BASIC implementation unless a clear licence/permission is obtained.
- At this point the sandbox lacked `gcc`; this was later superseded when a pinned ca65/ld65 V2.19 toolchain was added and the build moved to a reproducible assembler/linker pipeline.
- Still open: replace the smoke scaffold with a functional Woz-compatible monitor, implement robust ACIA timeout/error paths, implement/integrate BASIC, finalize zero-page/workspace and ROM segment layout, expand emulator tests, and perform physical UART/EEPROM bench verification.
- The initial emulator test asserted `$1D` as 8N1; a later datasheet review found this was incorrect (odd parity). The final BIOS and tests now use `$15` for 8N1.


## 2026-12-02 — Microsoft BASIC ROM + software simulator baseline (intermediate BASIC-only image; superseded below)

- Selected Microsoft BASIC 6502 v1.1 source from the Microsoft `BASIC-M6502` repository; retained its MIT licence and copyright notice.
- Adapted the cc65-converted source for Rev P memory map, BASIC text RAM at `$0400`, serial BIOS hooks and Rev P startup banner. This early BASIC-only layout was superseded by the integrated monitor/BASIC image.
- Built a 32 KiB EEPROM image: BASIC at `$C000-$E022`, system BIOS at `$F000`, vectors at `$FFFA-$FFFF`; `$8000-$8011` remains erased because VIA/ACIA overlay those addresses.
- Added a reproducible ca65/ld65 build, linker map files, SHA-256, py65 MC68B50 bus test and simulator instructions.
- Verified BASIC boot, `PRINT 2+2`, numeric variables, floating-point arithmetic, strings, `IF/THEN`, and numbered program storage/execution.
- Passed legacy BIOS smoke test and exhaustive 65,536-address decoder test.
- Limitation: PCBKit's native device bench does not recognise R65C02P3 as a supported processor. The py65 bus harness is the working CPU simulator; it models the board's RAM/ROM/I/O address map and MC68B50 polling interface, not analog timing.
- Not complete: Woz Monitor, VIA keypad driver, MAX7219 display driver, timeout/error handling, physical EEPROM programming and hardware bench verification.


## 2026-12-02 — integrated monitor/BASIC firmware and peripheral simulator

- Integrated the clean-room Woz-style hexadecimal monitor, MC68B50 BIOS and Microsoft BASIC 6502 v1.1 into one 32 KiB EEPROM image `build/revp_ms_basic.bin`. The monitor is linked at `$A000-$A2EC`; `B` jumps through the linker-resolved BASIC `INIT` symbol at `$DF7A`.
- BIOS fixed entries: TX `$F020`, RX `$F060`, nonblocking RX `$F0A0`, Ctrl-C/pushback `$F0E2`, string/status `$F120`. TX timeout and RX error handling are implemented and covered by edge-case tests.
- Added optional file/SYS compatibility stubs; disk and machine-specific SYS services are intentionally unsupported.
- Added a board-specific py65 peripheral model: exact SRAM/VIA/ACIA/EEPROM address map; MC68B50 TDRE/RDRF/error flags; W65C22 PA0-PA4 keypad rows, PB0-PB3 pulled-up columns and diode-isolated scan; PB4/PB5/PB6 MAX7219 DIN/CLK/LOAD serial register interface.
- Added interactive emulator `firmware/sim/run_revp.py`, integrated ROM tests, BIOS edge tests and VIA/keypad/MAX7219 model tests. `python3 firmware/tests/test_bios.py` passes all three suites. The exhaustive 65,536-address decoder test also passes.
- PCBKit native device bench cannot execute the R65C02P3 (no supported processor model), so the py65 harness is the CPU simulator. The keypad/display bus model is tested, but the current firmware still uses serial only; keypad and display drivers remain future work.
- Physical board, ACIA timing, oscillator waveforms, EEPROM programming and real UART remain unbench-tested.

- Final build system is `build_rom.sh` (also invoked by `build_revp.py`); it regenerates `src/msbasic_revp.s` from the MIT-licensed cc65 source, assembles and links the monitor/BASIC/BIOS/GET stubs, packages the 32 KiB EEPROM image, and writes the current hash and map.
- Final monitor is at `$A000-$A2EC`; BIOS string/status services are at `$F120`; BASIC GET compatibility is at `$FFE4`.


## 2026-12-02 20:58 — authoritative hardware audit and firmware hardening

- Re-read `revP_7805_candidate_ttl5v/DESIGN.md`, the exact `board.kicad_pcb`, matching schematic, current board pin nets and release/timing reports. Confirmed U1 R65C02P3 at 1 MHz; U2 HM62256ALP-10 SRAM; U3 AT28C256E-15PU EEPROM; U4 W65C22S; U5 MC68B50; U6 MAX7219; U11 SN74LS74A; Y1 1.8432 MHz and Y2 2 MHz.
- Verified U5 register wiring and datasheet control bits. Corrected the historical `$1D` mistake: final BIOS writes `$03` master reset then `$15` (async `/16`, 8N1, interrupts disabled), yielding 57,600 baud from 921.6 kHz. `BIOS_API.md`, `HARDWARE_MAP.md`, `TERMINAL.md` and generated map now agree.
- Moved BIOS error/pushback scratch away from Microsoft's `$0096` `CQSTAT` reservation: error `$9A`, pending `$9B`, RX byte `$9C`, TX scratch `$9D`.
- Patched both Microsoft BASIC `ISCNTC` call sites to route Ctrl-C into the interpreter's native `STOPC`/BREAK path; added an integrated `LIST` Ctrl-C regression test.
- Added monitor protection against false EEPROM deposits: addresses `$8012-$FFFF` now return `ROM`; RAM and I/O remain available. The py65 bus model enforces the actual PB7-controlled /WE interlock: reset/input/high inhibits writes, output-low permits writes. Ordinary monitor deposits remain blocked.
- Expanded tests for IF/THEN, stored INPUT, GET, Ctrl-C, RAM `$7FFF`, ROM write protection, and FE/OVRN/PE receive errors. The VIA model also covers diode-isolated simultaneous key presses and MAX7219 16-bit register latching.
- Reworked `package_rom.py` to derive memory-map ranges from the actual linker map, so monitor/BASIC end addresses and INIT cannot become stale. Added cross-platform Python build wrapper and Windows batch entry point.
- Added `DATASHEET_AUDIT.md` and `PROGRAMMING.md`; updated BIOS, hardware, simulator and terminal instructions. Preserved Microsoft source, cc65 conversion source, converter/formatter and both MIT licence notices.
- No PCB or schematic files were edited. Schematic/PCB parity: 115 components, 539 connected pads, zero mismatches. Address decoder: all 65,536 addresses select exactly one target. `verify_rev_p.py` passes.
- `python3 firmware/tests/test_bios.py` passes all three suites. PCBKit native device planner still cannot execute the R65C02P3; py65 remains the independent CPU simulator. No physical board, EEPROM or UART has been bench-tested.
- Current image: `firmware/build/revp_ms_basic.bin`, 32,768 bytes, SHA-256 `46187fdf6eb17039445a69e19dc2deee71cf02759faebcf597138230c75d0107` (rebuild before use; checksum file is authoritative).

Files changed in this hardening pass: `src/bios.s`, `src/monitor.s`, `prepare_msbasic.py`, `sim/revp_hardware.py`, `tests/test_revp_rom.py`, `tests/test_bios_edgecases.py`, `tests/test_io_peripherals.py`, `tools/package_rom.py`, build wrappers, README and firmware docs. Release package is `firmware/revp_firmware_simulator.zip`.

Next: the reproducible serial monitor/BASIC baseline is ready for software use. Remaining work is optional executable keypad/MAX7219 drivers and physical bench verification after assembly; neither is claimed complete.

## 2026-12-02 21:27 SGT — authoritative candidate audit and monitor compatibility refinement

- Re-inspected the authoritative `revP_7805_candidate_ttl5v/board.kicad_pcb`, matching `board.kicad_sch` and nested `DESIGN.md`. The active candidate is 240 × 200 mm, two-layer, with R65C02P3 at 1 MHz, 32 KiB SRAM, AT28C256E EEPROM, W65C22S VIA, MC68B50 ACIA, MAX7219 and the 4×5 diode-isolated keypad. No PCB or schematic files were changed.
- Re-ran the candidate-local guard: PASS. It confirms all passive pads plated THT, no SMD pads, four M3 mounting holes, eight displays, 4×5 keypad, TTL-only J3, separate fused J4 power, exact CPU/VIA/ACIA critical pin maps, independent CPU/ACIA clock domains and 57,600-baud timing. Re-ran address decode: PASS for all 65,536 addresses (32,768 SRAM, 32,750 ROM, 16 VIA, 2 ACIA). Re-ran schematic/PCB parity: 115 components, 539 connected pins, 35 explicit NC pins, zero net mismatches.
- Confirmed the ACIA path from the candidate schematic/PCB and the component audit: U5 MC68B50 at `$8010/$8011`; Y1 1.8432 MHz / U11A ÷2 = 921.6 kHz; async `/16` = 57,600 baud. BIOS control is `$03` master reset then `$15` (8N1, interrupts disabled); status flags are RDRF bit 0, TDRE bit 1, FE/OVRN/PE bits 4–6. CTS/DCD are grounded and J3 is TTL-only GND/TX/RX.
- Licence/provenance review: Microsoft's official archived `microsoft/BASIC-M6502` repository identifies the 6502 BASIC 1.1 source and MIT licence. The exact original `m6502.asm` and licence are retained; the ROM uses the cc65-converted minimal source and keeps the conversion provenance. The original Woz Monitor listing remains without a clear reuse licence, so no historical monitor source is copied; the monitor is clean-room Woz-behaviour-compatible code. No Apple-1 Integer BASIC is included.
- Rebuilt the 32 KiB ROM with bundled ca65/ld65 and ran the full py65 suite successfully. Added an eight-byte examine line (closer to the Woz Monitor's familiar memory-dump behaviour) and expanded BIOS tests to exercise FE, OVRN, PE and combined receive errors. All ROM/monitor/BASIC/BIOS/VIA/MAX7219 tests pass.
- Current ROM SHA-256: `39672a58b57c0e797f13cac6ec1376975053191bb5497c1d9d82e6851fa544a2`. The linker map and human-readable memory map were regenerated from the actual linked segments.
- Files changed this run: `firmware/src/monitor.s`, `firmware/tests/test_revp_rom.py`, `firmware/tests/test_bios_edgecases.py`, `firmware/README.md`, `firmware/docs/TERMINAL.md`, `firmware/build/*` (generated ROM/map/listings/hash), and this progress log. A pre-change monitor copy is preserved at `firmware/archive/monitor_pre_8byte_examine_20261202.s`.
- Outstanding: no physical board has been assembled; UART electrical levels, ACIA E timing, reset timing, EEPROM programming and display current remain bench-only. The executable baseline is serial-console only; keypad and MAX7219 are modelled and tested separately but do not yet have interactive monitor/BASIC drivers. Next work is to package the latest source/image, perform a clean build from a fresh checkout and retain the first-power-up/loopback checklist for the real board.

## 2026-12-02 21:36 SGT — reproducible package and BIOS timeout propagation

- Hardened `BIOS_PUTS`: it now stops on the first `BIOS_PUTC` timeout, returns carry set and leaves `BIOS_ERROR=1`, instead of continuing after a dropped character. Added an emulator regression test for this failure path. The ACIA status, receive error and pushback tests continue to pass.
- BIOS_MISC is now `$F120-$F13D`; `BIOS_STATUS=$F138`, NMI stub `$F13C`, IRQ stub `$F13D`. The linker map, vectors, ROM memory map and `BIOS_API.md`/`HARDWARE_MAP.md` were regenerated or synchronized.
- Created `firmware/package_firmware.py` and refreshed `firmware/revp_firmware_simulator.zip` (53 files, includes original Microsoft `m6502.asm`, MIT notices, converted source, firmware source, build scripts, ca65/ld65, listings, linker map, symbol file, ROM, simulator, tests and bench instructions).
- Extracted that exact ZIP into a clean `/tmp` directory, rebuilt with the bundled assembler/linker, ran all three emulator test groups and verified the SHA file. Clean-build ROM matches the project ROM byte-for-byte: 32,768 bytes, SHA-256 `5bacdfdaf7fd45c7dd2986b758b74beb10ee0bae45d31b865171ec1e8a0f0f1b`.
- Current software checks: monitor eight-byte examine/deposit/run; BASIC startup, numeric and floating-point arithmetic, string variables/PRINT, IF/THEN, stored FOR/NEXT program, INPUT, GET and Ctrl-C; BIOS TX timeout, Puts timeout propagation, nonblocking empty RX, FE/OVRN/PE (including combined flags), pushback; VIA keypad row/column and diode isolation; MAX7219 shift/latch. All pass in py65.
- The authoritative PCB and schematic were not edited. Their current SHA-256 values remain recorded in the run notes: PCB `a5053a3b2d7037c890345d18c5709fe64931c9c0f0407c066017e97855658c43`; schematic `c4e0579fa063fff8a27f11770706ddd6bd51cddb0f5765e22704ea9adbf9db0f`.
- Files changed in this pass: `firmware/src/bios.s`, `firmware/tests/test_bios_edgecases.py`, `firmware/docs/BIOS_API.md`, `firmware/docs/HARDWARE_MAP.md`, `firmware/docs/PROVENANCE.md`, `firmware/package_firmware.py`, `firmware/revp_firmware_simulator.zip`, regenerated `firmware/build/*`, `firmware/archive/bios_pre_puts_timeout_20261202.s`, and this progress log.
- Baseline status: reproducible, software-tested serial monitor + Microsoft BASIC ROM is ready for the first hardware bench session. Not verified: real ACIA UART, oscillator and E timing, power rail under load, EEPROM programming/readback, reset waveform, and thermal behaviour. The keypad and MAX7219 have tested simulator models but no executable front-panel drivers in this baseline. The bench procedure is in `docs/PROGRAMMING.md`; do not treat emulator success as physical validation.


## 7 December 2026 — SRAM EEPROM updater

- Added a ROM bootstrap at $F140 that copies the 680-byte page engine from $F180 into SRAM at $4000 before any EEPROM write.
- Added monitor command P. The page engine uses only SRAM code and local ACIA polling routines, so it can rewrite the BIOS, monitor and its own ROM image safely.
- Added a 512-page serial protocol: big-endian page index, 64 data bytes and CRC-16/CCITT-FALSE. Page 0 requires the first 18 I/O-overlay bytes to remain $FF.
- Added CE-controlled AT28C256 page writes using VIA PB7 as /WE, DDRA input mode and the same data byte on VIA ORA to make each CE-high latch pulse. PB7 is restored high and VIA directions restored on success or abort.
- Added bounded DQ7 polling and full readback comparison of every writable byte before ACK.
- Added host utility tools/flash_eeprom.py; it waits for the monitor prompt, sends P, transfers all pages and retries CRC NAKs.
- End-to-end py65 test PASS: all 512 pages transferred; 32,750 writable EEPROM bytes accepted and read back; PB7 write protection restored; reset completed.
- Host CRC test PASS against the standard 0x29B1 test vector.
- Not physically verified: CE/WE/OE waveforms, tBLC/tWC timing, real EEPROM data polling, serial adapter compatibility and full-image bench readback still require the first assembled board.