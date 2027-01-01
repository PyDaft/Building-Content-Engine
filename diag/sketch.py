"""sketch.py: Abhi's sketch-diagram style as SVG fragments."""
import math
import random

INK = "#292B3A"
MUTED = "#5B6073"
PRIMARY = "#3B1EFF"
TINT = "#E8F4FC"
GREEN = "#C3F84A"
GREEN_DEEP = "#A9DB2C"
MIST = "#B7BECB"
HAZE = "#D3DCE8"
LINE = "#6E7385"
TEXT = "#3D4152"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _rough(fid, freq, scale, seed, pad=15):
    return (f'<filter id="{fid}" x="-{pad}%" y="-{pad}%" width="{100 + 2 * pad}%" height="{100 + 2 * pad}%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" seed="{seed}"></feTurbulence>'
            f'<feDisplacementMap in="SourceGraphic" scale="{scale}"></feDisplacementMap></filter>')


def _smooth_closed(pts):
    n = len(pts)
    d = f"M {f(pts[0][0])} {f(pts[0][1])} "
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])} "
    return d + "Z"


def _blob_pts(x, y, w, h, n, r, inset=6, jit=0.035, k=22):
    cx, cy = x + w / 2, y + h / 2
    a, b = w / 2 - inset, h / 2 - inset
    off = r.uniform(0, 0.4)
    pts = []
    for i in range(k):
        t = 2 * math.pi * i / k + off
        c, s = math.cos(t), math.sin(t)
        px = a * math.copysign(abs(c) ** (2 / n), c)
        py = b * math.copysign(abs(s) ** (2 / n), s)
        m = 1 + r.uniform(-jit, jit)
        pts.append((cx + px * m, cy + py * m))
    return pts


def _jit_poly(pts, r, j=2.5):
    return " ".join(("M" if i == 0 else "L") + f" {f(x + r.uniform(-j, j))} {f(y + r.uniform(-j, j))}"
                    for i, (x, y) in enumerate(pts)) + " Z"


ARROW_FLAVORS = ("scribble", "hatch", "dense")


def _inside_spans(poly, ax, ay, bx, by, trim):
    ts, n = [], len(poly)
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy)
    for i in range(n):
        (px, py), (qx, qy) = poly[i], poly[(i + 1) % n]
        ex, ey = qx - px, qy - py
        den = dx * ey - dy * ex
        if abs(den) < 1e-9:
            continue
        t = ((px - ax) * ey - (py - ay) * ex) / den
        s = ((px - ax) * dy - (py - ay) * dx) / den
        if 0 <= s < 1 and 0 <= t <= 1:
            ts.append(t)
    ts.sort()
    out = []
    for a, b in zip(ts[::2], ts[1::2]):
        a, b = a + trim / L, b - trim / L
        if (b - a) * L > trim * 1.5:
            out.append(((ax + dx * a, ay + dy * a), (ax + dx * b, ay + dy * b)))
    return out


def swoosh_arrow(x1, y1, x2, y2, thick=8, seed=1, color="#B5D1FF", flavor=None):
    r = random.Random(seed * 7 + 3)
    flavor = flavor or r.choice(ARROW_FLAVORS)
    L = math.hypot(x2 - x1, y2 - y1)
    H = min(max(thick * 4.1, 26), L * 0.95, 84)
    s, q = 0.29 * H, H * 0.018
    pts = [(0, -s / 2), (L - 0.5 * H, -s / 2), (L - 0.69 * H, -0.29 * H), (L - 0.67 * H, -0.49 * H), (L, 0),
           (L - 0.67 * H, 0.49 * H), (L - 0.69 * H, 0.29 * H), (L - 0.5 * H, s / 2), (0, s / 2)]
    pts = [(x + r.uniform(-q, q), y + r.uniform(-q, q)) for x, y in pts]

    def path(ps):
        return "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in ps)

    out = ""
    for k in range(2 if H > 34 else 1):
        loose = [(x + r.uniform(-q, q) * (1 + k), y + r.uniform(-q, q) * (1 + k)) for x, y in pts]
        out += f'<path d="{path(loose)} Z" stroke-width="{f(max(2, H * 0.06))}"></path>'
    step = H * {"scribble": 0.115, "hatch": 0.17, "dense": 0.078}[flavor]
    far, d, last = L + H, -(L + H), None
    while d < far:
        a = math.radians(-42) + r.uniform(-0.05, 0.05)
        cx, cy = L / 2 + d * math.sin(math.radians(42)), d * math.cos(math.radians(42))
        ux, uy = math.cos(a) * far, math.sin(a) * far
        for p0, p1 in _inside_spans(pts, cx - ux, cy - uy, cx + ux, cy + uy, H * 0.045):
            out += f'<path d="{path([p0, p1])}"></path>'
            if flavor != "hatch" and last and math.dist(last, p1) < step * 1.9:
                out += f'<path d="{path([last, p1])}"></path>'
            last = p1
        d += step * r.uniform(0.82, 1.18)
    fill = TINT if color == "#B5D1FF" else "#F4F6F9"
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    frag = (f'<g transform="translate({f(x1)} {f(y1)}) rotate({ang:.2f})" fill="none" stroke="{color}" '
            f'stroke-width="{f(max(1.7, H * 0.05))}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{path(pts)} Z" fill="{fill}" stroke="none"></path>{out}</g>')
    pad = H / 2 + 4
    return frag, (min(x1, x2) - pad, min(y1, y2) - pad, abs(x2 - x1) + 2 * pad, abs(y2 - y1) + 2 * pad)


def _pencil(x1, y1, x2, y2, r, col, sw, op=1.0, j=1.2, over=(2, 9)):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    o1, o2 = r.uniform(*over), r.uniform(*over)
    ax, ay = x1 - ux * o1 + r.uniform(-j, j), y1 - uy * o1 + r.uniform(-j, j)
    bx, by = x2 + ux * o2 + r.uniform(-j, j), y2 + uy * o2 + r.uniform(-j, j)
    bow = r.uniform(-1, 1) * min(3, L * 0.012)
    mx, my = (ax + bx) / 2 - uy * bow, (ay + by) / 2 + ux * bow
    return (f'<path d="M {f(ax)} {f(ay)} Q {f(mx)} {f(my)} {f(bx)} {f(by)}" fill="none" stroke="{col}" '
            f'stroke-width="{f(sw)}" stroke-opacity="{op}" stroke-linecap="round"></path>')


def sketch_box(x, y, w, h, seed=1, col=LINE, sw=2.6, fill="#FFFFFF", tint=None, tilt=0.0):
    r = random.Random(seed)
    j = min(w, h) * 0.012 + 0.8
    c = [(x + r.uniform(-j, j), y + r.uniform(-j, j)), (x + w + r.uniform(-j, j), y + r.uniform(-j, j)),
         (x + w + r.uniform(-j, j), y + h + r.uniform(-j, j)), (x + r.uniform(-j, j), y + h + r.uniform(-j, j))]
    out = ""
    if fill and fill != "none":
        out += '<path d="M ' + " L ".join(f"{f(a)} {f(b)}" for a, b in c) + f' Z" fill="{fill}"></path>'
    if tint:
        o = 3 + min(w, h) * 0.01
        out += ('<path d="M ' + " L ".join(f"{f(a + o * 0.6)} {f(b + o)}" for a, b in c) +
                f' Z" fill="{tint}"></path>')
    for i in range(4):
        a, b = c[i], c[(i + 1) % 4]
        out += _pencil(*a, *b, r, col, sw)
    for i in range(4):
        a, b = c[i], c[(i + 1) % 4]
        out += _pencil(*a, *b, r, col, sw * 0.42, op=0.45, j=2.2, over=(0, 5))
    cx, cy = x + w / 2, y + h / 2
    rot = f' transform="rotate({f(tilt)} {f(cx)} {f(cy)})"' if tilt else ""
    return f'<g{rot}>{out}</g>'


FLAVORS = ("circled", "sketch_square", "tilted_card", "sticky", "brackets", "stacked")
_last_flavor = [None]


def pick_flavor(used=()):
    pool = [x for x in FLAVORS if x not in used and x != _last_flavor[0]] or \
           [x for x in FLAVORS if x != _last_flavor[0]]
    choice = random.SystemRandom().choice(pool)
    _last_flavor[0] = choice
    return choice


def _green(cx, cy, rx, ry, seed, rot=-10, n=5):
    r = random.Random(seed)
    u = f"gp{seed}"
    s = ""
    for k in range(n):
        yy = -ry * 0.7 + 1.4 * ry * k / (n - 1) + r.uniform(-3, 3)
        w = rx * math.sqrt(max(1 - (yy / ry) ** 2, 0.15)) * r.uniform(0.8, 0.95)
        sw = ry * 1.4 / (n - 1) * r.uniform(1.2, 1.4)
        s += (f'<path d="M {f(cx - w)} {f(cy + yy)} Q {f(cx)} {f(cy + yy + r.uniform(-8, 8))} {f(cx + w)} {f(cy + yy + r.uniform(-4, 4))}" '
              f'stroke="{GREEN}" stroke-width="{f(sw)}" stroke-linecap="round" fill="none" stroke-opacity="{r.uniform(0.85, 1):.2f}"></path>')
    for k in range(24):
        yy = r.uniform(-ry * 0.8, ry * 0.8)
        w = rx * 0.7 * math.sqrt(max(1 - (yy / ry) ** 2, 0))
        col = "#FFFFFF" if k % 3 else GREEN_DEEP
        s += (f'<path d="M {f(cx - w)} {f(cy + yy)} L {f(cx + w)} {f(cy + yy + r.uniform(-3, 3))}" stroke="{col}" '
              f'stroke-opacity="{r.uniform(0.2, 0.45):.2f}" stroke-width="{r.uniform(0.8, 2):.1f}" stroke-linecap="round"></path>')
    return (f'<defs>{_rough(u, 0.04, 8, seed, 20)}</defs>'
            f'<g filter="url(#{u})" transform="rotate({f(rot)} {f(cx)} {f(cy)})">{s}</g>')


def _seg(x1, y1, x2, y2, r, col=LINE, sw=2.6):
    return _pencil(x1, y1, x2, y2, r, col, sw) + _pencil(x1, y1, x2, y2, r, col, sw * 0.42, op=0.45, j=2.2, over=(0, 5))


def _lasso(cx, cy, rx, ry, start, turns, wob, seed, steps=70):
    rr = random.Random(seed)
    ph = [rr.uniform(0, 6.28) for _ in range(3)]
    n = int(steps * turns)
    pts = []
    for i in range(n + 1):
        t = start + 2 * math.pi * turns * i / n
        m = 1 + wob * (0.5 * math.sin(2 * t + ph[0]) + 0.3 * math.sin(3 * t + ph[1]) + 0.2 * math.sin(5 * t + ph[2])) + 0.035 * i / n
        pts.append((cx + rx * m * math.cos(t), cy + ry * m * math.sin(t)))
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts)


def focal_mark(cx, cy, w, h, seed=1, flavor=None):
    flavor = flavor or pick_flavor()
    r = random.Random(seed)
    x, y = cx - w / 2, cy - h / 2
    gx, gy = w * 0.4, h * 0.3
    if flavor == "circled":
        st = r.uniform(0, 6.28)
        frag = (_green(cx, cy, gx, gy, seed, -8) + f'<g transform="rotate(-10 {f(cx)} {f(cy)})">'
                f'<path d="{_lasso(cx, cy, w * 0.5, h * 0.46, st, 1.3, 0.05, seed)}" fill="none" stroke="{LINE}" '
                f'stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"></path></g>'
                + sparkle(x + w * 0.98, y + h * 0.04, h * 0.1) + sparkle(x + w * 1.05, y + h * 0.2, h * 0.055))
    elif flavor == "sketch_square":
        frag = (sketch_box(x, y, w, h, seed, fill="#FFFFFF", sw=2.8) + _green(cx, cy, gx, gy, seed, -6)
                + "".join(f'<path d="M {f(x + w + 18)} {f(cy + d)} L {f(x + w + 42)} {f(cy + d * 1.3)}" stroke="{MIST}" '
                          f'stroke-width="3" stroke-linecap="round"></path>' for d in (-h * 0.28, 0, h * 0.28)))
    elif flavor == "tilted_card":
        frag = (sketch_box(x + 10, y + 10, w, h, seed + 5, col=MIST, sw=2, fill="#FFFFFF", tilt=-4)
                + sketch_box(x, y, w, h, seed, fill="#FFFFFF", sw=2.8, tilt=3) + _green(cx, cy, gx * 0.95, gy, seed, -3)
                + sparkle(x + w + 4, y - 8, h * 0.09, PRIMARY))
    elif flavor == "sticky":
        fo = min(w, h) * 0.2
        frag = (f'<path d="M {f(x)} {f(y)} L {f(x + w)} {f(y)} L {f(x + w)} {f(y + h - fo)} L {f(x + w - fo)} {f(y + h)} '
                f'L {f(x)} {f(y + h)} Z" fill="#FFFFFF"></path>' + _green(cx, cy - h * 0.03, gx, gy, seed, -4))
        for a, b in [((x, y), (x + w, y)), ((x + w, y), (x + w, y + h - fo)), ((x + w - fo, y + h), (x, y + h)),
                     ((x, y + h), (x, y)), ((x + w, y + h - fo), (x + w - fo, y + h))]:
            frag += _seg(*a, *b, r)
        frag += _seg(x + w - fo, y + h, x + w - fo * 0.9, y + h - fo * 0.9, r, sw=2) + _seg(x + w - fo * 0.9, y + h - fo * 0.9, x + w, y + h - fo, r, sw=2)
    elif flavor == "brackets":
        L = min(w, h) * 0.2
        frag = _green(cx, cy, gx, gy, seed, -6)
        for px, py, dx, dy in [(x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)]:
            frag += _seg(px, py, px + dx * L, py, r, sw=3) + _seg(px, py, px, py + dy * L, r, sw=3)
        frag += sparkle(x + w + 18, y - 18, h * 0.09)
    elif flavor == "stacked":
        frag = (sketch_box(x + w * 0.1, y - h * 0.1, w * 0.92, h * 0.95, seed + 4, col=MIST, sw=2.2, fill="#FFFFFF", tint=TINT)
                + sketch_box(x - w * 0.02, y + h * 0.08, w * 0.92, h * 0.95, seed, sw=2.8, fill="#FFFFFF")
                + _green(cx - w * 0.06, cy + h * 0.12, gx * 0.9, gy, seed, -4))
    else:
        raise ValueError(f"unknown flavor {flavor}")
    return frag, flavor


def edge_point(sx, sy, cx, cy, w, h, gap=10):
    dx, dy = cx - sx, cy - sy
    t = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
    L = math.hypot(dx, dy)
    ex, ey = cx - dx * t, cy - dy * t
    return ex - dx / L * gap, ey - dy / L * gap


def chevron(x, y, w, h, seed=1):
    r = random.Random(seed)
    poly = [(x + 4, y + 6), (x + w - 70, y + 4), (x + w - 6, y + h / 2), (x + w - 70, y + h - 4), (x + 4, y + h - 6)]
    wedge = (f"M {f(x + w - 74)} {f(y + h - 4)} L {f(x + w - 6)} {f(y + h / 2)} L {f(x + w - 2)} {f(y + h / 2 + 8)} "
             f"L {f(x + w - 60)} {f(y + h)} Z")
    return (f'<g><path d="{wedge}" fill="{LINE}" opacity="0.55"></path>'
            f'<path d="{_jit_poly(poly, r, 2)}" fill="#FFFFFF" stroke="{LINE}" stroke-width="2.6" stroke-linejoin="round"></path>'
            f'<path d="{_jit_poly(poly, r, 3)}" fill="none" stroke="{LINE}" stroke-width="1.2" stroke-linejoin="round" opacity="0.5"></path></g>')


def brush_panel(x, y, w, h, seed=1, fill=TINT, n=2.2):
    r = random.Random(seed)
    d = _smooth_closed(_blob_pts(x, y, w, h, n, r, inset=0, jit=0.06 if n > 3 else 0.08, k=14 if n < 3 else 20))
    return f'<g><defs>{_rough(f"bp{seed}", 0.03, 14, seed)}</defs><path d="{d}" fill="{fill}" opacity="0.9" filter="url(#bp{seed})"></path></g>'


class Pen:
    def __init__(self, seed=77, ink=LINE, sw=2.2):
        self.r = random.Random(seed)
        self.ink, self.sw = ink, sw

    def line(self, x1, y1, x2, y2, col=None, sw=None, op=1.0, j=1.0):
        r = self.r
        col, sw = col or self.ink, sw or self.sw
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        o1, o2 = r.uniform(0.5, 3), r.uniform(0.5, 3)
        ax, ay = x1 - ux * o1 + r.uniform(-j, j), y1 - uy * o1 + r.uniform(-j, j)
        bx, by = x2 + ux * o2 + r.uniform(-j, j), y2 + uy * o2 + r.uniform(-j, j)
        bow = r.uniform(-1, 1) * min(2.2, L * 0.02)
        mx, my = (ax + bx) / 2 - uy * bow, (ay + by) / 2 + ux * bow
        return (f'<path d="M {f(ax)} {f(ay)} Q {f(mx)} {f(my)} {f(bx)} {f(by)}" fill="none" stroke="{col}" '
                f'stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="round"></path>')

    def poly(self, pts, fill=None, col=None):
        out = ""
        if fill:
            out += '<path d="M ' + " L ".join(f"{f(x + 3)} {f(y + 3)}" for x, y in pts) + f' Z" fill="{fill}"></path>'
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            out += self.line(*a, *b, col=col)
            out += self.line(*a, *b, col=col, sw=1.1, op=0.45, j=1.6)
        return out

    def rect(self, x, y, w, h, fill=None, col=None):
        return self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, col)

    def ellipse(self, cx, cy, rx, ry, fill=None, col=None):
        r = self.r
        col = col or self.ink
        out = ""
        if fill:
            out += f'<ellipse cx="{f(cx + 2.5)}" cy="{f(cy + 2.5)}" rx="{rx}" ry="{ry}" fill="{fill}"></ellipse>'
        for p, (w, op, turns) in enumerate([(self.sw, 1, 1.08), (1.1, 0.45, 0.9)]):
            st = r.uniform(0, 6.28)
            pts = []
            for i in range(41):
                t = st + 2 * math.pi * turns * i / 40
                m = 1 + 0.025 * math.sin(3 * t + p) + (0.04 * i / 40 if p == 0 else 0)
                pts.append((cx + rx * m * math.cos(t), cy + ry * m * math.sin(t)))
            out += ('<path d="M ' + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) +
                    f'" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round"></path>')
        return out

    def check(self, x, y, s=1.0):
        return (self.line(x, y, x + 7 * s, y + 8 * s, col=PRIMARY, sw=3.5) +
                self.line(x + 7 * s, y + 8 * s, x + 21 * s, y - 10 * s, col=PRIMARY, sw=3.5))


def sparkle(x, y, s, col=MIST):
    return (f'<path transform="translate({f(x - s / 2)} {f(y - s / 2)}) scale({f(s / 40)})" '
            f'd="M20 2 Q22 18 38 20 Q22 22 20 38 Q18 22 2 20 Q18 18 20 2 Z" fill="{col}"></path>')


def zigzag(x, y, w=50, h=16, col=MIST, sw=2.5):
    n = 5
    pts = [(x + w * i / n, y + (h if i % 2 == 0 else 0)) for i in range(n + 1)]
    return (f'<path d="M ' + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) +
            f'" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"></path>')


def dots(points, r=3.5, col=MIST):
    return "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{col}"></circle>' for x, y in points)


def motion_ticks(x, y, col=MIST, sw=2.5):
    return "".join(f'<path d="M {f(x)} {f(y + dy)} L {f(x + 20)} {f(y + dy * 1.4 - 4)}" fill="none" stroke="{col}" '
                   f'stroke-width="{sw}" stroke-linecap="round"></path>' for dy in (-16, 0, 16))


def place(fragment, bbox, label=None):
    x, y, w, h = bbox
    a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg {a11y} width="{f(w)}" height="{f(h)}" viewBox="{f(x)} {f(y)} {f(w)} {f(h)}" '
            f'style="position: absolute; left: {f(x)}px; top: {f(y)}px; overflow: visible">{fragment}</svg>')


def page_svg(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
            f'<rect width="{width}" height="{height}" fill="#FFFFFF"></rect>{body}</svg>')


def icon(name, x, y, s=44, seed=1, ink=MIST, sw=2.5):
    p = Pen(seed, ink=ink, sw=sw)
    u = s / 44
    X = lambda v: x + v * u
    Y = lambda v: y + v * u
    if name == "mail":
        return p.rect(X(2), Y(8), 40 * u, 28 * u) + p.line(X(2), Y(9), X(22), Y(24)) + p.line(X(22), Y(24), X(42), Y(9))
    if name == "chat":
        return (p.poly([(X(2), Y(4)), (X(42), Y(4)), (X(42), Y(30)), (X(16), Y(30)), (X(8), Y(40)), (X(9), Y(30)), (X(2), Y(30))])
                + p.line(X(10), Y(14), X(34), Y(14)) + p.line(X(10), Y(21), X(26), Y(21)))
    if name == "cursor":
        return p.poly([(X(8), Y(2)), (X(36), Y(26)), (X(23), Y(27)), (X(30), Y(41)), (X(24), Y(43)), (X(17), Y(30)), (X(8), Y(38))])
    if name == "clock":
        return p.ellipse(X(22), Y(22), 19 * u, 19 * u) + p.line(X(22), Y(22), X(22), Y(10)) + p.line(X(22), Y(22), X(31), Y(28))
    if name == "chart":
        return (p.line(X(4), Y(40), X(42), Y(40)) + p.rect(X(8), Y(24), 7 * u, 16 * u) + p.rect(X(19), Y(14), 7 * u, 26 * u)
                + p.rect(X(30), Y(6), 7 * u, 34 * u))
    if name == "search":
        return p.ellipse(X(18), Y(18), 13 * u, 13 * u) + p.line(X(28), Y(28), X(41), Y(41), sw=sw * 1.3)
    if name == "person":
        return p.ellipse(X(22), Y(12), 8 * u, 8 * u) + p.poly([(X(8), Y(40)), (X(11), Y(26)), (X(33), Y(26)), (X(36), Y(40))])
    if name == "list":
        out = p.rect(X(6), Y(2), 32 * u, 40 * u)
        for i, yy in enumerate((12, 22, 32)):
            out += p.rect(X(11), Y(yy - 3), 6 * u, 6 * u) + p.line(X(21), Y(yy), X(33 - 4 * i), Y(yy))
        return out
    if name == "funnel":
        return p.poly([(X(3), Y(4)), (X(41), Y(4)), (X(26), Y(22)), (X(26), Y(38)), (X(18), Y(42)), (X(18), Y(22))])
    if name == "sun":
        out = p.ellipse(X(22), Y(22), 8 * u, 8 * u)
        for k in range(8):
            a = k * math.pi / 4
            out += p.line(X(22 + 13 * math.cos(a)), Y(22 + 13 * math.sin(a)), X(22 + 19 * math.cos(a)), Y(22 + 19 * math.sin(a)))
        return out
    if name == "coins":
        return (p.ellipse(X(22), Y(12), 16 * u, 6 * u) + p.ellipse(X(22), Y(22), 16 * u, 6 * u) + p.ellipse(X(22), Y(32), 16 * u, 6 * u))
    if name == "grid":
        out = p.rect(X(3), Y(5), 38 * u, 34 * u)
        for v in (16, 28):
            out += p.line(X(3), Y(v), X(41), Y(v))
        for v in (16, 29):
            out += p.line(X(v), Y(5), X(v), Y(39))
        return out
    if name == "target":
        return p.ellipse(X(22), Y(22), 19 * u, 19 * u) + p.ellipse(X(22), Y(22), 8 * u, 8 * u)
    return (p.poly([(X(8), Y(2)), (X(30), Y(2)), (X(38), Y(10)), (X(38), Y(42)), (X(8), Y(42))])
            + p.line(X(14), Y(16), X(32), Y(16)) + p.line(X(14), Y(24), X(32), Y(24)) + p.line(X(14), Y(32), X(26), Y(32)))


def plus_sign(x, y, s=18, col=MIST, sw=2.5):
    return (f'<path d="M {f(x - s / 2)} {f(y)} L {f(x + s / 2)} {f(y)} M {f(x)} {f(y - s / 2)} L {f(x)} {f(y + s / 2)}" '
            f'stroke="{col}" stroke-width="{sw}" stroke-linecap="round"></path>')


def burst(x, y, s=34, col=MIST, sw=2.5, angle=-90):
    out = ""
    for da, ln in ((-28, 0.7), (0, 1.0), (28, 0.7)):
        a = math.radians(angle + da)
        out += (f'<path d="M {f(x + s * 0.3 * math.cos(a))} {f(y + s * 0.3 * math.sin(a))} L {f(x + s * ln * math.cos(a))} '
                f'{f(y + s * ln * math.sin(a))}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"></path>')
    return out


def arc_stroke(x, y, w=110, col=MIST, sw=2.5):
    return (f'<path d="M {f(x)} {f(y)} Q {f(x + w * 0.45)} {f(y + w * 0.35)} {f(x + w)} {f(y + w * 0.05)}" fill="none" '
            f'stroke="{col}" stroke-width="{sw}" stroke-linecap="round"></path>')


def _overlaps(a, b, pad=0):
    return not (a[0] + a[2] + pad < b[0] or b[0] + b[2] + pad < a[0] or a[1] + a[3] + pad < b[1] or b[1] + b[3] + pad < a[1])


def blot_behind(box, seed=1, style=None, round_=False):
    r = random.Random(seed)
    style = style or r.choice(("shadow", "halo"))
    x, y, w, h = box
    n = 2.2 if round_ else 4.2
    if style == "shadow":
        dx, dy = w * r.uniform(0.04, 0.07), h * r.uniform(0.06, 0.1)
        return brush_panel(x + dx, y + dy, w * 1.02, h * 1.02, seed + 70, n=n)
    return brush_panel(x - w * 0.06, y - h * 0.07, w * 1.12, h * 1.14, seed + 70, n=n)


def dress(width, height, occupied, seed=1, n=3, blot_box=None, blot=None, top=150, k=1.0, blue_ok=True,
          blot_style=None, blot_round=False):
    r = random.Random(seed)
    back = ""
    use_blot = blot if blot is not None else (r.random() < 0.4)
    if use_blot and blot_box:
        back = blot_behind(blot_box, seed, blot_style, blot_round)
    kinds = ["zigzag", "dots", "sparkle", "plus", "burst", "ticks", "arc"]
    r.shuffle(kinds)
    blue_done = not blue_ok
    placed, front = [], ""
    for kind in kinds:
        if len(placed) >= n:
            break
        size = {"zigzag": (60, 22), "dots": (60, 40), "sparkle": (34, 34), "plus": (24, 24), "burst": (40, 36),
                "ticks": (26, 52), "arc": (110, 40)}[kind]
        sw_, sh_ = size[0] * k, size[1] * k
        for _ in range(80):
            x = r.uniform(40 * k, width - 40 * k - sw_)
            y = r.uniform(top * k, height - 40 * k - sh_)
            rect = (x, y, sw_, sh_)
            if any(_overlaps(rect, o, 26 * k) for o in occupied + placed):
                continue
            near = any(_overlaps(rect, o, 160 * k) for o in occupied)
            if not near:
                continue
            placed.append(rect)
            if kind == "zigzag":
                front += zigzag(x, y + 4 * k, 56 * k, 16 * k)
            elif kind == "dots":
                front += dots([(x + 6 * k, y + 30 * k), (x + 30 * k, y + 8 * k), (x + 52 * k, y + 26 * k)], 4 * k)
            elif kind == "sparkle":
                col = PRIMARY if not blue_done else MIST
                blue_done = True
                front += sparkle(x + sw_ / 2, y + sh_ / 2, sw_, col)
            elif kind == "plus":
                front += plus_sign(x + sw_ / 2, y + sh_ / 2, 22 * k)
            elif kind == "burst":
                front += burst(x + sw_ / 2, y + sh_, 36 * k)
            elif kind == "ticks":
                front += motion_ticks(x, y + sh_ / 2)
            else:
                front += arc_stroke(x, y + 6 * k, 104 * k)
            break
    return back, front
