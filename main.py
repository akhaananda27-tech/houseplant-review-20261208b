#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Reads the review line from review.txt next to this file, prints it,
and writes exactly that line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    line = (HERE / "review.txt").read_text(encoding="utf-8").rstrip("\n")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
