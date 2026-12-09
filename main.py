#!/usr/bin/env python3
"""Entry program for make.fun bounty: ETH Tomorrow — Sharpest Price Call Wins.

Prints a one-sentence ETH next-day price prediction: direction, one
catalyst, and an exact invalidation price. The invalidation price is the
level that proves the call wrong if ETH closes above it.
"""

SENTENCE = "ETH drifts lower toward $1,410 tomorrow as the -32% month-long slide keeps buyers sidelined; invalidated on a close above $1,467."


def main() -> None:
    print(SENTENCE)


if __name__ == "__main__":
    main()
