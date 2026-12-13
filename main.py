#!/usr/bin/env python3
"""Write a DIY Coco Mademoiselle-inspired perfume recipe to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = """Coco, Kitchen-Table Edition - 10 ml rollerball
Need: 10 ml roller bottle, jojoba/fractionated coconut oil, droppers.
28 drops total. Top: Sicilian orange 6, FCF bergamot 5. Heart: May rose 5, jasmine 4, lychee fragrance oil 3. Base: patchouli 2, vetiver 1, vanilla 1, white musk fragrance oil 1.
Twist: build backwards - base, heart, citrus last - so the patchouli-vetiver 'suede coat' waits for the sparkle; lychee keeps it juicy, not powdery.
1) Drops into bottle in that order. 2) Fill to neck with carrier (about 8.5 ml, about 14% scent). 3) Cap, roll between palms 30 seconds. 4) Rest overnight (8-12 hours); wear next morning, shake before use.
Patch-test inner elbow first; FCF bergamot avoids sun sensitivity. All oils are common craft-shop finds. Inspired-by only."""


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
