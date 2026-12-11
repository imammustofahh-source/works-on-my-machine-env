"""It Works on My Machine: write the excuse line to entry.txt.

Specific confession over generic bug joke: the undocumented .env file,
a cache from March, and a timezone that lies about the day are the three
exact differences between the one laptop and production.
"""
import os
from pathlib import Path

ENTRY = (
    "It works on my machine, because my machine has the one undocumented "
    ".env file, a cache from March, and a timezone that politely lies "
    "about what day it is in production."
)

assert len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY  # one line only, no thread

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
