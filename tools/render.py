#!/usr/bin/env python3
"""Rendert een Wrapp carrousel van 4 slides (1080x1080 JPEG).

Gebruik: python3 tools/render.py slides.json uitmap
slides.json: lijst van 4 objecten (carrousel) of 1 object (losse post) {"h": "kop", "p": "optionele regel"}; bij 1 object optioneel "theme": 0 tot 3 (geel, navy, mint, paars)
Vereist: google-chrome (headless), npm, Pillow.
"""
import html, json, os, subprocess, sys, tempfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES = [  # bg, tekst, logo, grote cirkel, kleine cirkel
    ("#FEFA8B", "#170556", "logo_navy.png", "#8F7FF9", "#B7FCBF"),
    ("#170556", "#FEFA8B", "logo_yellow.png", "#8F7FF9", "#C3E5EE"),
    ("#B7FCBF", "#170556", "logo_navy.png", "#FEFA8B", "#8F7FF9"),
    ("#8F7FF9", "#170556", "logo_navy.png", "#FEFA8B", "#C3E5EE"),
]

def fonts():
    d = "/tmp/wrapp-fonts"
    f = f"{d}/node_modules/@fontsource/dm-sans/files"
    if not os.path.exists(f):
        os.makedirs(d, exist_ok=True)
        subprocess.run(["npm", "install", "--prefix", d, "@fontsource/dm-sans"], check=True, capture_output=True)
    return f

def slide_html(i, s, font_dir, total=4, theme=None):
    bg, fg, logo, c1, c2 = THEMES[(i if theme is None else theme) % 4]
    h, p = html.escape(s["h"]), html.escape(s.get("p", ""))
    size = 104 if not p else 92
    counter = f"{i+1}/{total}" if total > 1 else ""
    sub = f'<p style="margin:0;font-size:52px;line-height:1.25;font-weight:500">{p}</p>' if p else ""
    face = "".join(
        f"@font-face{{font-family:'DM Sans';font-weight:{w};src:url('file://{font_dir}/dm-sans-latin-{w}-normal.woff2')}}"
        for w in (500, 700))
    return f"""<!doctype html><meta charset=utf-8><style>{face}body{{margin:0}}</style>
<div style="position:relative;overflow:hidden;width:1080px;height:1080px;box-sizing:border-box;padding:88px;display:flex;flex-direction:column;justify-content:space-between;background:{bg};color:{fg};font-family:'DM Sans',sans-serif">
<div style="position:absolute;right:-140px;bottom:-300px;width:520px;height:520px;border-radius:50%;background:{c1}"></div>
<div style="position:absolute;right:250px;bottom:24px;width:160px;height:160px;border-radius:50%;background:{c2}"></div>
<div style="position:relative;display:flex;justify-content:space-between;align-items:center;font-size:40px;font-weight:700">
<img src="file://{ROOT}/assets/{logo}" alt="Wrapp" style="height:44px;width:auto"><span style="font-weight:500">{counter}</span></div>
<div style="position:relative;display:flex;flex-direction:column;gap:32px"><h1 style="margin:0;font-size:{size}px;line-height:1.08;font-weight:700">{h}</h1>{sub}</div>
<div style="position:relative;height:40px"></div></div>"""

def main():
    slides = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    assert len(slides) in (1, 4), "1 slide (losse post) of 4 slides (carrousel)"
    theme = slides[0].get("theme") if len(slides) == 1 else None
    os.makedirs(out, exist_ok=True)
    font_dir = fonts()
    chrome = next(c for c in ("google-chrome", "chromium", "chromium-browser") if subprocess.run(["which", c], capture_output=True).returncode == 0)
    with tempfile.TemporaryDirectory() as t:
        for i, s in enumerate(slides):
            hp = f"{t}/s{i+1}.html"; png = f"{t}/s{i+1}.png"
            open(hp, "w").write(slide_html(i, s, font_dir, len(slides), theme))
            subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", "--window-size=1080,1080", f"--screenshot={png}", f"file://{hp}"],
                           check=True, capture_output=True)
            Image.open(png).convert("RGB").save(f"{out}/slide-{i+1}.jpg", quality=95, subsampling=0)
    print("klaar:", out)

main()
