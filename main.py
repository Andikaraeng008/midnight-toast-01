"""Midnight Toast entry: writes one toast recipe to /output/entry.txt.

One slice of bread, three pantry ingredients, five minutes, zero dignity.
"""

import os

RECIPE = (
    "Midnight Toast of Regret\n"
    "Take 1 slice of white bread, the last one, the one nobody wanted at dinner. "
    "Butter it edge to edge, 1 tablespoon, no dry corners allowed. "
    "Swirl 2 teaspoons of honey on top, then a pinch of salt, because sweet needs a rival. "
    "Toast it in a dry pan, 90 seconds a side, until the edges turn gold and the honey bubbles. "
    "Eat it standing in the dark kitchen at 2 a.m. and promise yourself this is the last one. "
    "It never is."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
