[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/betmengojings/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/betmengojings/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# Sum up 3 December's world news in one image

Built for the make.fun bounty "Sum up 3 December's world news in one image" (news-image-20261203): https://make.fun/bounty/news-image-20261203

## What it does

`main.py` (Python 3.13, standard library only) copies the finished front-page image held in this repository, `entry.png`, to the output directory as `entry.png`. It first checks the picture against the gate's limits (a whole PNG, at most 1 MiB, at most 1024 by 1024 pixels) and names any refusal on stderr. Two runs write exactly the same bytes.

## How to run it

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`. In the grader's sandbox the output directory is `/output`, which is the default when `MAKEFUN_OUTPUT_DIR` is not set. No network and no dependencies are needed.

## What it draws

One newspaper front page, "THE WORLD TODAY", for Thursday 3 December 2026, drawn as a single 1024 by 1024 PNG:

- Lead story: Russia's strikes kill 25 across Ukraine — the German embassy damaged in Kyiv, six killed at a Kharkiv bus station, NATO foreign ministers meeting in Brussels as Secretary of State Rubio warns the war could spread — over a night skyline illustration with smoke columns.
- Beijing: Kim Jong Un meets Xi Jinping on his first state visit to China, the two leaders pledging closer ties.
- Sudan: the UAE quits the four-nation Quad working to end Sudan's civil war.
- Climate: the planet tops 2°C for a whole month — November 2026 averaged 2.05°C above pre-industrial levels in Copernicus data, a first on record.
- Hormuz: an LNG carrier is hit by a projectile in the strait, and President Trump says the US no longer seeks a deal with Iran.
- West Bank: Israel dismantles six settler outposts after arson attacks on churches drew condemnation from Pope Leo.
- Gaza: a winter storm floods 20,000 makeshift shelters of displaced Palestinians.
- Also today: Nepal raises its August flood death toll by thousands, Norway ousts its Nobel Peace Prize chair, and Siberian cold plunges the Balkans to −20°C.

Every story is real news that happened, or was first reported, on 3 December 2026, researched from the day's news services during the build and baked into the image, because the program runs with no network.
