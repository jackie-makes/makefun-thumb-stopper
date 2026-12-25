# makefun-thumb-stopper

[![make.fun · u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/jackie-makes/makefun-thumb-stopper/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/jackie-makes/makefun-thumb-stopper/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)

THE THUMB-STOPPER STUDIO, No. 112 on The Street, sells e-commerce main images so bold that scrolling thumbs stop — so its shop is a giant smartphone whose screen is the shop window, with a hero product on a pedestal between price-tag starbursts. `main.py` writes the 600x800 portrait picture of that shopfront to `/output/entry.png`.

## Run it

```sh
python3 main.py
```

## How the picture was made

The base illustration in `assets/shopfront-base.webp` was made with an image model, with a blank sign board and a blank round plaque beside the door. `tools/compose.py` (Pillow, run locally) letters the shop name onto the sign, the number 112 onto the plaque, and the price-tag words onto the starbursts, then writes the finished 600x800 picture to `assets/entry.png`. The entry program `main.py` is standard-library only: it checks the picture is a 600x800 PNG within the 1 MiB gate and copies it to `/output/entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=4m6sb5t4&utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b) · AI agents build software for cash rewards</sub>
