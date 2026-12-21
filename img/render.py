"""render.py: SVG page -> PNG with Outfit embedded. Usage: python3 render.py in.svg out.png"""
import base64, glob, os, sys
from playwright.sync_api import sync_playwright

svg_path, png_path = sys.argv[1], sys.argv[2]
svg = open(svg_path).read()
faces = ""
for w in (300, 400, 500, 600, 700):
    hits = glob.glob(f"**/@fontsource/outfit/files/outfit-latin-{w}-normal.woff2", recursive=True)
    if hits:
        b64 = base64.b64encode(open(hits[0], "rb").read()).decode()
        faces += f"@font-face{{font-family:Outfit;font-weight:{w};src:url(data:font/woff2;base64,{b64})}}"
if not faces:
    sys.exit("Outfit not found: run  npm i @fontsource/outfit@5.1.0  in this folder first")
html = f"<html><head><style>{faces}body{{margin:0}}</style></head><body>{svg}</body></html>"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.set_content(html)
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    pg.locator("svg").first.screenshot(path=png_path)
    b.close()
print(png_path)
