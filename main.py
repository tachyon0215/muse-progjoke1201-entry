#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Funniest Programmer Joke": the dark-mode setup
escalates through a triple list whose last item - people who say
'quick question' - is the fresh workplace punch.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Why do programmers prefer dark mode? Because light attracts bugs, standups, and people who say 'quick question.'"
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def entry_bytes() -> bytes:
    """Return the exact bytes the grader reads from entry.txt."""
    payload = TEXT.encode("utf-8")
    if not payload.endswith(b"\n"):
        raise ValueError("entry must end with a newline")
    if len(payload) < 2:
        raise ValueError("entry is empty")
    return payload


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
