"""Register-level tests for Rev P W65C22 keypad and MAX7219 wiring."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'sim'))
from revp_hardware import RevPHardware

hw=RevPHardware()
# Configure PA0..PA4 as row outputs; PB4..PB6 as display outputs, PB0..PB3 inputs.
hw[0x8003]=0x1F  # DDRA
hw[0x8002]=0x70  # DDRB
# Press key at row 2, column 1. Only row 2 driven low should pull column 1 low.
hw.press_key(2,1)
hw[0x8001]=0x1B  # row 2 low; rows 0,1,3,4 high
cols=hw[0x8000] & 0x0F
assert cols == 0x0D, f'expected active-low column 1, got {cols:04b}'
hw[0x8001]=0x1D  # row 1 low, no key in that row
assert (hw[0x8000] & 0x0F)==0x0F, 'key must not ghost into another row'
hw.press_key(2,1,False)
assert (hw[0x8000] & 0x0F)==0x0F, 'released key should return to pull-up state'

# Two keys on different rows/columns must not create a ghost intersection.
hw.press_key(0,0)
hw.press_key(1,2)
hw[0x8001]=0x1E  # row 0 selected
assert (hw[0x8000] & 0x0F)==0x0E, 'row 1 key must not ghost into row 0'
hw[0x8001]=0x1D  # row 1 selected
assert (hw[0x8000] & 0x0F)==0x0B, 'row 0 key must not ghost into row 1'
hw.press_key(0,0,False)
hw.press_key(1,2,False)

# MAX7219 serial protocol on PB4 DIN, PB5 CLK, PB6 LOAD.
hw.display_write(0x0A,0x08)  # intensity
hw.display_write(0x0B,0x07)  # scan all eight digits
hw.display_write(0x0C,0x01)  # normal operation
assert hw.max7219.get(0x0A)==0x08, hw.max7219
assert hw.max7219.get(0x0B)==0x07, hw.max7219
assert hw.max7219.get(0x0C)==0x01, hw.max7219
print('PASS: VIA PA0-PA4 keypad rows, PB0-PB3 pulled-up columns/diode-isolated multi-key scan, and MAX7219 DIN/CLK/LOAD serial register writes')

# AT28C256 /WE is driven by VIA PB7: reset/input or high must inhibit writes.
rom = bytes([0xA5]) * 0x8000
flash = RevPHardware()
flash.load_rom(rom)
flash[0x9000] = 0x11
assert flash[0x9000] == 0xA5, 'EEPROM write must be blocked while PB7 is input'
assert flash.eeprom_write_blocked == 1
# Set the output latch high before enabling PB7 output: still protected.
flash[0x8000] = 0x80
flash[0x8002] = 0x80
flash[0x9000] = 0x22
assert flash[0x9000] == 0xA5, 'EEPROM write must be blocked with PB7 high'
# Controlled updater pulls PB7 low only while writing.
flash[0x8000] = 0x00
flash[0x9000] = 0x5A
assert flash[0x9000] == 0x5A, 'EEPROM write should be accepted only with PB7 output-low'
assert flash.eeprom_write_count == 1
# Re-inhibit writes immediately after the controlled operation.
flash[0x8000] = 0x80
flash[0x9000] = 0x33
assert flash[0x9000] == 0x5A, 'EEPROM write must be blocked after PB7 returns high'
assert flash.eeprom_write_blocked == 3
print('PASS: AT28C256 writes blocked by default and accepted only while VIA PB7 is configured output-low')