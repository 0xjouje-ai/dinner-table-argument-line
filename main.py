#!/usr/bin/env python3
"""The Dinner Table Argument Line -- make.fun bounty entry.

Writes one plain-text sentence, a single line, giving an unpopular food
opinion that could spark an argument at any dinner table, to
/output/entry.txt (1-180 characters, about 25 words).
"""

import os

LINE = "Your grandmother's secret ingredient was never love, it was butter \u2014 a frankly irresponsible amount of butter."

def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
