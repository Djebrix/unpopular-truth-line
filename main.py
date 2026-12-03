#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest line about everyday life to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

LINE = "Nobody checks their phone because something happened; they check it because nothing did and the silence feels worse."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
