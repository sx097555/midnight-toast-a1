#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast.

Entry for the make.fun "The Midnight Toast Recipe Contest":
one slice of bread plus at most four ordinary pantry ingredients,
written to /output/entry.txt (1-600 characters, UTF-8).
"""

import os

ENTRY = """Midnight Honey-Chilli Crunch Toast

One thick slice of white bread, toasted golden at the edges and still pillowy in the middle.

While it is hot, spread on a knob of salted butter until it melts into every crumb. Drizzle a lazy ribbon of honey in slow zigzags. Scatter a pinch of chilli flakes, then finish with a whisper of flaky sea salt.

Sweet, salty, warm — with a slow tingle of heat at the back of your throat. No pan, no knife skills, no washing up beyond the plate. Three minutes to make, gone in thirty seconds."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
