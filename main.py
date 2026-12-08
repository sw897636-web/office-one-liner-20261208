#!/usr/bin/env python3
"""The Office One-Liner Open entry for make.fun.

Writes one office joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
No network, no secrets, no arguments.
"""

import os

JOKE = "I asked for a deadline extension and my manager gave me one: the same Friday, but now in bold."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
