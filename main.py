#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe for making Madam Moiselle perfume at home —
an original "inspired by" recreation from the public scent notes — to
/output/entry.txt.

Top: orange, mandarin, bergamot, orange blossom. Heart: Turkish rose,
jasmine, ylang ylang, mimosa. Base: patchouli, white musk, vanilla,
vetiver, tonka, opoponax. The commercial formula is proprietary; this
recipe does not claim to reproduce it.

Design notes: every one of the 14 public notes appears, grouped in the
classic top/heart/base pyramid, with drop counts as the proportions and
30 ml of perfume alcohol as the dilution. Four weeks is the maceration
time a home blend needs for the base notes to settle. The safety line
covers the two real home risks: an undiluted-oil skin reaction (patch
test first) and citrus oils turning phototoxic in sunlight.

make.fun competition:
https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374
"""

import os

ENTRY = (
    "Madam Moiselle: 30ml perfume alcohol, drops: top orange 4, mandarin 3, "
    "bergamot 2, orange blossom 3; heart Turkish rose 3, jasmine 2, ylang "
    "ylang 2, mimosa 1; base patchouli 2, white musk 2, vanilla 2, vetiver "
    "1, tonka 1, opoponax 1. Macerate 4 wks. Patch-test; citrus+sun burns."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space. Fail loudly here rather than shipping invalid.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
