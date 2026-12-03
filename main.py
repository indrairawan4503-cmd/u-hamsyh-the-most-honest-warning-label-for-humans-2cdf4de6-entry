#!/usr/bin/env python3
"""Variant B — SIDE EFFECTS.

Writes one drug-style warning label for a human being to /output/entry.txt.
Deterministic: same bytes every run, no randomness, no network, no clock.
"""

import os

LABEL = "May cause drowsiness, sudden overconfidence, and nodding along to instructions you stopped understanding halfway through."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)
    try:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LABEL)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
