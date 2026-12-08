#!/usr/bin/env python3
"""The Office One-Liner Open entry for make.fun.

Writes one office joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
No network, no secrets, no arguments.
"""

import os

JOKE = "My manager approved my deadline extension. Same Friday. Now it's in bold."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
