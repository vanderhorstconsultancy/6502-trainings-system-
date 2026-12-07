#!/usr/bin/env python3
"""Stable cross-platform entry point for the Rev P firmware build."""
from pathlib import Path
import subprocess
import sys
ROOT = Path(__file__).resolve().parent
subprocess.run([sys.executable, str(ROOT / "build_rom.py")], cwd=ROOT, check=True)