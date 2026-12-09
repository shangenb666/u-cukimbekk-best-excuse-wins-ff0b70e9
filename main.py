"""Deadline excuse: the 23:58 timestamp puts the cat's paw two minutes
before the cutoff, Ctrl+Z is a precise mechanism rather than a stock
'computer crashed', and the cat sleeping on the laptop closes the scene."""

import os
import sys
from pathlib import Path

ENTRY = (
    "I missed it because at 23:58 my cat hit Ctrl+Z, erased the last "
    "paragraph, then slept on the laptop like she had filed it herself."
)
MAX_CHARS = 140  # bounty cap: one sentence, at most 140 characters


def validate(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
