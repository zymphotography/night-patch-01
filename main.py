"""Night-shift operator mission patch: retro-futuristic emblem card.

Draws a bold, high-contrast patch with PIL and writes /output/entry.png
(falling back to ./entry.png when /output is unavailable). Deterministic.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
NAVY = (10, 18, 48)
CREAM = (245, 234, 205)
ORANGE = (240, 110, 40)
TEAL = (40, 180, 170)
GOLD = (245, 185, 60)


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def centred(draw: ImageDraw.ImageDraw, y: int, text: str, size: int, fill) -> None:
    f = font(size)
    box = draw.textbbox((0, 0), text, font=f)
    draw.text(((SIZE - (box[2] - box[0])) / 2, y), text, font=f, fill=fill)


def build() -> Image.Image:
    img = Image.new("RGB", (SIZE, SIZE), NAVY)
    d = ImageDraw.Draw(img)
    # Patch rings.
    d.ellipse([42, 42, SIZE - 42, SIZE - 42], outline=CREAM, width=14)
    d.ellipse([92, 92, SIZE - 92, SIZE - 92], outline=ORANGE, width=6)
    # Stars.
    for i in range(48):
        angle = i * 2.399963
        radius = 300 + (i * 37) % 110
        x = SIZE / 2 + radius * math.cos(angle)
        y = SIZE / 2 + radius * math.sin(angle)
        r = 3 + i % 4
        d.ellipse([x - r, y - r, x + r, y + r], fill=CREAM)
    # Crescent moon.
    d.ellipse([332, 250, 692, 610], fill=GOLD)
    d.ellipse([442, 215, 762, 575], fill=NAVY)
    # Operator silhouette: head and shoulders against the moon.
    d.ellipse([452, 470, 572, 590], fill=CREAM)
    d.pieslice([372, 560, 652, 840], start=180, end=360, fill=CREAM)
    d.ellipse([492, 505, 532, 545], fill=TEAL)  # headset light
    # Orbit swoosh.
    d.arc([212, 330, 812, 730], start=15, end=165, fill=TEAL, width=16)
    d.ellipse([742, 512, 782, 552], fill=ORANGE)
    centred(d, 150, "NIGHT SHIFT", 84, CREAM)
    centred(d, 762, "OPERATOR", 84, CREAM)
    centred(d, 862, "EST. 03:00", 44, GOLD)
    # Stitch dashes around the rim, like a sewn sleeve patch.
    for i in range(72):
        a = i * math.pi / 36
        x = SIZE / 2 + 462 * math.cos(a)
        y = SIZE / 2 + 462 * math.sin(a)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=ORANGE)
    return img


def main() -> None:
    img = build()
    out = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    img.save(out, "PNG")


if __name__ == "__main__":
    main()
