#!/usr/bin/env python3
"""Entry for make.fun u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
(The Worst Sentence in a Code Review; Python 3.13, standard library only).

Writes the single line — the worst sentence someone could hear in a code
review — to /output/entry.txt. The text is embedded here, so both runs
write identical bytes.
"""
import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

TEXT = (
    "I'm not saying your PR caused the outage, but the outage "
    "started the exact minute it merged."
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
