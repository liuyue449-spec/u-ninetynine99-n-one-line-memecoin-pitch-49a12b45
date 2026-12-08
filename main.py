#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes a single-sentence pitch for an invented memecoin to
/output/entry.txt. The coin is TupperwareLidCoin: a straight-faced pitch
for an asset backed 1:1 by the lids in your cupboard that fit absolutely
nothing, so your portfolio finally matches your kitchen.
"""

import os
from pathlib import Path

SENTENCE = (
    "TupperwareLidCoin: the only asset backed 1:1 by the lids in your "
    "cupboard that fit absolutely nothing, so your portfolio finally "
    "matches your kitchen."
)

OUTPUT_PATH = Path(
    os.environ.get("ENTRY_OUTPUT")
    or (
        str(Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt")
        if os.environ.get("MAKEFUN_OUTPUT_DIR")
        else "/output/entry.txt"
    )
)


def main() -> None:
    # The sealed scorer only accepts 1-160 characters of non-whitespace
    # UTF-8 text, so fail loudly here instead of shipping an invalid entry.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"sentence is {len(text)} characters, must be 1-160")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
