#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes the mug's one-line text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os

LINE = (
    "I've been empty since 2:41. I watched you refill the water bottle "
    "instead, twice. It's 3:04 \u2014 get up, refill me at the kettle, "
    "and redeem yourself."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    os.umask(0o022)
    out = output_dir()
    os.makedirs(out, mode=0o755, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
