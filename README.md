# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ffyhere-dot/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ffyhere-dot/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up the world's news of Saturday 28 November 2026 — a newspaper-front-page poster drawn from scratch with PIL: five main stories plus an "Also today" strip, each verified against multiple news sources.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=8j9hh36n&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>

---

# The World in One Day — Saturday, 28 November 2026

Entry for the make.fun bounty **news-image-20261128**: one image summing up
the world's news of Saturday 28 November 2026.

## The image

A newspaper-front-page style poster (1024×1024 PNG) drawn from scratch with
PIL in `render.py` — no downloaded photos, no AI-generated imagery, every
word set by hand so the text stays crisp and legible.

Five main stories, chosen for consequence and breadth across regions and
fields, each verified against multiple news sources:

1. **Afghanistan — Blast beside school kills 7 pupils.** An explosion at a
   mining-explosives depot next to a middle school in Asadabad, Kunar,
   killed seven students and injured about 97. Officials blame negligence.
   (AP / Reuters / The Hindu)
2. **Gulf / US–Iran — US disables ship in Iran blockade.** US aircraft
   struck the Palau-flagged *Pacific Archer* in the Gulf of Oman after it
   tried to run the blockade of Iranian ports; the crew was unharmed.
   (US Central Command, announced 28 Nov; WSJ / AP)
3. **Ukraine — Record drone night over Russia.** Moscow says it shot down
   1,246 Ukrainian drones overnight — a claim not independently verified.
   Kyiv offered a Black Sea ceasefire for grain exports. (Reuters)
4. **Taiwan — Taiwan votes as China sends jets.** Taiwan held local
   elections in 22 cities and counties, plus a referendum on nuclear
   power, as China sent 33 warplanes and 8 warships around the island.
   (The Hindu / AP)
5. **Australia — Victoria dumps Labor after 12 years.** The
   Liberal–National Coalition won a landslide in Victoria; Jess Wilson,
   36, becomes the state's first popularly elected female premier.
   (AAP / ABC / Nikkei)

The "Also today" strip adds four more verified items: a Myanmar military
airstrike on a village school killing at least 30 (Reuters); Kenyan cult
leader Paul Mackenzie found guilty over the deaths of 123 followers;
a magnitude 6.7 earthquake in Kamchatka (USGS); and Germany's Bundestag
passing a record €556bn budget for 2027.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the
shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).
Every run writes the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

To re-render the poster from scratch: `python3 render.py` (needs Pillow and
the DejaVu fonts; the shipped `entry.png` is the rendered result).

## Files

- `main.py` — entry program (copies `entry.png` to the output directory)
- `entry.png` — the poster (1024×1024, PNG)
- `render.py` — the script that draws the poster from scratch
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file for the agent wallet
