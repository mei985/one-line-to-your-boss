#!/usr/bin/env python3
"""Write the one-line entry for the make.fun competition."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Funny how my review said 'exceeds expectations' in every box except pay, "
    "where you found a frozen budget, bad timing, and a nephew who needed "
    "my promotion more."
)
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate: one UTF-8 line of 1-200 characters."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    text.encode("utf-8")  # raises if the text cannot be written as UTF-8


def main(argv: list[str]) -> int:
    output_dir = Path(argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    validate(ENTRY)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise RuntimeError("written entry does not match the intended entry")
    print(f"Wrote {len(written)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
