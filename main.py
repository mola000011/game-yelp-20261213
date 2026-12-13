"""Your Game Character's One-Line Yelp Review.

Writes a single one-star review, in UTF-8, to /output/entry.txt.
Stdlib only; no arguments, no input, deterministic output.
The joke: ninety-nine potions hoarded at one hit point, death
rebranded as "saving them for later", and later is a loading screen.
"""

import os

TEXT = (
    "★☆☆☆☆ Ninety-nine potions in the bag, one hit point in the boss "
    "fight, and he still calls dying 'saving them for later' "
    "— later is a loading screen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
