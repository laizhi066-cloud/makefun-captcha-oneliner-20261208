"""CAPTCHA One-Liner entry: one line, written to /output/entry.txt."""
from pathlib import Path

# 115 chars, single line.
ENTRY = "Select all images with a boat. There is no boat. There has never been a boat. This is how I learn who panics first."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
