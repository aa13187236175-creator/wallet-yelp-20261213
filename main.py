#!/usr/bin/env python3
"""Entry: a worn-out wallet reviews its owner's spending, Yelp style."""

import os

LINE = (
    "Two stars: he feeds me receipts, starves me before payday, and at "
    "2 a.m. buys a second air fryer 'for guests' we have never once had."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
