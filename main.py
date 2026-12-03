#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Deterministic one-liner entry for make.fun competition
u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

Writes exactly one line (<= 280 chars) to /output/entry.txt.
"""

import os

ENTRY = (
    "I read your three breakup paragraphs twice, drafted a 400-word reply, "
    "then my thumb slipped and sent just k — my shortest, truest review ever."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
