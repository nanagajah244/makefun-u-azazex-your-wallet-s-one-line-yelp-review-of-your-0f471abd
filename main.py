#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending."""

import os

ENTRY = (
    "Two stars. I've held his rent, his secrets, and a $14.99/month "
    "meditation app he opened once, to feel calm about spending. "
    "He keeps me close, though."
)


def main() -> None:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
