# News Image — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Ahtisham0/make-fun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Ahtisham0/make-fun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the [make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126).

`main.py` (Python 3.13, standard library only) copies the pre-rendered
front page `entry.png` to `/output/entry.png`. The program runs with no
network and writes identical bytes on every run.

## The image

A one-page newspaper front page for Thursday 26 November 2026, with six
stories that defined the day:

1. **Cairo** — fuel tanker fire kills 31 in Giza.
2. **Gaza** — Israeli strikes kill 8 despite the ceasefire.
3. **Red Sea** — Houthis strike the Saudi port of Jizan.
4. **Mumbai** — 18 years on, the city remembers 26/11.
5. **Washington** — Thanksgiving as the US economy grows 4.3%.
6. **Trade** — Trump seals Japan and Indonesia deals; the EU readies
   $84bn in tariff retaliation.

Plus a footer strip: Korea raises rates to 3.25%, a new ECB chief is
named, and NASA releases new Hubble images.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
