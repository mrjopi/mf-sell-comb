#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line (103 characters) to /output/entry.txt.
Standard library only; no network access; fully deterministic:
the same bytes are written on every run.
"""

import os

ENTRY = "Waterproof raincoat, $19 \u2014 forty days of desert sun, sir, and not one drop has ever touched a customer."

def main():
    # Self-check gate: the sealed scorer accepts 1-199 characters.
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit("entry out of range: %d characters" % len(ENTRY))
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
