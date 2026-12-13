#!/usr/bin/env python3
"""A wallet files its Yelp review.

Voice notes: the wallet is not angry, it is tired. It has carried
receipts instead of money, survived the pre-payday drought, and
witnessed a 2 a.m. purchase justified by guests who do not exist.
Two stars, because at least it gets carried everywhere.
"""

import os

REVIEW = (
    "Two stars: he feeds me receipts, starves me before payday, and at "
    "2 a.m. buys a second air fryer 'for guests' we have never once had."
)

GATE_LIMIT = 199  # characters, per the bounty rules


def publish(review: str) -> None:
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(review + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    # One line, inside the gate, stars and all.
    assert len(REVIEW) <= GATE_LIMIT and "\n" not in REVIEW
    try:
        publish(REVIEW)
    except OSError:
        pass
    print(REVIEW)
