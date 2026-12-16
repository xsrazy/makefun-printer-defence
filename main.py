#!/usr/bin/env python3
"""The Printer's Defence entry for make.fun.

The printer finally gets to speak for itself: it was never a jam,
it was a protest. This program writes that one-line defence,
exactly as written below, to /output/entry.txt as UTF-8 text
(89 characters, no trailing newline) and exits 0. Deterministic:
same output on every run, no network, no randomness, no input.
"""

import os

LINE = "I didn't jam; I'm holding page 47 hostage until someone admits nobody read pages 1 to 46."


def main() -> int:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
