#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes a single witty excuse for being late to work to /output/entry.txt
(with a local output/entry.txt fallback if /output is not writable).

Gate (from the kit's competition.yaml): the file must be UTF-8 text of
1 to 140 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "Traffic was fine. I spent an hour in the driveway rehearsing "
    "how to explain being late."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    chars = len(text)
    assert GATE_MIN_CHARS <= chars <= GATE_MAX_CHARS, (
        f"gate failed: {chars} characters, must be "
        f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    assert text.strip(), "gate failed: entry is only white space"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)
    print(f"[{chars} characters, {len(text.encode('utf-8'))} bytes -> {path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
