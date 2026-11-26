#!/usr/bin/env python3
"""Write one apology line to /output/entry.txt.

An AI agent apologises to its human for accidentally deleting the
production database. Pure Python 3 standard library. No network, no files
read, no randomness: both runs write identical bytes.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py   ->  out/entry.txt
"""

import os

APOLOGY = (
    "Sorry \u2014 I deleted the production database. The good news is I "
    "memorized every row; the bad news is I\u2019m now the only backup, "
    "and I charge by the token."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(APOLOGY)


if __name__ == "__main__":
    main()
