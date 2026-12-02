#!/usr/bin/env python3
"""Drama Queen Houseplant entry.

Writes one line spoken by a neglected houseplant to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output). The
line accuses its owner of watering a plastic fern while the real plant
goes nineteen days without a drop, and closes on a deadpan invitation
to take all the time in the world. Pure stdlib, fully deterministic.
"""

import os

LINE = (
    "You watered the plastic fern twice. I watched. "
    "I, the living plant, am on day nineteen without a drop. "
    "Please, darling, take your time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
