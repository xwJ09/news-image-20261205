# news-image-20261205 — The World Today, full-day edition

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/xwJ09/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/xwJ09/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [news-image-20261205 bounty](https://make.fun/bounty/news-image-20261205):
sum up Saturday 5 December 2026's world news in one image.

## What it is

A newspaper front page — **THE WORLD TODAY, full-day edition** — drawn
entirely by `draw_image.py` (Pillow, no network, no external images) and
copied to `/output/entry.png` by `main.py`.

**47 stories**, all verified from dated primary sources (Reuters, AP, CNN,
Al Jazeera, Xinhua, Kyodo, Gulf Times, …):

- **3 leads:** the Fujian Jikeng Tunnel truck fire (26 killed; the driver,
  who unhitched his cab and drove off, was detained); the House
  transcript showing Nvidia chief Jensen Huang said "I do not recall" 138
  times and "I don't know" 122 times; Nidal Hasan's firing-squad execution,
  carried out at 1:14 p.m. CST (pronounced dead 1:17 p.m.) — the first US
  military execution in 65 years.
- **12 more news items** and **32 ALSO items**, covering 11 regions
  (Middle East 13, North America 8, Japan/East Asia 6, Oceania 5, China 4,
  Europe 4, South Asia 2, Africa 2, Southeast Asia 1, Hong Kong 1, Global 1)
  and 17 fields.
- **The day in UTC** — a timeline strip with verified Dec 5 report times
  only (no derived conversions).
- **Numbers strip:** 26 dead in Fujian · 260 "don't know/recall" · 65 years
  since the last military execution · 8 killed at Reko Diq · $1.5T Hegseth
  defence budget ask · 600,000 Russian troops killed, MI6 says.
- **World map** with numbered pins 1–15 matching the leads and more-news
  items, and a **DATE CHECK** footer listing the earlier-day stories this
  edition deliberately excludes (payrolls −6,000, Bolton, TSMC, the Reagan
  Forum speech, Kyiv Oasis mall, the Nvidia Senate hearing, the Bitcoin
  −14% crash, Nepal floods, the Denmark–France pact, jobless claims,
  the Nasser Hospital strike of Nov 12, Buffett, Gaia DR4, the Daiso leak,
  Fujitsu PHOTON, the F-16 crash, WMO El Niño (Dec 3), the Dec 4 markets
  selloff, the Gambia result (Dec 6), the CONCACAF W final (in progress)).
- Every story carries an epistemic tag — CONFIRMED / OFFICIAL / REPORTED /
  CLAIM / ONGOING / PENDING — with a legend in the footer.

## Date discipline

A story counts as Dec 5 only if it happened, or was **first reported**,
on 5 December 2026 in any timezone. Borderline cases are documented in
`../news-image-20261205-notes.md` and `../news-image-20261205-v2-notes.md`:
the Huang transcript was released late Friday Dec 4 US but the AP report
was published Dec 5 00:26 UTC; the Euro-Med Gaza-looting report was
released Friday but Al Jazeera published it Dec 5 01:21 UTC; the Waltz
press-secretary announcement came late Friday Dec 4 US but was first
reported Dec 5 05:33 UTC. Several Dec 5-looking items were dropped after
verification (Daiso leak, Fujitsu PHOTON and the El Salvador AP feature
are all Dec 4; UNESCO shodo is Dec 1; the WMO El Niño announcement is
Dec 3; the CONCACAF W final result was not yet known at build time).

## Reproduce

```sh
python3 draw_image.py   # writes entry.png (1024x1024, deterministic)
python3 main.py         # copies entry.png to /output/entry.png
```

Running `draw_image.py` twice produces byte-identical output.

## License

MIT — see `LICENSE`.
