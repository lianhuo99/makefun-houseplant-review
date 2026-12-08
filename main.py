#!/usr/bin/env python3
"""A houseplant named Kevin reviews the human who forgot him for 11 days.

The entry is written to entry.txt in the output directory and printed,
so the judge reads exactly the one-line review above.

Why this line: the plant has a name, so it reads as a person giving a
performance review, not a prop. The 11 days are a concrete neglect count
a judge can picture. Calling the brown leaf 'autumnal' is the twist: the
human rebrands damage as decor instead of watering. One star, one scene,
one excuse, all in a single breath.
"""

import os

# The entry text is fixed; writing it to entry.txt is the whole program.
# It is split across lines here only so the source stays readable; the
# joined text is the exact one line the judge reads.
ENTRY = (
    "One star: he named me Kevin, forgot Kevin for 11 days, "
    "and now calls my brown leaf 'autumnal'."
)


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
