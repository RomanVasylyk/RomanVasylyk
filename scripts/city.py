"""Isometric drawing helpers for the project city in README.md.

    pip install fonttools
    python scripts/scenes.py

scenes.py holds the layout, labels and landmarks; this file only draws. Every image is a self-contained SVG written to assets/. Text is converted to
outlines, so nothing is loaded from the network when the README is viewed.
"""
import math
import random
from pathlib import Path

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
TW, TH, ZH = 48, 24, 48  # screen size of one grid unit

# ---------------------------------------------------------------- colour


def rgb(h):
    return tuple(int(h[k:k + 2], 16) for k in (1, 3, 5))


def mix(a, b, t):
    x, y = rgb(a), rgb(b)
    return "#%02x%02x%02x" % tuple(round(p + (q - p) * t) for p, q in zip(x, y))


def mul(a, f):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(p * f))) for p in rgb(a))


DAY = dict(
    night=False, pin="#0e7c66", pin_ink="#ffffff", plate="#ffffff", plate_ink="#12312a",
    plate_line="#c9d8d1", route="#0e7c66", walker="#f0a229", walker_ring="#ffffff",
    glass="#8fb7c4", sky="#dbe8ee",
)
NIGHT = dict(
    night=True, pin="#5dd5b3", pin_ink="#00382b", plate="#17242b", plate_ink="#e6f3ee",
    plate_line="#3a5058", route="#5dd5b3", walker="#ffc861", walker_ring="#3b2a08",
    glass="#1c3340", sky="#e9dfb8",
)

GRASS, PAVE, ROAD, WATER = "#a9cf9b", "#e6e2d6", "#c9ccc9", "#7cc0d6"
SOIL, ROCK = "#b98b62", "#8f7a6b"
WALL, SAND, BRICK, SLATE, COPPER, TILE = "#f3ead9", "#e4cfa6", "#c0694f", "#6d7d88", "#5aa690", "#cf5f43"
# surfaces that need their own night colour instead of the generic tint
NIGHT_BASE = {GRASS: "#1d4d47", "#8dbb7e": "#205750", "#a4cd92": "#28665b", "#7fae72": "#1f5a4c", PAVE: "#3f566b", ROAD: "#2b3d52",
              WATER: "#1b5a86", SOIL: "#4a3f48", ROCK: "#363442", "#7fb873": "#256b55", "#c8674c": "#7d4650",
              "#5f9d62": "#2f7d68", "#74ad63": "#3a8a6c", "#4f8c63": "#27705f"}
LEAF = ["#5f9d62", "#74ad63", "#4f8c63"]


class Scene:
    def __init__(self, w, h, ox, oy, pal, seed=7):
        self.vb = None
        self.w, self.h, self.ox, self.oy, self.p = w, h, ox, oy, pal
        self.out, self.over, self.defs, self.css = [], [], [], []
        self.rnd = random.Random(seed)
        self.n = 0

    # projection: i runs right-down, j runs left-down, z runs up
    def P(self, i, j, z=0.0):
        return self.ox + (i - j) * TW, self.oy + (i + j) * TH - z * ZH

    def lit(self, c, face):
        if self.p["night"]:
            if c in NIGHT_BASE:
                return mul(NIGHT_BASE[c], {"top": 1.08, "left": .86, "right": .66, "flat": 1.0}[face])
            f = {"top": .92, "left": .80, "right": .58, "flat": .80}[face]
            return mul(mix(c, "#2a4c86", .56), f)
        f = {"top": 1.03, "left": .96, "right": .80, "flat": 1.0}[face]
        c = mul(c, f)
        return mix(c, "#4a5f94", .07) if face == "right" else c

    def raw(self, s, over=False):
        (self.over if over else self.out).append(s)

    def uid(self, k="g"):
        self.n += 1
        return f"{k}{self.n}"

    @staticmethod
    def d(pts, close=True):
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")

    def poly(self, pts3, fill, extra=""):
        self.raw(f'<path d="{self.d([self.P(*p) for p in pts3])}" fill="{fill}"{extra}/>')

    def line(self, pts3, stroke, w, extra=""):
        self.raw(f'<path d="{self.d([self.P(*p) for p in pts3], False)}" fill="none" stroke="{stroke}" '
                 f'stroke-width="{w}"{extra}/>')

    # ------------------------------------------------------------ solids
    def flat(self, i, j, w, d, c, z=0.0, face="flat"):
        self.poly([(i, j, z), (i + w, j, z), (i + w, j + d, z), (i, j + d, z)], self.lit(c, face))

    def shadow(self, i, j, w, d, h):
        a, b = .5 * h, -.12 * h
        op = .30 if self.p["night"] else .13
        pts = [(i, j + d, 0), (i + w, j + d, 0), (i + w + a, j + d + b, 0), (i + w + a, j + b, 0), (i + a, j + b, 0), (i, j, 0)]
        self.poly(pts, "#0b1f2e", f' opacity="{op}"')

    def box(self, i, j, w, d, h, c, z=0.0, top=None, shade=True):
        if shade and z == 0:
            self.shadow(i, j, w, d, h)
        t = z + h
        self.poly([(i, j + d, z), (i + w, j + d, z), (i + w, j + d, t), (i, j + d, t)], self.lit(c, "left"))
        self.poly([(i + w, j + d, z), (i + w, j, z), (i + w, j, t), (i + w, j + d, t)], self.lit(c, "right"))
        self.poly([(i, j, t), (i + w, j, t), (i + w, j + d, t), (i, j + d, t)], self.lit(top or c, "top"))

    def wl(self, i, j, z, w, h, c, face="left"):  # rectangle on a left-facing wall
        self.poly([(i, j, z), (i + w, j, z), (i + w, j, z + h), (i, j, z + h)], c)

    def wr(self, i, j, z, w, h, c):  # rectangle on a right-facing wall
        self.poly([(i, j, z), (i, j - w, z), (i, j - w, z + h), (i, j, z + h)], c)

    def glass(self, side, i, j, z, w, h, lit=.55):
        extra = ""
        if self.p["night"]:
            on = self.rnd.random() < lit
            c = self.rnd.choice(["#ffd37a", "#ffc65c", "#ffe0a0"]) if on else "#1b2f42"
            if on and self.rnd.random() < .10:
                extra = f' class="tw" style="animation-delay:-{self.rnd.randint(0, 14)}s"'
        else:
            c = self.p["glass"] if side == "l" else mul(self.p["glass"], .82)
        q = [(i, j, z), (i + w, j, z), (i + w, j, z + h), (i, j, z + h)] if side == "l" else \
            [(i, j, z), (i, j - w, z), (i, j - w, z + h), (i, j, z + h)]
        self.poly(q, c, extra)

    def windows(self, i, j, w, d, z, h, cols_l, cols_r, rows, m=.12, lit=.55, fw=.55, fh=.55):
        """Even window grid on both visible walls of a box."""
        for r in range(rows):
            ch = (h - 2 * m) / rows
            zz = z + m + r * ch + ch * (1 - fh) / 2
            for k in range(cols_l):
                cw = (w - 2 * m) / cols_l
                self.glass("l", i + m + k * cw + cw * (1 - fw) / 2, j + d, zz, cw * fw, ch * fh, lit)
            for k in range(cols_r):
                cw = (d - 2 * m) / cols_r
                self.glass("r", i + w, j + d - m - k * cw - cw * (1 - fw) / 2, zz, cw * fw, ch * fh, lit)

    def gable(self, i, j, w, d, z, rh, c, axis="i", e=.06, wall=WALL):
        """Pitched roof; ridge runs along `axis`."""
        a, b, zz = z - e * .8, z + rh, z
        if axis == "i":
            m = j + d / 2
            self.poly([(i - e, j - e, a), (i + w + e, j - e, a), (i + w + e, m, b), (i - e, m, b)], self.lit(c, "right"))
            self.poly([(i + w, j, zz), (i + w, j + d, zz), (i + w, m, b - .03)], self.lit(wall, "right"))
            self.poly([(i - e, j + d + e, a), (i + w + e, j + d + e, a), (i + w + e, m, b), (i - e, m, b)], self.lit(c, "left"))
        else:
            m = i + w / 2
            self.poly([(i - e, j - e, a), (i - e, j + d + e, a), (m, j + d + e, b), (m, j - e, b)], self.lit(c, "top"))
            self.poly([(i, j + d, zz), (i + w, j + d, zz), (m, j + d, b - .03)], self.lit(wall, "left"))
            self.poly([(i + w + e, j - e, a), (i + w + e, j + d + e, a), (m, j + d + e, b), (m, j - e, b)], self.lit(c, "right"))

    def pyramid(self, i, j, w, d, z, h, c, e=0.0):
        a = (i + w / 2, j + d / 2, z + h)
        i, j, w, d = i - e, j - e, w + 2 * e, d + 2 * e
        self.poly([(i, j + d, z), (i + w, j + d, z), a], self.lit(c, "left"))
        self.poly([(i + w, j + d, z), (i + w, j, z), a], self.lit(c, "right"))

    def grad(self, a, b):
        u = self.uid()
        self.defs.append(f'<linearGradient id="{u}"><stop offset=".25" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
        return f"url(#{u})"

    def cyl(self, i, j, r, z, h, c, top=None):
        x, y = self.P(i, j, z)
        rx, ry, hh = r * TW * 1.414, r * TH * 1.414, h * ZH
        g = self.grad(self.lit(c, "left"), self.lit(c, "right"))
        self.raw(f'<path d="M{x-rx:.1f} {y-hh:.1f}V{y:.1f}A{rx:.1f} {ry:.1f} 0 0 0 {x+rx:.1f} {y:.1f}V{y-hh:.1f}Z" fill="{g}"/>')
        self.raw(f'<ellipse cx="{x:.1f}" cy="{y-hh:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{self.lit(top or c, "top")}"/>')

    def lathe(self, i, j, z, prof, c):
        """Solid of revolution from (radius, height) pairs, smoothed."""
        x, y = self.P(i, j, z)
        k = TW * 1.2
        R = [(x + r * k, y - h * ZH) for r, h in prof]
        L = [(x - r * k, y - h * ZH) for r, h in prof][::-1]

        def smooth(p):
            s = ""
            for a in range(1, len(p) - 1):
                mx, my = (p[a][0] + p[a + 1][0]) / 2, (p[a][1] + p[a + 1][1]) / 2
                s += f"Q{p[a][0]:.1f} {p[a][1]:.1f} {mx:.1f} {my:.1f}"
            return s + f"L{p[-1][0]:.1f} {p[-1][1]:.1f}"
        rb = prof[0][0]
        g = self.grad(self.lit(c, "top"), self.lit(c, "right"))
        self.raw(f'<path d="M{R[0][0]:.1f} {R[0][1]:.1f}{smooth(R)}L{L[0][0]:.1f} {L[0][1]:.1f}{smooth(L)}'
                 f'A{rb*k:.1f} {rb*k*.5:.1f} 0 0 0 {R[0][0]:.1f} {R[0][1]:.1f}Z" fill="{g}"/>')

    # ------------------------------------------------------------ greenery and houses
    def tree(self, i, j, s=1.0, kind=None, z=0.0):
        x, y = self.P(i, j, z)
        c = self.rnd.choice(LEAF)
        op = .28 if self.p["night"] else .14
        self.raw(f'<ellipse cx="{x+6*s:.1f}" cy="{y-1:.1f}" rx="{13*s:.1f}" ry="{6*s:.1f}" fill="#0b1f2e" opacity="{op}"/>')
        self.raw(f'<path d="M{x:.1f} {y:.1f}v{-11*s:.1f}" stroke="{self.lit("#8a6246","right")}" stroke-width="{3.2*s:.1f}"/>')
        kind = kind or self.rnd.choice("bbc")
        lt, dk = self.lit(c, "top"), self.lit(c, "right")
        if kind == "b":
            r = 11.5 * s
            cy = y - 20 * s
            self.raw(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dk}"/>'
                     f'<path d="M{x+r*.35:.1f} {cy-r*.94:.1f}A{r:.1f} {r:.1f} 0 1 0 {x-r*.1:.1f} {cy+r:.1f}A{r*1.25:.1f} {r*1.25:.1f} 0 0 0 {x+r*.35:.1f} {cy-r*.94:.1f}Z" fill="{lt}"/>')
        else:
            for a, b, hw in ((8, 24, 11), (17, 35, 8.5)):
                self.raw(f'<path d="M{x-hw*s:.1f} {y-a*s:.1f}L{x:.1f} {y-b*s:.1f}L{x:.1f} {y-(a-3)*s:.1f}Z" fill="{lt}"/>'
                         f'<path d="M{x+hw*s:.1f} {y-a*s:.1f}L{x:.1f} {y-b*s:.1f}L{x:.1f} {y-(a-3)*s:.1f}Z" fill="{dk}"/>')

    def house(self, i, j, w=.8, d=.7, h=.42, axis="i", roof=TILE, wall=WALL):
        self.box(i, j, w, d, h, wall)
        self.glass("l", i + w * .16, j + d, h * .32, w * .2, h * .4)
        self.glass("l", i + w * .62, j + d, h * .32, w * .2, h * .4)
        self.glass("r", i + w, j + d * .62, h * .32, d * .26, h * .4)
        self.gable(i, j, w, d, h, .36, roof, axis, wall=wall)

    def lamp(self, i, j):
        x, y = self.P(i, j)
        n = self.p["night"]
        if n:
            u = self.uid()
            self.defs.append(f'<radialGradient id="{u}"><stop stop-color="#ffcf7a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient>')
            self.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="40" ry="20" fill="url(#{u})"/>')
        self.raw(f'<path d="M{x:.1f} {y:.1f}v-27" stroke="{self.lit("#5c6b73","right")}" stroke-width="2"/>'
                 f'<circle cx="{x:.1f}" cy="{y-29:.1f}" r="3.6" fill="{"#ffe3a1" if n else "#f7f3e6"}" stroke="{self.lit("#5c6b73","right")}" stroke-width="1"/>')

    # ------------------------------------------------------------ text
    def text(self, s, x, y, size, fill, font="semibold", anchor="start", over=True):
        d, w = outline(s, font, size)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        self.raw(f'<path transform="translate({x:.1f} {y:.1f})" d="{d}" fill="{fill}"/>', over)
        return w

    def pin(self, i, j, z, n, label, side="r", lift=0):
        x, y = self.P(i, j, z)
        y -= lift
        p = self.p
        size, r = 25, 23
        cy = y - 41
        w = outline(label, "semibold", size)[1]
        ww = w + r + 24
        x0 = x if side == "r" else x - ww
        tx = x0 + (r + 10 if side == "r" else 14)
        self.raw(f'<rect x="{x0:.1f}" y="{cy-20:.1f}" width="{ww:.1f}" height="40" rx="7" fill="{p["plate"]}" stroke="{p["plate_line"]}" stroke-width="1.5"/>', True)
        self.text(label, tx, cy + 8.8, size, p["plate_ink"])
        self.raw(f'<path d="M{x:.1f} {y:.1f}C{x-6:.1f} {y-12:.1f} {x-r} {y-22:.1f} {x-r:.1f} {cy:.1f}A{r} {r} 0 1 1 {x+r:.1f} {cy:.1f}'
                 f'C{x+r:.1f} {y-22:.1f} {x+6:.1f} {y-12:.1f} {x:.1f} {y:.1f}Z" fill="{p["pin"]}" stroke="{p["plate"]}" stroke-width="3"/>', True)
        self.text(str(n), x, cy + 9.8, 28, p["pin_ink"], "bold", "middle")

    def letters(self, s, i, j, size, depth, face, side, top, gap=.06):
        """Extruded capitals standing on a line of constant i, reading up-right. Returns end j."""
        placed, from_j = [], j
        for n, ch in enumerate(s):
            contours, adv = flat_glyph(ch, "bold", size)
            placed.append((contours, from_j))
            from_j -= adv + gap - KERN.get(s[n:n + 2], 0)
        for contours, from_j in reversed(placed):  # far letters first
            quads = []
            for c in contours:
                for (x0, y0), (x1, y1) in zip(c, c[1:] + c[:1]):
                    # outward normal for TrueType winding (outer contours clockwise)
                    nx, nz = -(y1 - y0), (x1 - x0)
                    ln = math.hypot(nx, nz) or 1
                    nx, nz = nx / ln, nz / ln
                    # text x runs along -j
                    vis = -nx + .816 * nz
                    if vis <= 0.02:
                        continue
                    a, b = (from_j - x0, y0), (from_j - x1, y1)
                    quads.append(((a[0] + b[0]) / 2 + .8 * (a[1] + b[1]) / 2, a, b, max(0, nz)))
            for _, a, b, up in sorted(quads):
                col = mix(side, top, up ** 1.5)
                self.poly([(i - depth, a[0], a[1]), (i, a[0], a[1]), (i, b[0], b[1]), (i - depth, b[0], b[1])], col,
                          f' stroke="{col}" stroke-width=".6"')
            dd = "".join(self.d([self.P(i, from_j - x, y) for x, y in c]) for c in contours)
            self.raw(f'<path d="{dd}" fill="{face}"/>')
        return placed[-1][1] - adv

    def svg(self, title, desc):
        css = ("@keyframes tw{0%,82%,100%{opacity:1}86%,96%{opacity:.12}}.tw{animation:tw 15s infinite}"
               "@keyframes fl{to{stroke-dashoffset:-60}}.fl{animation:fl 5s linear infinite}"
               "@keyframes dr{0%,100%{transform:translateX(-8px)}50%{transform:translateX(16px)}}.dr{animation:dr 26s ease-in-out infinite}"
               "@media (prefers-reduced-motion:reduce){.tw,.fl,.dr{animation:none}.mv{display:none}}") + "".join(self.css)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{self.vb or f'0 0 {self.w} {self.h}'}" width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{title}</title><desc id="d">{desc}</desc><style>{css}</style><defs>{"".join(self.defs)}</defs>'
                + "".join(self.out) + "".join(self.over) + "</svg>\n")


KERN = {"LY": .30, "VA": .16, "SY": .06, "YL": .02, "AS": .03}
FONTS = {k: TTFont(HERE / f"fira_sans_{k}.ttf") for k in ("bold", "semibold")}


def outline(s, font, size):
    f = FONTS[font]
    gs, cm, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    x, d = 0, ""
    for ch in s:
        g = cm[ord(ch)]
        pen = DecomposingRecordingPen(gs)
        gs[g].draw(pen)
        for op, a in pen.value:
            q = [(x + px * k, -py * k) for px, py in a if (px, py) is not None] if a and a[-1] is not None else []
            if op == "moveTo":
                d += "M%.1f %.1f" % q[0]
            elif op == "lineTo":
                d += "L%.1f %.1f" % q[0]
            elif op == "qCurveTo":
                for n, c in enumerate(q[:-1]):
                    e = q[-1] if n == len(q) - 2 else ((c[0] + q[n + 1][0]) / 2, (c[1] + q[n + 1][1]) / 2)
                    d += "Q%.1f %.1f %.1f %.1f" % (*c, *e)
            elif op == "curveTo":
                d += "C%.1f %.1f %.1f %.1f %.1f %.1f" % (*q[0], *q[1], *q[2])
            elif op == "closePath":
                d += "Z"
        x += gs[g].width * k
    return d, x


def flat_glyph(ch, font, cap):
    """Glyph as polylines in grid units, scaled so capitals are `cap` tall."""
    f = FONTS[font]
    gs, g = f.getGlyphSet(), f.getBestCmap()[ord(ch)]
    k = cap / f["OS/2"].sCapHeight
    pen = DecomposingRecordingPen(gs)
    gs[g].draw(pen)
    cs, cur = [], []
    for op, a in pen.value:
        if op == "moveTo":
            cur = [a[0]]
        elif op == "lineTo":
            cur.append(a[0])
        elif op == "qCurveTo":
            for n, c in enumerate(a[:-1]):
                e = a[-1] if n == len(a) - 2 else ((c[0] + a[n + 1][0]) / 2, (c[1] + a[n + 1][1]) / 2)
                s = cur[-1]
                for t in (.25, .5, .75, 1):
                    cur.append(tuple((1 - t) ** 2 * s[q] + 2 * t * (1 - t) * c[q] + t * t * e[q] for q in (0, 1)))
        elif op == "curveTo":
            s = cur[-1]
            for t in (.2, .4, .6, .8, 1):
                cur.append(tuple((1 - t) ** 3 * s[q] + 3 * t * (1 - t) ** 2 * a[0][q] + 3 * t * t * (1 - t) * a[1][q] + t ** 3 * a[2][q] for q in (0, 1)))
        elif op == "closePath":
            if cur[0] == cur[-1]:
                cur.pop()
            cs.append(cur)
    xmin = min(x for c in cs for x, _ in c)
    xmax = max(x for c in cs for x, _ in c)
    return [[((x - xmin) * k, y * k) for x, y in c] for c in cs], (xmax - xmin) * k
