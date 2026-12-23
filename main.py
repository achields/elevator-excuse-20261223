#!/usr/bin/env python3
"""Elevator excuse: writes the entry line to entry.txt.

The gate accepts UTF-8 text of 1-160 characters on a single
line. This program checks the line, writes it out, and reads
the file back to prove the bytes survived the trip.
"""
import os
import sys
from pathlib import Path

LINE = (
    "I stopped between 7 and 8 on purpose: the man from 8 jabs "
    "my Close Door button like it owes him money, so now he can "
    "listen to my cables decide."
)
LIMIT = 160


def validate(text: str) -> None:
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"{len(text)} chars; gate allows 1-{LIMIT}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if "http" in text:
        raise SystemExit("entry must not contain links")


def main() -> int:
    validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    raw = (LINE + "\n").encode("utf-8")
    path.write_bytes(raw)
    if path.read_bytes() != raw:
        raise SystemExit("read-back mismatch")
    print(f"{len(LINE)}/{LIMIT} chars, {len(raw)} bytes -> {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
