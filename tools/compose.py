#!/usr/bin/env python3
"""Compose the final 600x800 shopfront picture from the blank-sign base art.

The base illustration (assets/shopfront-base.webp, made with an image model)
has a blank sign board and a blank round plaque beside the door. This script
letters the shop name onto the sign, the shop number onto the plaque, and a
couple of price-tag words onto the starbursts, then writes the finished
picture to assets/entry.png at exactly 600x800.

Run locally with Pillow available; the submitted entry itself (main.py) is
standard-library only and simply copies assets/entry.png to /output/entry.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "assets" / "shopfront-base.webp"
OUT = ROOT / "assets" / "entry.png"

SHOP_NAME_LINE_1 = "THE THUMB-STOPPER"
SHOP_NAME_LINE_2 = "STUDIO"
SHOP_NUMBER = "112"

PURPLE = (62, 32, 120)
CORAL = (224, 72, 52)
TEAL_DARK = (8, 92, 96)

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def centred(draw, centre, text, fnt, fill, tracking=0):
    """Draw text centred on `centre`, with optional letter tracking."""
    if tracking:
        widths = [draw.textlength(ch, font=fnt) for ch in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = centre[0] - total / 2
        bbox = draw.textbbox((0, 0), text, font=fnt)
        y = centre[1] - (bbox[3] - bbox[1]) / 2 - bbox[1]
        for ch, w in zip(text, widths):
            draw.text((x, y), ch, font=fnt, fill=fill)
            x += w + tracking
        return
    draw.text(centre, text, font=fnt, fill=fill, anchor="mm")


def fit_font(draw, text, max_width, start_size):
    size = start_size
    while size > 10 and draw.textlength(text, font=font(size)) > max_width:
        size -= 2
    return font(size)


def starburst_word(img, centre, lines, size, angle, fill):
    """Letter a word onto a starburst via a rotated transparent layer."""
    layer = Image.new("RGBA", (340, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    fnt = font(size)
    line_h = size + 6
    y = 110 - line_h * (len(lines) - 1) / 2
    for line in lines:
        d.text((170, y), line, font=fnt, fill=fill + (255,), anchor="mm")
        y += line_h
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=False)
    img.paste(layer, (centre[0] - 170, centre[1] - 110), layer)


def main():
    img = Image.open(BASE).convert("RGB")
    assert img.size == (768, 1024), img.size
    draw = ImageDraw.Draw(img)

    # Sign board: blank cream board across the top front of the phone
    # (measured on the base art: x=178..613, y=165..285). The camera lens
    # overlaps its top-right corner, so keep lettering left of x=500.
    name_font = fit_font(draw, SHOP_NAME_LINE_1, max_width=340, start_size=48)
    centred(draw, (355, 208), SHOP_NAME_LINE_1, name_font, PURPLE)
    centred(draw, (355, 258), SHOP_NAME_LINE_2, font(32), CORAL, tracking=14)

    # Round plaque beside the door (centre about 245,790, diameter ~150):
    # the shop number, big and clear.
    centred(draw, (245, 744), "No.", font(28), TEAL_DARK)
    centred(draw, (245, 800), SHOP_NUMBER, font(54), PURPLE)

    # Price-tag starbursts in the window say what is sold.
    starburst_word(img, (260, 438), ["MAIN", "IMAGES"], 28, 8, PURPLE)
    starburst_word(img, (515, 438), ["STOP!"], 24, -8, CORAL)

    final = img.resize((600, 800), Image.LANCZOS)
    final.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {final.size[0]}x{final.size[1]} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
