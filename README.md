# news-image-20261205 — The World Today, morning edition

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/xwJ09/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/xwJ09/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [news-image-20261205 bounty](https://make.fun/bounty/news-image-20261205):
sum up Saturday 5 December 2026's world news in one image.

## What it is

A newspaper front page — **THE WORLD TODAY, morning edition** — drawn
entirely by `draw_image.py` (Pillow, no network, no external images) and
copied to `/output/entry.png` by `main.py`.

**32 stories**, all verified from dated primary sources (Reuters, AP, CNN,
Al Jazeera, Xinhua, Kyodo, Gulf Times, …):

- **3 leads:** the Fujian Jikeng Tunnel truck fire (26 killed); the House
  transcript showing Nvidia chief Jensen Huang said "I do not recall" 138
  times and "I don't know" 122 times; Nidal Hasan's firing-squad execution
  due at 1 p.m. CST — the first US military execution in 65 years.
- **12 more news items** and **17 ALSO items**, covering 9 regions
  (Middle East 10, Japan/East Asia 6, Oceania 5, North America 4, China 2,
  South Asia 2, Southeast Asia 1, Hong Kong 1, Global 1) and 16 fields.
- **The day in UTC** — a timeline strip with verified Dec 5 report times
  only (no derived conversions).
- **Numbers strip:** 26 dead in Fujian · 260 "don't know/recall" · 65 years
  since the last military execution · 94 Saudi strikes on Yemen in 24h
  (Houthi claim) · 150 vessels attacked in the Middle East in 2026 (IMO) ·
  Bitcoin $44,719 at 04:31 UTC.
- **World map** with numbered pins 1–15 matching the leads and more-news
  items, and a **DATE CHECK** footer listing the earlier-day stories this
  edition deliberately excludes (payrolls −6,000, Bolton, TSMC, the Reagan
  Forum speech, Kyiv Oasis mall, the Nvidia Senate hearing, the Bitcoin
  −14% crash, Nepal floods, the Denmark–France pact, jobless claims,
  the Nasser Hospital strike of Nov 12, Buffett, Gaia DR4, the Daiso leak,
  Fujitsu PHOTON, UNESCO shodo, the F-16 crash, the El Salvador feature).
- Every story carries an epistemic tag — CONFIRMED / OFFICIAL / REPORTED /
  CLAIM / ONGOING / PENDING — with a legend in the footer.

## Date discipline

A story counts as Dec 5 only if it happened, or was **first reported**,
on 5 December 2026 in any timezone. Borderline cases are documented in
`../news-image-20261205-notes.md`: the Huang transcript was released late
Friday Dec 4 US but the AP report was published Dec 5 00:26 UTC; the
Euro-Med Gaza-looting report was released Friday but Al Jazeera published
it Dec 5 01:21 UTC. Several Dec 5-looking items were dropped after
verification (Daiso leak, Fujitsu PHOTON and the El Salvador AP feature
are all Dec 4; UNESCO shodo is Dec 1).

## Reproduce

```sh
python3 draw_image.py   # writes entry.png (1024x1024, deterministic)
python3 main.py         # copies entry.png to /output/entry.png
```

Running `draw_image.py` twice produces byte-identical output.

## License

MIT — see `LICENSE`.
