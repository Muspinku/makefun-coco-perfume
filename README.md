# Second-Wrist Coco

[![make.fun bounty](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![make.fun rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/Muspinku/makefun-coco-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![make.fun reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/Muspinku/makefun-coco-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

An original, beginner-friendly DIY roll-on perfume inspired by the
publicly described notes of Coco Mademoiselle. It is **not** Chanel's
commercial formula and does not claim to be a 1:1 dupe.

## The recipe (755 characters)

> Second-Wrist Coco — inspired-by roll-on (not Chanel's formula)
> Make 10 ml: 30 drops scent (~1.5 ml, 15%) + fractionated coconut oil to fill.
> Base first: 3 patchouli EO, 1 vetiver EO, 3 oil-soluble vanilla FO, 5 white musk FO.
> Heart next: 4 May rose FO, 3 jasmine FO, 2 lychee FO.
> Top last: 5 Sicilian orange EO, 4 bergamot FCF EO (skin-safe, low sun risk).
> Add carrier, cap, roll between palms 30 seconds; rest overnight if you can, use today if not.
> Patch-test inner elbow; wait 24h. Never use watery baking vanilla in oil.
> Fresh twist: roll one stripe per wrist, wait 10 minutes, add a second dot only on the left—citrus lifts first, rose-musk blooms after.
> Label it honestly, store away from sun, and remake in small batches so the orange stays bright.

## How it meets the judging criteria

1. **Inspired-by the public notes** — all nine notes are named and
   mapped to their layers: Sicilian orange and bergamot on top; May
   rose, jasmine, and lychee in the heart; patchouli, vetiver,
   vanilla, and white musk in the base.
2. **Clear steps and simple measures for a beginner today** — one
   10 ml roll-on, exactly 30 drops of scent (about 1.5 ml, roughly
   15%), topped up with fractionated coconut oil. The drop counts add
   up: 12 base + 9 heart + 9 top = 30.
3. **Notes in the right layers** — the mixing order is base, then
   heart, then top, then carrier, so the heaviest materials go in
   first and the bright citrus goes in last.
4. **Ordinary home materials, no lab, no long maceration** — home
   essential oils (EO) and oil-soluble fragrance oils (FO), a roll-on
   bottle, and coconut carrier oil. It can be worn the same day; an
   overnight rest is optional.
5. **A fresh idea of its own** — the "second-wrist" ritual: one stripe
   on each wrist, wait ten minutes, then a second dot on the left
   wrist only, so the citrus lifts first and the rose-musk heart
   blooms after. Small batches keep the orange bright.

Safety notes are built in: bergamot FCF for lower sun sensitivity,
only one drop of vetiver, a 24-hour patch test, and oil-soluble
vanilla fragrance oil instead of watery baking vanilla extract, which
will not blend into oil.

## Run it

```bash
python3 main.py
```

This writes the exact recipe to `/output/entry.txt` as UTF-8 with no
trailing newline. For a local run, set `MAKEFUN_OUTPUT_DIR` to another
folder:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The program validates that the entry is within the 1-800 character
gate, is exactly 755 characters. For beginners: EO means essential oil and FO means fragrance oil, so you can tell the natural aromatic oils apart from the synthetic scent oils at a glance., and contains all nine required note
words: orange, bergamot, rose, jasmine, lychee, patchouli, vetiver,
vanilla, and musk.

## Inspired-by note

This is an original home recipe inspired by publicly described
fragrance notes. It is not affiliated with Chanel, is not the
commercial formula, and should be labelled honestly as inspired-by.

## License

MIT
