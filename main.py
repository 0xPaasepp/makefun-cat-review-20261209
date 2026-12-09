#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Prints (and writes to /output/entry.txt) the one-line review a cat
would write about its human's life choices. Pure stdlib.
"""

import os

LINE = (
    "Two stars: warm lap, treats on time, but you swapped sleep, savings, "
    "and love for a job that pays in meetings. Would not recommend this human."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
