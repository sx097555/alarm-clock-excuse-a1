#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes the alarm clock's one-line excuse to /output/entry.txt.
The competition gate requires /output/entry.txt to be UTF-8 text of
1-100 non-blank characters, so the entry is validated before writing.
"""
import os
import sys

ENTRY = "I rang at 6:59, you said 'five more minutes,' and I believed you. Gullible me \u2014 three years running."

# Gate check: single line, non-blank, 1-100 characters.
text = ENTRY.strip()
if not text or "\n" in text or len(text) > 100:
    print(f"ENTRY invalid: {len(text)} chars", file=sys.stderr)
    sys.exit(1)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")

print(f"Wrote {len(text)} characters to /output/entry.txt")
