#!/usr/bin/env python3
"""Zet Wrapp logo, kop en regel op een foto (1080x1080 JPEG).

Gebruik: python3 photo_overlay.py foto.jpg "Kop" "Regel" uit.jpg [assets_map]
assets_map bevat logo_yellow.png en fonts/DMSans-700.ttf en DMSans-500.ttf (standaard ../assets).
Tekst wordt automatisch afgebroken; faalt (exit 1) als de tekst niet past.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines

def main():
    foto, kop, regel, out = sys.argv[1:5]
    A = sys.argv[5] if len(sys.argv) > 5 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
    im = Image.open(foto).convert("RGB").resize((1080, 1080))
    ov = Image.new("RGBA", (1080, 1080), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(ov)
    for y in range(1080):
        a = 0 if y < 420 else int(235 * min(1, (y - 420) / 420))
        d0.line([(0, y), (1080, y)], fill=(23, 5, 86, a))
    im = Image.alpha_composite(im.convert("RGBA"), ov)
    lg = Image.open(f"{A}/logo_yellow.png").convert("RGBA")
    lg = lg.resize((int(lg.width * 44 / lg.height), 44))
    im.alpha_composite(lg, (88, 88))
    dr = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(f"{A}/fonts/DMSans-700.ttf", 84)
    f2 = ImageFont.truetype(f"{A}/fonts/DMSans-500.ttf", 44)
    maxw = 1080 - 2 * 88
    l1, l2 = wrap(dr, kop, f1, maxw), wrap(dr, regel, f2, maxw) if regel else []
    h1, h2 = len(l1) * 92, len(l2) * 56
    gap = 28 if l2 else 0
    top = 1080 - 88 - h1 - gap - h2
    if len(l1) > 3 or len(l2) > 3 or top < 480:
        sys.exit("tekst te lang: korter maken")
    y = top
    for l in l1: dr.text((88, y), l, font=f1, fill="#FEFA8B"); y += 92
    y += gap
    for l in l2: dr.text((88, y), l, font=f2, fill="#FFFFFF"); y += 56
    im.convert("RGB").save(out, quality=92)
    print("klaar", out, "regels", len(l1), len(l2))

main()
