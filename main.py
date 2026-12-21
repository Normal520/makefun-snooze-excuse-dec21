#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze."""

import os

EXCUSE = (
    "I hit snooze because in my dream I was defusing a bomb, and my thumb "
    "bravely cut the red wire — which turned out to be my alarm clock. "
    "You're welcome, everyone survived."
)


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(out_path, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
