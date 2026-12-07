#!/usr/bin/env python3
"""Write the GPS entry line to the make.fun output directory.

Stdlib only, no network, deterministic: repeated runs produce
byte-identical output.
"""

import os

ENTRY = "Congratulations \u2014 you have arrived at your destination. Premium members can see where it is."


def validate(text):
    """Gate check from competition.yaml: 1-200 chars, not only whitespace."""
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
