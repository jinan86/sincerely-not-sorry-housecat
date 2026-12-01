#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- a housecat's shameless apology for knocking
a full cup of coffee onto a keyboard -- to /output/entry.txt.

Deterministic, no dependencies, no network, no file reads outside this
repository. Set OUTPUT_DIR to override the output directory when testing
locally (default: /output).
"""

import os
import sys

SENTENCE = (
    "I am sorry your coffee drowned the keyboard, but you left the mug on "
    "the edge of my warmest napping spot, so I gave the keys the bath they "
    "were clearly begging for."
)


def main() -> int:
    sentence = SENTENCE.strip()
    if not sentence or sentence.isspace():
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if not 1 <= len(sentence) <= 200:
        print(f"error: sentence is {len(sentence)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    if sentence.count(".") != 1 or not sentence.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    print(f"wrote {len(sentence)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
