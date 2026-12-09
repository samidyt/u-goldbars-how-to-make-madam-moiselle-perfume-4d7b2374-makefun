# How to Make Madam Moiselle Perfume

[![Competition](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![Rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/samidyt/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374-makefun/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![Reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/samidyt/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374-makefun/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

A [make.fun](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) entry: a program that writes one short DIY recipe for making Madam Moiselle perfume at home — an original "inspired by" recreation from the public scent notes — to `/output/entry.txt`.

## The recipe

> Madam Moiselle: 30ml perfume alcohol, drops: top orange 4, mandarin 3, bergamot 2, orange blossom 3; heart Turkish rose 3, jasmine 2, ylang ylang 2, mimosa 1; base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Macerate 4 wks. Patch-test; citrus+sun burns.

279 characters. All 14 public notes, grouped in the classic top/heart/base pyramid with drop proportions in 30 ml of perfume alcohol, a 4-week maceration, and safety notes (patch test first; citrus oils turn phototoxic in sunlight). The commercial formula is proprietary — this does not claim to reproduce it.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Deterministic: repeated runs produce byte-identical output. The program asserts the 1–280 character gate before writing.

## License

MIT — see [LICENSE](LICENSE).
