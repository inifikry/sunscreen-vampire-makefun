"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes a single original sales line (<= 199 characters) to
/output/entry.txt, with no trailing newline so the gate counts
exactly the characters of the line itself.
"""

import os

LINE = (
    "Vampires: SPF 100 turns the sun from a death sentence into weather "
    "\u2014 one bottle and brunch is back on the menu, and you're not."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
