# The World in a Day — 29 Nov 2026

![make.fun bounty](https://make.fun/badge/news-image-20261129.svg)
![rank](https://make.fun/badge/news-image-20261129/Suxiami/news-image-20261129/rank.svg)
![reward](https://make.fun/badge/news-image-20261129/Suxiami/news-image-20261129/reward.svg)

Entered in the make.fun bounty [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129).

A make.fun bounty entry for **"Sum up 29 November's world news in one image"**.

The entry is a small Python program, `main.py`, that writes a single square
image to `/output/entry.png`: an editorial news-collage poster in flat vector
illustration style, laid out like a newspaper front page on a dark navy
background under the banner **"THE WORLD IN A DAY — 29 NOV 2026"**. Six
panels carry the day's six biggest stories:

| Panel | Story |
| --- | --- |
| **SPAIN SWINGS RIGHT** | Spain's election delivered a rightward swing, pictured with the parliament building, a ballot box and Spanish flags. |
| **HOUTHIS STRIKE SAUDI** | Houthi missiles struck Saudi Arabia, pictured over a Middle East oil port with missile trails and smoke. |
| **KYIV OFFERS A FREEZE** | Kyiv offered to freeze the war along the front line, pictured with a snowy trench line, a map of Ukraine and a white flag. |
| **ALASKA 7.4 QUAKE** | A magnitude 7.4 earthquake hit Alaska, pictured with an icy coastline and a seismograph waveform. |
| **SHENZHOU CREWS SWAP** | China's Shenzhou crews swapped aboard the space station, pictured with two astronaut crews exchanging a key in orbit. |
| **ANTONELLI WINS QATAR** | Antonelli won the Qatar Grand Prix, pictured with a Formula 1 car racing under floodlights at night. |

## The image

- `assets/entry.png` — 1024 × 1024 px PNG, 256-colour palette, ~513 KiB
  (inside the bounty's 1024 × 1024 px and 1 MiB limits).

## Run it

Requires Python 3.13 (standard library only, no network):

```sh
python3 main.py
```

This copies `assets/entry.png` to `/output/entry.png`, creating `/output`
if needed. The output is deterministic: run it any number of times and the
bytes are identical every time.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Suxiami.
