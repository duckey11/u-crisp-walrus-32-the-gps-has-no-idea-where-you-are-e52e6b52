#!/usr/bin/env python3
"""Entry for make.fun: The GPS Has No Idea Where You Are.

Writes one GPS one-liner to /output/entry.txt. The line is a fixed
string, so every run produces byte-identical output.
"""

import os
from pathlib import Path

# The joke, in the GPS's own calm voice. It opens with the unit's most
# confident phrase ("You have arrived at your destination"), then names
# one concrete wrong place (a boarded-up laundromat in Ohio, 400 miles from
# the hotel), and the machine saves face with a technicality: the place
# is still, technically, a building. The laugh comes from the situation
# (utterly lost) plus the machine's cheerful confidence, not from a
# recalculating gag.
JOKE = (
    "You have arrived at your destination: a boarded-up laundromat in Ohio, "
    "which is 400 miles from your hotel but still technically a building."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character, 1 to 200.
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
