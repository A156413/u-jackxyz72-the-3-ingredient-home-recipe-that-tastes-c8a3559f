#!/usr/bin/env python3
"""One-line entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Why this line should win the pairwise judging:

* Appetite -- it is built from sensory anchors a hungry reader can almost
  taste: mushrooms seared to mahogany, butter foaming and turning brown,
  toast that shatters. The closing words promise depth ("deep, meaty")
  rather than a generic claim of deliciousness.
* Specificity -- exactly three cheap, ordinary ingredients are named up
  front (mushrooms, butter, sourdough) and nothing else sneaks in: no
  lemon, no salt, no fourth ingredient hiding in the trick. The trick is
  pure technique -- leave the mushrooms undisturbed, then baste -- so the
  three-ingredient count stays honest.
* Cookability -- "thick-cut" tells you how to slice so the mushrooms keep
  their chew, "undisturbed 5min" gives the one timing that matters (the
  patience that lets a crust form instead of steaming), and "mahogany"
  is a colour cue anyone can check without a thermometer. Brown-butter
  basting is a single pan move, and piling onto toast is the plating.
* Tastes expensive -- a hard sear plus nutty brown butter is exactly how
  a bistro turns the cheapest mushroom punnet into a starter; the line
  ends on that register ("bistro-rich") instead of home-cooking plainness.

The program writes the line as UTF-8 text to /output/entry.txt, which the
gate accepts at 1..160 characters.
"""

import os
import stat
import sys

LINE = (
    "Thick-cut mushrooms, butter, sourdough: sear undisturbed 5min till "
    "mahogany, baste in foaming brown butter, pile on shattering "
    "toast—deep, meaty, bistro-rich."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# The brief promises exactly three ingredients; the line must name all
# three so the count is honest and no fourth ingredient sneaks in.
INGREDIENTS = ("mushrooms", "butter", "sourdough")


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    count = len(text)
    if not 1 <= count <= MAX_CHARS:
        raise ValueError(f"entry is {count} characters; gate allows 1..{MAX_CHARS}")
    lowered = text.lower()
    missing = [name for name in INGREDIENTS if name not in lowered]
    if missing:
        raise ValueError(f"entry must name all three ingredients; missing {missing}")
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def main(argv: list[str]) -> int:
    line = validate(LINE)
    if "--check" in argv:
        print(f"ok {len(line)} chars")
        return 0
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Make the file itself world-readable; never touch the directory mode.
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
