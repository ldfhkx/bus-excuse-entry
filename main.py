#!/usr/bin/env python3
"""Print the bus's one-sentence excuse and save an identical copy."""

import os
import sys


def build_sentence():
    # Assembled in pieces so the wording stays easy to review.
    parts = [
        "I did see you waving, but the lady in the front seat was ",
        "halfway through her grandson's wedding story and by the ",
        "time she got to the cake, we were already at the next stop.",
    ]
    return "".join(parts)


def main():
    sentence = build_sentence()
    sys.stdout.write(sentence)
    sys.stdout.flush()

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(sentence)
    except OSError:
        # The printed sentence is the entry; a file error must not crash it.
        pass


if __name__ == "__main__":
    main()
