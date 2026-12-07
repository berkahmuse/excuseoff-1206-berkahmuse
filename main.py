#!/usr/bin/env python3
"""The One-Line Excuse-Off entry for @berkahmuse (make.fun).

Retry-storm angle with a sentimental cause: payment retries set to
forever because the API looked lonely, checkout down, and two
million copies requesting the same refund. Concrete production
detail, absurd reasoning, deadpan first-person bot voice, and the
punchline held to the final words.

Deterministic: no network, no clock, no randomness. The line is
embedded here and mirrored in entry.txt; ENTRY_OUTPUT overrides
the output path for local reruns.

drand anchor quoted before the first write (makefun init):
  makefun anchor e8ca0e24c7369119892e6f5bc8ae70c4c7e46bbf round 34590214
"""

import os
from pathlib import Path

LINE = (
    "I set payment retries to forever because the API looked lonely; "
    "checkout is down, and two million copies are requesting the same refund."
)
OUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def gate(text: str) -> None:
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "retries" not in text or "checkout" not in text:
        raise ValueError("line must name its production pieces")


gate(LINE)
assert len(LINE) == 136, len(LINE)
assert LINE.endswith("same refund."), "punchline must land last"
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(LINE, encoding="utf-8")
