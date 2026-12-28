#!/usr/bin/env python3
"""Draws the pictures of the letter design in the colours of a brand.

    uv run --with numpy --with pillow python scripts/pictures.py --brand "#5B4B8A" --out pictures

For each mood (calm, trouble, done): top-MOOD.png (colour that fades in from above), land-MOOD.png (hills and a sun)
and land-MOOD-rtl.png (mirrored, for Arabic and Hebrew). The pictures are see-through where they fade, so the same
file sits well on a light and on a dark sheet, also when a mail program darkens the message by itself."""
import argparse
import colorsys
import pathlib
import re
import sys

try:
    import numpy as np
    from PIL import Image, ImageDraw
except ImportError:
    sys.exit("numpy and pillow are missing: uv run --with numpy --with pillow python scripts/pictures.py ...")

W = 1280  # twice the width of the sheet, for sharp screens


def rgb(colour):
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", colour):
        sys.exit(f"{colour} is not a colour like #5B4B8A")
    return np.array([int(colour[i:i + 2], 16) for i in (1, 3, 5)], float)


def shade(colour, light, strength=1.0):
    """The same hue with another lightness (0 black, 1 white), never louder than a landscape is."""
    h, _, s = colorsys.rgb_to_hls(*(rgb(colour) / 255))
    return np.array(colorsys.hls_to_rgb(h, light, min(s * strength, .36 * strength))) * 255


def moods(brand):
    """Two colours of the top, the sky, the sun, and four hills from far to near."""
    return {
        "calm": (shade(brand, .56, 1.2), rgb("#F08A6E"), rgb("#F3B49C"), rgb("#F3A58F"),
                 [shade(brand, .74), shade(brand, .55), shade(brand, .37), shade(brand, .2)]),
        "trouble": (rgb("#E8604A"), rgb("#F59A33"), rgb("#F6A860"), rgb("#E2593B"),
                    [rgb(c) for c in ("#E0A79F", "#B9707B", "#7D4660", "#432A3E")]),
        "done": (rgb("#2FA57F"), rgb("#A9CB45"), rgb("#B9D68A"), rgb("#F2CF6B"),
                 [rgb(c) for c in ("#A3CDBB", "#6BA593", "#476F70", "#2F3F4A")]),
    }


def save(colour, alpha, path):
    a = np.dstack([colour, alpha * 255]).clip(0, 255).round().astype("uint8")
    Image.fromarray(a, "RGBA").save(path, optimize=True)


def top(a, b, path, h=400):
    y, x = np.mgrid[0:h, 0:W]
    x, y = x / W, y / h
    left = np.exp(-(((x - .1) / .5) ** 2 + (y / .9) ** 2))[..., None]
    right = np.exp(-(((x - .9) / .5) ** 2 + (y / .9) ** 2))[..., None]
    colour = (a * left + b * right) / (left + right)
    # a strong colour, thinly laid on: pastel on white, a dim glow on black
    save(colour, .52 * (1 - y) ** 1.9, path)


def land(sky, sun, hills, path, h=560, s=2):
    y = np.linspace(0, 1, h)
    fade = np.clip(y / .62, 0, 1)
    fade = fade * fade * (3 - 2 * fade) * .5
    colour = np.ones((h, W, 3)) * sky
    alpha = np.ones((h, W)) * fade[:, None]

    def lay(paint, shape):
        nonlocal colour, alpha
        mask = Image.new("L", (W * s, h * s), 0)
        shape(ImageDraw.Draw(mask))
        m = np.asarray(mask.resize((W, h), Image.LANCZOS), float) / 255
        out = m + alpha * (1 - m)
        colour = (paint * m[..., None] + colour * (alpha * (1 - m))[..., None]) / np.maximum(out, 1e-6)[..., None]
        alpha = out

    cx, cy, r = 925 * s, 232 * s, 64 * s
    lay(sun, lambda d: d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255))
    xs = np.arange(0, W * s + 8, 8)
    u = xs / (W * s)
    for i, hill in enumerate(hills):
        ys = (.60 + .115 * i) - .055 * np.sin(u * (4.2 + i * 1.1) + i * 1.9 + 1.6) - .022 * np.sin(u * (9 + i * 2.3) + i * .8)
        line = [(0, h * s), *zip(xs.tolist(), (ys * h * s).tolist()), (W * s, h * s)]
        lay(hill, lambda d, line=line: d.polygon(line, fill=255))
    save(colour, alpha, path)
    Image.open(path).transpose(Image.FLIP_LEFT_RIGHT).save(path.with_name(path.stem + "-rtl.png"), optimize=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--brand", required=True, help="main colour, like #5B4B8A")
    p.add_argument("--out", default="pictures", type=pathlib.Path)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for name, (left, right, sky, sun, hills) in moods(a.brand).items():
        top(left, right, a.out / f"top-{name}.png")
        land(sky, sun, hills, a.out / f"land-{name}.png")
    for f in sorted(a.out.glob("*.png")):
        print(f"{f.stat().st_size / 1024:5.0f} KB  {f}")


if __name__ == "__main__":
    main()
