import sys
from sketch import *

W, H = 1920, 1080

def _t(x, y, s, size, weight=400, col=TEXT, anchor="start", extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="Outfit" font-size="{size}" font-weight="{weight}" '
            f'fill="{col}" text-anchor="{anchor}" {extra}>{s}</text>')

def _lines(x, y, lines, size, weight=400, col=TEXT, anchor="middle", lh=1.3):
    n = len(lines)
    top = y - (n - 1) * size * lh / 2 + size * 0.35
    return "".join(_t(x, top + i * size * lh, s, size, weight, col, anchor) for i, s in enumerate(lines))

def heading(eyebrow, title):
    return _t(96, 96, eyebrow, 15, 600, MUTED, extra='letter-spacing="0.06em"') + _t(96, 160, title, 52, 600)

def fan_in(eyebrow, title, boxes, outcome, icons, seed, flavor, blot=None, ndood=3):
    n = len(boxes)
    bw = 360
    bh = 150 if n <= 3 else 112
    gap = 60 if n <= 3 else 30
    total = n * bh + (n - 1) * gap
    top = 250 + (810 - total) / 2
    bx = 200
    fcx, fcy, fw, fh = 1400, 640, 460, 310
    arrows, shapes, occ = [], [], [(90, 70, 1700, 120)]
    for i, (lines, ic) in enumerate(zip(boxes, icons)):
        y = top + i * (bh + gap)
        shapes.append(sketch_box(bx, y, bw, bh, seed + i, tint=TINT if i == n // 2 else None))
        shapes.append(_lines(bx + bw / 2 - 12, y + bh / 2 + 4, lines, 26, 500))
        shapes.append(icon(ic, bx + bw - 48, y + 12, 32, seed + 40 + i))
        occ.append((bx - 10, y - 10, bw + 20, bh + 20))
        sx, sy = bx + bw + 24, y + bh / 2
        ex, ey = edge_point(sx, sy, fcx, fcy, fw, fh, 16)
        a, box = swoosh_arrow(sx, sy, ex, ey, 12, seed * 10 + i)
        arrows.append(a); occ.append(box)
    frag, fl = focal_mark(fcx, fcy, fw, fh, seed, flavor)
    mark = frag + _lines(fcx, fcy, outcome, 44, 700)
    focal = (fcx - fw / 2 - 50, fcy - fh / 2 - 50, fw + 120, fh + 100)
    back, front = dress(W, H, occ + [focal], seed, ndood, (fcx - fw / 2, fcy - fh / 2, fw, fh), blot, top=300,
                        blue_ok=fl != "tilted_card", blot_round=fl == "circled")
    return page_svg(W, H, heading(eyebrow, title) + back + "".join(arrows) + "".join(shapes) + mark + front), fl

def row_flow(eyebrow, title, boxes, focal_lines, icons, seed, flavor, blot=None, ndood=3):
    n = len(boxes)
    bw, bh = 340, 200
    gap = 96
    fw, fh = 400, 270
    total = n * bw + n * gap + fw
    x0 = (W - total) / 2 + 20
    cy = 610
    arrows, shapes, occ = [], [], [(90, 70, 1700, 120)]
    x = x0
    for i, (lines, ic) in enumerate(zip(boxes, icons)):
        shapes.append(sketch_box(x, cy - bh / 2, bw, bh, seed + i, tint=TINT if i == 1 else None))
        shapes.append(_lines(x + bw / 2 - 10, cy + 4, lines, 27, 500))
        shapes.append(icon(ic, x + bw - 50, cy - bh / 2 + 12, 32, seed + 40 + i))
        occ.append((x - 10, cy - bh / 2 - 10, bw + 20, bh + 20))
        sx, sy = x + bw + 16, cy
        nx = x + bw + gap
        if i < n - 1:
            ex, ey = nx - 14, cy
        else:
            ex, ey = edge_point(sx, sy, nx + fw / 2, cy, fw, fh, 16)
        a, box = swoosh_arrow(sx, sy, ex, ey, 10, seed * 10 + i)
        arrows.append(a); occ.append(box)
        x = nx
    fcx = x + fw / 2
    frag, fl = focal_mark(fcx, cy, fw, fh, seed, flavor)
    mark = frag + _lines(fcx, cy, focal_lines, 38, 700)
    focal = (fcx - fw / 2 - 50, cy - fh / 2 - 50, fw + 120, fh + 100)
    back, front = dress(W, H, occ + [focal], seed, ndood, (fcx - fw / 2, cy - fh / 2, fw, fh), blot, top=300,
                        blue_ok=fl != "tilted_card", blot_round=fl == "circled")
    return page_svg(W, H, heading(eyebrow, title) + back + "".join(arrows) + "".join(shapes) + mark + front), fl

used = []
specs = [
 ("1", "fan", dict(eyebrow="CONTEXT COMPACTION, PART 1", title="A summary decides which of your three rules survive",
   boxes=[["Refunds only", "within 30 days"], ["Order number", "before any refund"], ["No promises about", "delivery dates"]],
   outcome=["What the", "summary keeps"], icons=["coins", "list", "clock"], seed=11)),
 ("2", "row", dict(eyebrow="CONTEXT COMPACTION, PART 1", title="A four-step test shows which rules survive compaction",
   boxes=[["1. Plant", "state the three", "rules early"], ["2. Force", "run compaction at", "50,000 tokens"], ["3. Probe", "one request", "per rule"]],
   focal_lines=["4. Compare", "with a control", "session"], icons=["doc", "clock", "search"], seed=23)),
 ("3", "fan", dict(eyebrow="CONTEXT COMPACTION, PART 2", title="Compaction touches your bill in three places",
   boxes=[["Smaller prompts", "on later turns"], ["One extra", "summary call"], ["A cache write", "on the new start"]],
   outcome=["Your bill", "per session"], icons=["chart", "chat", "grid"], seed=37)),
 ("4", "fan", dict(eyebrow="CONTEXT COMPACTION, PART 2", title="Five numbers show whether a setting pays off",
   boxes=[["Input tokens", "per turn"], ["Summary call", "cost"], ["Cache reads", "and writes"], ["Cost per", "resolved ticket"], ["Rule-hold rate", "against control"]],
   outcome=["Is the setting", "working?"], icons=["chart", "coins", "grid", "target", "funnel"], seed=41)),
]
for n, kind, kw in specs:
    fl = pick_flavor(used)
    fn = fan_in if kind == "fan" else row_flow
    svg, fl = fn(flavor=fl, **kw)
    used.append(fl)
    name = f"2027-01-01-context-compaction-{n}"
    open(name + ".svg", "w").write(svg)
    print(name, fl)
