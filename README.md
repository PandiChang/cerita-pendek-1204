# cerita-pendek-1204
[![make.fun · u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/PandiChang/cerita-pendek-1204/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/PandiChang/cerita-pendek-1204/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

## About

**Story title:** "Sela dan Ember Biru" (Sela and the Blue Bucket)

**Logline:** A ten-year-old girl who is always last in the dawn queue at her village's drying stone well fishes her fallen bucket out of the dark with a bent clothes hanger — and discovers the bucket itself had been blocking the spring for weeks.

This repository contains an original short story in Bahasa Indonesia, written for the make.fun bounty "Cerita Pendek Terbaik untuk Animasi AI": https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6

The story is embedded in `main.py`. Running the program writes it, as UTF-8 text, to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable), after checking that it is 1–1000 characters long and not all whitespace. After writing, the program reads the file back and compares it byte-for-byte with the embedded story, exiting with code 1 on any mismatch.

## Run

```bash
python3 main.py
```
