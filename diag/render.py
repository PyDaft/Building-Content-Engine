import base64, glob, os, sys
from playwright.sync_api import sync_playwright
svg_path, png_path = sys.argv[1], sys.argv[2]
svg = open(svg_path).read()
faces = ""
for w in (300, 400, 500, 600, 700):
    hits = glob.glob(f"node_modules/@fontsource/outfit/files/outfit-latin-{w}-normal.woff2")
    if hits:
        b64 = base64.b64encode(open(hits[0], "rb").read()).decode()
        faces += f"@font-face{{font-family:Outfit;font-weight:{w};src:url(data:font/woff2;base64,{b64})}}"
if not faces:
    sys.exit("Outfit not found")
html = f"<html><head><style>{faces}body{{margin:0}}</style></head><body>{svg}</body></html>"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(device_scale_factor=1)
    pg.set_content(html)
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    pg.locator("svg").first.screenshot(path=png_path)
    b.close()
print(png_path)
