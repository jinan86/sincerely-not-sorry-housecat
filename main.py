#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

One sentence, written by the cat: an apology for the coffee that drowned
the keyboard, with zero genuine regret in it.

The program is deterministic and self-contained: no dependencies, no
network, no reading of files outside this repository. It validates the
sentence against the competition rules and writes it to
/output/entry.txt (override the directory with OUTPUT_DIR when testing
locally).
"""

import os
import sys

# The apology, assembled from three beats: the "sorry", the blame, and
# the punchline landing in the last few words.
BEATS = (
    "I am sorry your coffee drowned the keyboard, ",
    "but you left the mug teetering on the edge of my warmest napping spot, ",
    "so I gave the keys the bath they had clearly been begging for.",
)

SENTENCE = "".join(BEATS).strip()

MAX_CHARS = 200
MIN_CHARS = 110  # competition target band is 110-180 chars; enforce the floor
FORBIDDEN = "!?;:"


def validate(sentence: str) -> str | None:
    """Return an error message if the sentence breaks a rule, else None."""
    if not sentence or sentence.isspace():
        return "sentence is empty"
    if len(sentence) < MIN_CHARS:
        return f"sentence is {len(sentence)} chars, under the {MIN_CHARS} minimum"
    if len(sentence) > MAX_CHARS:
        return f"sentence is {len(sentence)} chars, over the {MAX_CHARS} limit"
    if sentence.count(".") != 1 or not sentence.endswith("."):
        return "entry must be exactly one sentence ending in a single period"
    if any(ch in sentence for ch in FORBIDDEN):
        return "entry must not contain !, ?, ; or :"
    if not sentence.startswith("I "):
        return "entry must be in the cat's own voice"
    return None


def main() -> int:
    error = validate(SENTENCE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    print(f"wrote {len(SENTENCE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
