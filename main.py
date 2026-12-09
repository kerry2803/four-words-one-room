#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — entry writer (make.fun bounty).

Writes the single-line entry to /output/entry.txt.
Gate: UTF-8, exactly one line, 1-140 characters.
Python standard library only; no network, no clock, no randomness.
"""
import os

LINE = "Sunday dinner, Dad halfway through the holiday story. Well, at least Mum doesn't know about the— oh. Mum. Hi. You're right there."

OUT = "/output/entry.txt"


def main():
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"entry length {len(LINE)} outside 1-140")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be whitespace-only")
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back verification: fail hard if the file on disk is not exactly LINE.
    with open(OUT, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit(
            f"read-back mismatch: entry.txt is {len(written)} chars, expected {len(LINE)}"
        )


if __name__ == "__main__":
    main()
