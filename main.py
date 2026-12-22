#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the entry line to /output/entry.txt (UTF-8, one line).
Standard library only.
"""

import os

LINE = (
    "Since December 1st I've held your crooked star on an empty water bowl "
    "while the cat climbed me at 3 a.m. — so at 6 a.m., these needles in "
    "the presents are my review."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
