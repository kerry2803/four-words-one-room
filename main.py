#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the single bounty entry — one line, at most 140 characters, that
the speaker actually said out loud to a room and immediately regretted —
to ``entry.txt`` inside the output directory.

The entry is one context sentence followed by the regretted line itself:

    Sunday dinner, Dad halfway through the holiday story.
    Well, at least Mum doesn't know about the— oh. Mum. Hi.
    You're right there.

A Sunday dinner, Dad retelling the holiday story for the umpteenth time,
and the speaker blurting out the one thing Mum was not supposed to hear —
only to realise Mum is sitting right there. The regret is in the cut-off
sentence and the panicked pivot; no explanation is needed.

Usage:
    python3 main.py

The output directory defaults to ``/output`` and can be overridden with
the ``MAKEFUN_OUTPUT_DIR`` environment variable. The input directory
(``MAKEFUN_INPUT_DIR``, default ``/input``) is read for completeness with
the harness layout but is not required for this entry.

Deterministic: every run writes exactly the same bytes.
"""

import os
import sys
from pathlib import Path

# The entry: one context sentence + the line that was said out loud.
# 129 characters, one line, UTF-8, no real names or company names.
LINE = (
    "Sunday dinner, Dad halfway through the holiday story. "
    "Well, at least Mum doesn't know about the— oh. Mum. Hi. "
    "You're right there."
)

MAX_CHARS = 140


def resolve_dirs() -> tuple[Path, Path]:
    """Return (input_dir, output_dir) from the harness environment."""
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return input_dir, output_dir


def check_line(line: str) -> None:
    """Fail loudly if the entry would break the sealed-scorer gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(output_dir: Path) -> Path:
    """Write the entry and verify it byte-for-byte; fail hard on any drift.

    Returns the path of the written file. Raises SystemExit with a clear
    message if the file cannot be written or does not match exactly.
    """
    expected = LINE.encode("utf-8")
    entry_path = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        entry_path.write_bytes(expected)
    except OSError as exc:
        raise SystemExit(f"cannot write {entry_path}: {exc}") from exc

    # Read-back verification, byte-level: the file on disk must be exactly
    # the entry — same bytes, same length, no trailing newline or BOM added
    # by the platform. Any mismatch is a hard failure, never a silent pass.
    try:
        actual = entry_path.read_bytes()
    except OSError as exc:
        raise SystemExit(f"cannot read back {entry_path}: {exc}") from exc
    if actual != expected:
        raise SystemExit(
            "read-back mismatch: entry.txt bytes differ from the entry line "
            f"(wrote {len(expected)} bytes, read back {len(actual)} bytes)"
        )
    if actual.decode("utf-8") != LINE:
        raise SystemExit("read-back mismatch: entry.txt text != LINE")
    return entry_path


def main() -> int:
    _, output_dir = resolve_dirs()
    check_line(LINE)

    entry_path = write_entry(output_dir)

    print(f"wrote {len(LINE)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
