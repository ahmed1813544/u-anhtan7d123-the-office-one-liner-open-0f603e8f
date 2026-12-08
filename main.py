#!/usr/bin/env python3
"""The Office One-Liner Open - writes one joke about office life."""

import os

JOKE = (
    "I asked IT to fix my laptop. They asked if I'd tried turning it off "
    "and on again. I said I'd tried that on my job \u2014 it came straight back "
    "on, and now it won't stop emailing me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
