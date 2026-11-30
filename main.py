#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human the way a guest
would review a hotel stay: food, bed, staff and service, joke inside
the one line. Standard library only.
"""

import os

ENTRY = (
    "Four stars: warm bed, obedient staff \u2014 but the chef steals "
    "bites of my dinner and calls it 'taste-testing.' Complaint "
    "filed with management (me)."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
