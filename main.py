#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Writes one short, simple DIY scented candle recipe to /output/entry.txt.
The recipe is an original inspired-by blend built only from the public
notes of Bath and Body Works Mahogany Teakwood: rich mahogany, black
teakwood, dark oak and frosted lavender. It is not the brand's formula.
"""

import os

RECIPE = """Mahogany Teakwood Candle - an original inspired-by blend of the public notes of Bath and Body Works Mahogany Teakwood, not the brand's formula.

For one 240 ml jar: 170 g soy wax, 17 g fragrance oil (10% load), one ECO 10 cotton wick, 15 cm.
Fragrance blend: 7 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender.
1. Stick the wick tab to the centre of the jar and hold the wick upright.
2. Melt the wax in a double boiler to 80°C.
3. Off the heat, add the fragrance oils and stir slowly for 2 minutes.
4. Cool to 55°C, pour slowly, and leave 1 cm of headspace.
5. Let it set undisturbed for 4 hours, then trim the wick to 6 mm.
Cure 14 days before the first burn so the scent binds to the wax.
Safety: never burn for more than 4 hours at a time."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
