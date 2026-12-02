#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt.
One slice of bread, four ordinary pantry ingredients.
"""

from pathlib import Path

ENTRY = """THE MIDNIGHT CRUNCH TOAST

One thick slice of white bread. Four pantry staples: salted butter, crunchy peanut butter, runny honey, chilli flakes.

1. Toast until deep gold and crisp at the edges -- it should shatter, not bend.
2. Butter it hot, so it melts into every crumb.
3. Spread 1 tbsp crunchy peanut butter edge to edge.
4. Drizzle 1 tsp honey in slow zigzags, then scatter a good pinch of chilli flakes.
5. Eat at once, over the sink, while the honey is warm and the chilli starts to glow.

Sweet, salty, nutty, with a slow midnight burn. Five minutes, one plate, nothing to wash up.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
