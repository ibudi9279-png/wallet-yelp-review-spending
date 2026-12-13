#!/usr/bin/env python3
"""Write a wallet's one-line Yelp review of its owner's spending.

Candidate selection: about ten lines were drafted and the stock field
(2 a.m. snacks, a forgotten meditation app, "would not be carried again",
an emergency twenty, receipts and lint) was discarded first. The winner
uses a betrayal only a wallet can report -- the owner buys its slimmer
replacement with the card stored inside it -- layered with an exact time,
an exact price, the loyalty cards and ex's photo it is stuffed with, and
the 37 cents left behind, closing on a short warning to the replacement.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ At 11:17 p.m., using my own card, he bought my $39.99 slimmer "
    "replacement 'for travel,' then stuffed me with 14 loyalty cards, his "
    "ex's photo, and 37¢. It arrives Thursday. I hope it runs."
)
MAX_CHARS = 199


def validate(text: str) -> None:
    """Exit 1 if the line breaks the gate: 1-199 chars, one non-blank line."""
    if not text.strip() or "\n" in text or "\r" in text:
        print("entry must be one non-blank line", file=sys.stderr)
        raise SystemExit(1)
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        raise SystemExit(1)
    if not text.startswith("★"):
        print("entry must open with a star rating", file=sys.stderr)
        raise SystemExit(1)


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
