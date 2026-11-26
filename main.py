#!/usr/bin/env python3
"""One Star for Monday.

Writes a single-line, one-star review of Monday — written as though
Monday were a restaurant — to /output/entry.txt.
"""

import os
import sys

REVIEW = (
    "One star. Monday served the same grey dish again, waiter ignored us, "
    "and the weekend came as a side, already cold. Never coming back."
)


def main() -> int:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
