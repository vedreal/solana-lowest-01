[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/vedreal/solana-lowest-01/rank.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/vedreal/solana-lowest-01/reward.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

# Solana's Lowest Price in the Next 24 Hours

A make.fun entry: one line predicting the lowest SOL price in USD over
the next 24 hours, plus a short reason. The program writes that line to
`/output/entry.txt`.

## The entry (104 characters)

SOL bottoms at $57.23 in the next 24 hours: two rejections at $61.05 resistance, sellers now target $57.

## How it was chosen

Seven candidate lines were drafted and scored in writing against every
criterion in the judge rubric (specific price first, then exact number,
boldness, concrete reason, tightness) in `CANDIDATES.md`. The winner is
a bold call below the last two days' lows ($58.58 on Dec 8, $58.68 on
Dec 7), anchored on a real level: two rejections at $61.05 resistance,
with $57.23 the published downside target. At research time (Dec 9,
2026) SOL traded around $59.90, down about 15% over 7 days and 31%
over 30 days, so a $57.23 low is a real leg down, not a guess.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, Python 3 standard library only, no network. The program
asserts the entry is 1 to 180 characters before writing it.
