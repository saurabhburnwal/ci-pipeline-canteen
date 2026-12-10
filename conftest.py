"""Ensure the repo root (where app.py lives) is importable during tests."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
