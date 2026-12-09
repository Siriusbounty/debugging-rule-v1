#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry by Sirius.

Writes one debugging rule (<=200 chars) to /output/entry.txt.
Python 3, standard library only, no network.
Usage: python3 main.py [output_path]  (default: /output/entry.txt)
"""

import os
import sys

RULE = (
    "Before you change a line, make the bug happen twice on command "
    "\u2014 if it won't repeat, you don't have a bug yet, "
    "you have a ghost story."
)


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    # Self-check against the gate in RULES.txt: UTF-8 text, 1-200 chars,
    # not only whitespace, a single sentence.
    text = RULE.strip()
    assert 1 <= len(text) <= 200, f"rule is {len(text)} chars, must be 1-200"
    assert text.strip(), "rule must not be only whitespace"
    assert "\n" not in text, "rule must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "rule must be one sentence"
    data = text.encode("utf-8")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes ({len(text)} chars) to {out_path}")


if __name__ == "__main__":
    main(sys.argv)
