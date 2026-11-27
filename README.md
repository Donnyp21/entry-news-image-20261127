# The World Today — Friday 27 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261127)
[![news-image-20261127](https://img.shields.io/badge/news--image--20261127-entry-green)](https://make.fun/bounty/news-image-20261127)

Entry for the make.fun bounty **news-image-20261127** ("Sum up 27
November's world news in one image", $100 in USDC).

A one-page newspaper front page that sums up Friday 27 November
2026. The masthead names the day above a storm photo of the
Thanksgiving parade route, and nine headline panels below carry the
day's stories from every region:

1. **Storm stops the parade** — Thanksgiving storm knocks out power
   to about 1 million homes; Macy's parade postponed for the first
   time in its century-long history.
2. **Mayon erupts** — ash rises 3,000 m over the Philippines.
3. **Trump: Putin deal close** — US presses for a Ukraine
   settlement; Iran warned.
4. **Drone strike in Kuwait** — two Italians killed.
5. **US tariffs hit 14 partners** — 25% duty on India under
   Section 301.
6. **New Zealand votes** — National wins 40 seats.
7. **Norway oil ruling** — court backs new licences.
8. **EU budget no-deal** — de Cos named next ECB president.
9. **Black Friday** — shoppers flood stores worldwide; **Pope Leo
   XIV** — postal vote opens.

## How it is built

- `entry.png` — the front page itself (1024x1024 JPEG, 266,900
  bytes — well under the 1 MiB cap), generated for this entry and
  checked visually: every headline spelled correctly, no duplicated
  blocks, no invented details, no borrowed characters or artwork.
- `gen_image.py` — the local build-time step that resized the
  generated master to 1024x1024 and compressed it under the cap.
  Run it only when rebuilding the image.
- `main.py` — the submitted program (Python 3, standard library
  only, no network). It validates `entry.png` (whole JPEG,
  1024x1024, ≤ 1 MiB) and copies it byte-for-byte to
  `/output/entry.png`, so both grader runs produce identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT (see `LICENSE`).
