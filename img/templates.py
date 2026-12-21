"""templates.py: ready layouts in the sketch style, as full SVG pages (1920 wide by default).

Text is SVG <text> in Outfit; the render step must embed Outfit (see SKILL.md).
"""
from sketch import *


def _t(x, y, s, size, weight=400, col=TEXT, anchor="start"):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="Outfit" font-size="{size}" font-weight="{weight}" '
            f'fill="{col}" text-anchor="{anchor}">{s}</text>')


def _lines(x, y, lines, size, weight=400, col=TEXT, anchor="middle", lh=1.3):
    """Multi-line text block vertically centred on y."""
    n = len(lines)
    top = y - (n - 1) * size * lh / 2 + size * 0.35
    return "".join(_t(x, top + i * size * lh, s, size, weight, col, anchor) for i, s in enumerate(lines))


def _heading(eyebrow, title, k):
    return (_t(76 * k, 66 * k, eyebrow, round(13 * k), 600, MUTED).replace("<text ", '<text letter-spacing="0.06em" ')
            + _t(76 * k, 112 * k, title, round(38 * k), 600))


def metric_tree(eyebrow, title, rows, north, width=1920, seed=11, col_labels=("Product", "initiatives", "KPI", "Dimension", "North Star"),
                flavor=None, blot=None, icons=None, doodles=3):
    """rows: 4 tuples (list of up to 3 initiatives, [KPI lines], dimension); north: [lines].
    flavor: focal flavour, or None for a random one (see FLAVORS).
    blot: light blue blot behind the focal mark: True, False, or None for sometimes.
    icons: 4 icon names for the KPI boxes, or None to pick from the KPI words. doodles: 2 to 4."""
    k = width / 1600
    H = round(1060 * k)
    out = [_heading(eyebrow, title, k)]
    out.append(f'<rect x="{f(64 * k)}" y="{f(168 * k)}" width="{f(1472 * k)}" height="{f(96 * k)}" rx="{f(16 * k)}" fill="{TINT}"></rect>')
    out.append(_t(104 * k, 210 * k, col_labels[0], round(30 * k), 600) + _t(104 * k, 244 * k, col_labels[1], round(30 * k), 600))
    out.append(_t(653 * k, 226 * k, col_labels[2], round(30 * k), 600, anchor="middle"))
    out.append(_t(960 * k, 226 * k, col_labels[3], round(30 * k), 600, anchor="middle"))
    out.append(_t(1336 * k, 226 * k, col_labels[4], round(30 * k), 600, PRIMARY, "middle"))
    tops = [312, 494, 676, 858]
    rh = 150
    OW, OH = 290 * k, 210 * k
    bcx = 1336 * k
    bcy = (tops[0] + rh / 2 + tops[-1] + rh / 2) / 2 * k
    arrows, cards, occ, used = [], [], [], []
    occ.append((64 * k, 168 * k, 1472 * k, 96 * k))
    for i, (items, kpi, dim) in enumerate(rows):
        t = tops[i] * k
        cy = t + rh * k / 2
        cards.append(chevron(64 * k, t + 10 * k, 420 * k, (rh - 20) * k, seed + i))
        cards.append(_lines(104 * k, cy, ["– " + s for s in items], round(22 * k), anchor="start", lh=1.5))
        cards.append(sketch_box(553 * k, t + 14 * k, 200 * k, (rh - 28) * k, seed * 10 + i, tint=TINT))
        cards.append(_lines(653 * k, cy, kpi, round(23 * k)))
        name = icons[i] if icons else icon_for(kpi, used)
        used.append(name)
        cards.append(icon(name, 718 * k, t + 24 * k, 26 * k, seed + 40 + i))
        occ += [(64 * k, t, 440 * k, rh * k), (553 * k, t, 200 * k, rh * k), (757 * k, cy - 20 * k, 315 * k, 40 * k)]
        dh = 72 * k
        cards.append(sketch_box(880 * k, cy - dh / 2, 160 * k, dh, seed * 20 + i))
        occ.append((min(1070 * k, bcx - OW / 2), min(cy, bcy) - 30 * k, abs(bcx - OW / 2 - 1070 * k) + 40 * k, abs(cy - bcy) + 60 * k))
        cards.append(_lines(960 * k, cy, [dim], round(25 * k), 600))
        a, _ = swoosh_arrow(762 * k, cy, 874 * k, cy, 7 * k, seed * 100 + i)
        arrows.append(a)
        sx, sy = 1070 * k, cy
        ex, ey = edge_point(sx, sy, bcx, bcy, OW, OH, 14 * k)
        a, _ = swoosh_arrow(sx, sy, ex, ey, 8 * k, seed * 100 + 50 + i)
        arrows.append(a)
    frag, flavor = focal_mark(bcx, bcy, OW, OH, seed, flavor)
    mark = frag + _lines(bcx, bcy, north, round(29 * k), 700)
    focal = (bcx - OW / 2 - 50 * k, bcy - OH / 2 - 50 * k, OW + 120 * k, OH + 100 * k)
    back, front = dress(width, H, occ + [focal], seed, doodles, (bcx - OW / 2, bcy - OH / 2, OW, OH), blot, top=290, k=k, blue_ok=flavor != "tilted_card",
                        blot_round=flavor == "circled")
    return page_svg(width, H, "".join(out) + back + "".join(arrows) + "".join(cards) + mark + front)


def inputs_to_outcome(eyebrow, title, inputs, outcome, width=1920, seed=31, flavor=None, blot=None, icons=None, doodles=3):
    """inputs: 3 tuples (kind, [lines]); kind is kept for older calls and ignored:
    every input is a sketched rectangle now. outcome: [lines].
    flavor: focal flavour, or None for a random one (see FLAVORS).
    blot: light blue blot behind the focal mark: True, False, or None for sometimes.
    icons: 3 icon names, one per input box, or None to pick from the labels. doodles: 2 to 4."""
    k = width / 1600
    H = round(1080 * k)
    out = [_heading(eyebrow, title, k)]
    out.append(_t(480 * k, 244 * k, "Actions", round(52 * k), 700, anchor="middle"))
    out.append(f'<rect x="{f(390 * k)}" y="{f(262 * k)}" width="{f(180 * k)}" height="{f(3 * k)}" rx="2" fill="{LINE}"></rect>')
    out.append(_t(1180 * k, 244 * k, "Outcomes", round(52 * k), 700, PRIMARY, "middle"))
    out.append(f'<rect x="{f(1090 * k)}" y="{f(262 * k)}" width="{f(180 * k)}" height="{f(3 * k)}" rx="2" fill="{PRIMARY}"></rect>')
    OW, OH = 380 * k, 270 * k
    bcx, bcy = 1180 * k, 660 * k
    slots = [(380, 345, 230, 125), (190, 600, 230, 125), (380, 855, 230, 125)]
    arrows, shapes, occ, used = [], [], [], []
    occ += [(380 * k, 190 * k, 200 * k, 80 * k), (1060 * k, 190 * k, 240 * k, 80 * k)]
    for j, ((kind, lines), (x, y, w, h)) in enumerate(zip(inputs, slots)):
        x, y, w, h = x * k, y * k, w * k, h * k
        shapes.append(sketch_box(x, y, w, h, seed + j, tint=TINT if j == 1 else None))
        shapes.append(_lines(x + w / 2 - 10 * k, y + h / 2 + 4 * k, lines, round(23 * k), 500))
        name = icons[j] if icons else icon_for(lines, used)
        used.append(name)
        shapes.append(icon(name, x + w - 46 * k, y + 12 * k, 32 * k, seed + 40 + j))
        occ.append((x - 10 * k, y - 10 * k, w + 20 * k, h + 20 * k))
        sx, sy = x + w + 22 * k, y + h / 2
        ex, ey = edge_point(sx, sy, bcx, bcy, OW, OH, 16 * k)
        a, box = swoosh_arrow(sx, sy, ex, ey, 17 * k, seed * 10 + j)
        arrows.append(a)
        occ.append(box)
    frag, flavor = focal_mark(bcx, bcy, OW, OH, seed, flavor)
    mark = frag + _lines(bcx, bcy, outcome, round(42 * k), 700)
    focal = (bcx - OW / 2 - 50 * k, bcy - OH / 2 - 50 * k, OW + 120 * k, OH + 100 * k)
    back, front = dress(width, H, occ + [focal], seed, doodles, (bcx - OW / 2, bcy - OH / 2, OW, OH), blot, top=300, k=k, blue_ok=flavor != "tilted_card",
                        blot_round=flavor == "circled")
    return page_svg(width, H, "".join(out) + back + "".join(arrows) + "".join(shapes) + mark + front)
