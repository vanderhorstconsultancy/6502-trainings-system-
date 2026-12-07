"""Run the Rev P ROM functional and BIOS edge-case regression suites."""
from pathlib import Path
import subprocess, sys
ROOT = Path(__file__).resolve().parents[1]
for name in ("test_revp_rom.py", "test_bios_edgecases.py", "test_io_peripherals.py"):
    subprocess.run([sys.executable, str(ROOT / "tests" / name)], check=True)