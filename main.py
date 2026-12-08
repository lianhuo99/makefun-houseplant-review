#!/usr/bin/env python3
"""A houseplant named Kevin reviews the human who forgot him for 11 days.

The entry is written to entry.txt in the output directory and printed.
"""

import os

ENTRY = "One star: he named me Kevin, forgot Kevin for 11 days, and now calls my brown leaf 'autumnal'."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
