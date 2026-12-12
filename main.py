#!/usr/bin/env python3
"""Entry for: Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the wallet's own voice, to /output/entry.txt.
The kit gate requires UTF-8 text of 1 to 200 characters, not only
whitespace; validate_entry enforces that (plus the one-line rule from
the brief) before anything is written, so a future edit to ENTRY that
breaks the gate fails loudly here instead of silently at grading.
Set OUTPUT_DIR to redirect the output directory for local testing.
"""

import os
from pathlib import Path

ENTRY = (
    "Rent took the couch, your cousin's wedding envelope took the bed, "
    "a 2am kebab took my dignity: I'm a crime scene with a loyalty card."
)

MAX_CHARS = 200  # kit gate: /output/entry.txt must be 1..200 characters


def validate_entry(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    line = validate_entry(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
