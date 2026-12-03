#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Pure standard library, deterministic.
"""

import os

ENTRY = "I stayed alive on 1% through your entire 47-slide deck just to die on the one slide you never saved."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, one line.
    assert 1 <= len(ENTRY) <= 200, "entry length outside 1-200 gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
