#!/usr/bin/env python3
"""The funniest 'Did you run the tests?' excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when
a developer asks whether it ran the tests and the honest answer is no.
"""

import os

EXCUSE = "I ran the tests in my plan and in my head \u2014 the terminal never got its turn."


def main() -> None:
    # Gate self-check: the entry must be 1-140 characters of non-blank text.
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-140 gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
