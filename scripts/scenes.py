"""City layout: landmarks, streets and the README images."""
from city import *

I, J = 10, 15
RIVER = (7.9, 9.3)


# ------------------------------------------------------------------ landmarks
# Each takes the back corner (i, j) of a plot of roughly 4 x 4 units.

def castle(s, i, j):
    """Smart Tourism: castle hill with a baroque tower."""
    for r, z in ((1.95, 0), (1.55, .3), (1.2, .6)):
        s.cyl(i + 2, j + 2, r, z, .3, "#8dbb7e", "#a4cd92")
    z = .9
    c = WALL
    # curtain wall
    s.box(i + 1.15, j + 1.15, 1.75, 1.75, .22, SAND, z, "#d8c79f", False)
    zz = z + .22
    # tower at the back, nave in front of it
    ti, tj, t = i + 1.3, j + 1.35, .62
    s.box(ti, tj, t, t, 1.55, c, zz, None, False)
    for k in range(3):
        s.glass("l", ti + .23, tj + t, zz + .75 + k * .25, .16, .15, .7)
        s.glass("r", ti + t, tj + t - .23, zz + .75 + k * .25, .16, .15, .7)
    s.box(ti - .05, tj - .05, t + .1, t + .1, .09, SAND, zz + 1.55, None, False)
    s.lathe(ti + t / 2, tj + t / 2, zz + 1.64, [(.36, 0), (.40, .1), (.40, .28), (.20, .42), (.14, .5), (.15, .6), (.11, .74), (.03, .84), (.01, 1.12)], COPPER)
    s.box(i + 1.98, j + 1.45, .8, .5, .62, c, zz, None, False)
    s.glass("r", i + 2.78, j + 1.78, zz + .2, .16, .28, .9)
    s.gable(i + 1.98, j + 1.45, .8, .5, zz + .62, .34, TILE, "i", .04, c)
    s.box(i + 1.35, j + 2.12, 1.35, .45, .4, c, zz, None, False)
    for k in range(5):
        s.glass("l", i + 1.44 + k * .25, j + 2.57, zz + .12, .11, .17, .7)
    s.gable(i + 1.35, j + 2.12, 1.35, .45, zz + .4, .26, TILE, "i", .04, c)
    for a, b, q in ((.5, 2.5, .8), (.75, 3.0, .9), (3.35, 1.5, .8), (2.5, 3.5, .85), (1.5, 3.55, .7), (3.2, 2.7, .75)):
        s.tree(i + a, j + b, q, z=.3 if (a - 2) ** 2 + (b - 2) ** 2 < 2.6 else 0.02)
    return i + 1.61, j + 1.66, zz + 2.75


def stadium(s, i, j):
    """Safe Fitness: running track with a heartbeat mown into the grass."""
    cx, cy = i + 1.75, j + 2.0

    def oval(a, b, z=.02, n=18):
        pts = []
        for q, (mx, sg) in enumerate(((cx + a, -90), (cx - a, 90))):
            for t in range(n + 1):
                th = math.radians(sg + 180 * t / n)
                pts.append((mx + b * math.cos(th), cy + b * math.sin(th), z))
        return pts
    s.flat(i + .05, j + .25, 3.4, 3.5, PAVE)
    # stand along the far side
    for k in range(3):
        s.box(i + .55, j + .3 + k * .14, 2.4, .14, .5 - k * .14, "#8fa3ad", top=("#e8eef0", "#5aa690", "#e8eef0")[k], shade=k == 0)
    s.poly(oval(.72, 1.0), s.lit("#c8674c", "flat"))
    ln = s.lit("#f0d9cd", "flat")
    for b in (.9, .8):
        s.raw(f'<path d="{s.d([s.P(*p) for p in oval(.72, b)])}" fill="none" stroke="{ln}" stroke-width="1" opacity=".75"/>')
    s.poly(oval(.72, .68), s.lit("#7fb873", "flat"))
    hb = [(-1.25, 0), (-.55, 0), (-.42, -.16), (-.28, .12), (-.08, -.52), (.12, .46), (.3, -.12), (.42, 0), (1.25, 0)]
    s.line([(cx + a, cy + b, .02) for a, b in hb], "#ffffff" if not s.p["night"] else "#9ff0d6", 3.2, ' stroke-linejoin="round" stroke-linecap="round"')
    path = s.d([s.P(*p) for p in oval(.72, .85)])
    s.raw(f'<g class="mv"><g><animateMotion dur="11s" repeatCount="indefinite" path="{path}"/>'
          f'<path d="M0 0v-9" stroke="{s.p["walker"]}" stroke-width="5" stroke-linecap="round"/><circle cy="-15" r="3.4" fill="{s.lit("#f0c8a0","top")}"/></g></g>')
    for a, b in ((.15, .4), (3.3, .4), (.15, 3.6), (3.3, 3.6)):
        x, y = s.P(i + a, j + b)
        s.raw(f'<path d="M{x:.1f} {y:.1f}v-58" stroke="{s.lit("#7b8b94","left")}" stroke-width="2.4"/>')
        if s.p["night"]:
            s.raw(f'<ellipse cx="{x:.1f}" cy="{y-60:.1f}" rx="15" ry="10" fill="#fff3c4" opacity=".22"/>')
        s.raw(f'<rect x="{x-8:.1f}" y="{y-65:.1f}" width="16" height="8" rx="1.5" fill="{"#fff6d2" if s.p["night"] else "#dfe7ea"}"/>')
    return cx, cy, .25


def office(s, i, j):
    """Internship Manager: office block with a signed form on the roof."""
    s.flat(i, j, 3.1, 2.0, PAVE)
    s.box(i + .35, j + .35, 1.0, .95, .95, SAND)
    s.windows(i + .35, j + .35, 1.0, .95, 0, .95, 3, 3, 3)
    a, b, w, d, h = i + 1.2, j + .45, 1.45, 1.05, 1.75
    s.box(a, b, w, d, h, "#dfe8ea", top="#c4d0d4")
    s.windows(a, b, w, d, .3, h - .3, 5, 4, 5, m=.1, fw=.62, fh=.6)
    s.wl(a + .55, b + d, 0, .36, .3, s.lit("#3c6e63", "left"))
    s.box(a + .1, b + .1, w - .2, d - .2, .07, "#b5c2c6", h, None, False)
    # form with a tick
    p, q, z = a + .32, b + .62, h + .07
    s.box(p, q, .82, .09, 1.02, "#ffffff", z, None, False)
    f = q + .09
    ink = "#9fb2b8" if not s.p["night"] else "#6f8b99"
    for k, ww in enumerate((.5, .5, .32)):
        s.wl(p + .12, f, z + .82 - k * .15, ww, .055, ink)
    s.line([(p + .3, f, z + .28), (p + .43, f, z + .14), (p + .68, f, z + .46)], s.p["pin"], 5, ' stroke-linecap="round" stroke-linejoin="round"')
    s.tree(i + .3, j + 1.7, .7, "b")
    s.tree(i + 2.8, j + 1.75, .75, "c")
    return a + .73, b + .6, h + 1.15


def hall(s, i, j):
    """nConnect: conference hall with a stage screen."""
    s.flat(i, j, 3.6, 2.1, PAVE)
    a, b, w, d, h = i + .5, j + .35, 2.55, 1.2, .62
    s.box(a, b, w, d, h, WALL)
    # vaulted roof, ridge along i
    n = 9
    pr = [(b + d / 2 - math.cos(math.pi * k / n) * (d / 2), h + math.sin(math.pi * k / n) * .5) for k in range(n + 1)]
    for k in range(n):
        (y0, z0), (y1, z1) = pr[k], pr[k + 1]
        t = max(0, min(1, .5 + .5 * math.sin(math.pi * (k + .5) / n) - (.25 if k < n / 2 else 0)))
        col = mix(s.lit(COPPER, "right"), s.lit("#74bda8", "top"), t)
        s.poly([(a - .05, y0, z0), (a + w, y0, z0), (a + w, y1, z1), (a - .05, y1, z1)], col, f' stroke="{col}" stroke-width=".7"')
    s.poly([(a + w, y, z) for y, z in pr], s.lit(WALL, "right"))
    m = b + d / 2
    s.poly([(a + w, m + math.cos(math.pi * k / 10) * .36, h + .04 + math.sin(math.pi * k / 10) * .3) for k in range(11)],
           "#ffd37a" if s.p["night"] else mul(s.p["glass"], .85))
    # screen: speaker and seats in the schedule
    sc = "#123b3a" if not s.p["night"] else "#0f5a4d"
    s.wl(a + .75, b + d, .1, 1.1, .48, sc)
    hi = "#8ff0d2" if s.p["night"] else "#bfeadd"
    for r in range(3):
        for c in range(4):
            on = (r, c) in ((0, 0), (0, 2), (1, 1), (1, 3), (2, 0), (2, 2))
            s.wl(a + .82 + c * .25, b + d, .16 + r * .135, .2, .09, hi if on else mix(sc, hi, .25))
    for k in (.12, .42, 2.0, 2.28):
        s.glass("l", a + k, b + d, .1, .17, .4, .8)
    for k in range(3):
        s.glass("r", a + w, b + d - .15 - k * .34, .12, .22, .34, .8)
    s.tree(i + .22, j + 1.8, .75, "b")
    s.tree(i + 3.35, j + .5, .8, "b")
    s.tree(i + 3.35, j + 1.75, .7, "c")
    return a + .32, m, h + .5


def clock(s, i, j):
    """Work Hours Tracker: clock tower whose hands move."""
    s.flat(i, j, 2.4, 1.7, PAVE)
    a, b, w, h = i + .75, j + .4, .78, 2.15
    s.box(a - .14, b - .14, w + .28, w + .28, .3, SAND)
    s.box(a, b, w, w, h - .3, BRICK, .3, None, False)
    for k in range(3):
        s.glass("l", a + .3, b + w, .48 + k * .3, .17, .17, .8)
        s.glass("r", a + w, b + w - .3, .48 + k * .3, .17, .17, .8)
    s.box(a - .06, b - .06, w + .12, w + .12, .08, SAND, h - .78, None, False)
    s.box(a - .02, b - .02, w + .04, w + .04, .66, WALL, h - .7, None, False)
    s.box(a - .09, b - .09, w + .18, w + .18, .08, SAND, h - .04, None, False)
    face = "#fff3cf" if s.p["night"] else "#ffffff"
    ink = "#24343a"
    for side in "lr":
        x, y = s.P(a + w / 2, b + w + .02, h - .37) if side == "l" else s.P(a + w + .02, b + w / 2, h - .37)
        m = f"matrix({TW} {TH if side == 'l' else -TH} 0 {ZH} {x:.1f} {y:.1f})"
        s.raw(f'<g transform="{m}"><circle r=".3" fill="{s.lit("#6d7d88", "left" if side == "l" else "right")}"/><circle r=".26" fill="{face if side=="l" else mul(face,.9)}"/>'
              + "".join(f'<path d="M0-.24V-.2" stroke="{ink}" stroke-width=".025" transform="rotate({q*90})"/>' for q in range(4))
              + f'<path d="M0 .03V-.13" stroke="{ink}" stroke-width=".05" stroke-linecap="round" transform="rotate(245)"><animateTransform attributeName="transform" type="rotate" from="245" to="605" dur="288s" repeatCount="indefinite"/></path>'
              f'<path d="M0 .04V-.2" stroke="{ink}" stroke-width=".032" stroke-linecap="round" transform="rotate(60)"><animateTransform attributeName="transform" type="rotate" from="60" to="420" dur="24s" repeatCount="indefinite"/></path></g>')
    s.pyramid(a, b, w, w, h + .04, .85, SLATE, .07)
    x, y = s.P(a + w / 2, b + w / 2, h + .86)
    s.raw(f'<path d="M{x:.1f} {y:.1f}v-12" stroke="{s.lit(SAND,"left")}" stroke-width="2"/><circle cx="{x:.1f}" cy="{y-13:.1f}" r="3" fill="{s.lit("#e5b94d","top")}"/>')
    s.tree(i + .3, j + 1.4, .7, "b")
    s.tree(i + 2.1, j + .6, .75, "c")
    return a + w / 2, b + w / 2, h + 1.2


BEE = ["...ww.ww...", "..wwwwwww..", "...wwwww...", "..kyykyyk..", ".kkyykyyyyy", "kkkyykyyyky", ".kkyykyyyyy", "..kyykyyk.."]


def arcade(s, i, j):
    """Games: arcade hall, a pixel bee on the screen and a joystick on the roof."""
    s.flat(i, j, 3.0, 1.7, PAVE)
    a, b, w, d, h = i + .4, j + .35, 2.15, .95, 1.05
    s.box(a, b, w, d, h, "#7f6fb0", top="#9a8cc6")
    s.wl(a + .08, b + d, .1, 1.18, .84, "#1a2238")
    s.wl(a + .12, b + d, .13, 1.1, .78, "#5fbfe6" if not s.p["night"] else "#3f9fd0")
    px = .092
    col = {"w": "#ffffff", "k": "#33272a", "y": "#ffc93c"}
    for r, row in enumerate(BEE):
        for c, ch in enumerate(row):
            if ch != ".":
                s.wl(a + .165 + c * px, b + d, .19 + (7 - r) * .083, px + .003, .086, col[ch])
    s.wl(a + 1.42, b + d, 0, .5, .62, s.lit("#3b3260", "left"))
    s.wl(a + 1.47, b + d, .06, .18, .5, "#ffd37a" if s.p["night"] else s.p["glass"])
    s.wl(a + 1.69, b + d, .06, .18, .5, "#ffd37a" if s.p["night"] else s.p["glass"])
    s.wl(a + 1.36, b + d, .72, .62, .12, "#ffc861")
    for k in range(3):
        s.glass("r", a + w, b + d - .12 - k * .27, .3, .18, .45, .8)
    s.box(a + .6, b + .2, .95, .6, .16, "#3b4557", h, None, False)
    x, y = s.P(a + 1.0, b + .5, h + .16)
    s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="12" ry="6" fill="{s.lit("#252d3a","top")}"/>'
          f'<path d="M{x:.1f} {y:.1f}l5-31" stroke="{s.lit("#aab6bd","left")}" stroke-width="6" stroke-linecap="round"/>'
          f'<circle cx="{x+6:.1f}" cy="{y-37:.1f}" r="12" fill="{"#e2594c" if s.p["night"] else "#d8483c"}"/><circle cx="{x+2:.1f}" cy="{y-41:.1f}" r="3.6" fill="#fff" opacity=".55"/>')
    x, y = s.P(a + 1.38, b + .55, h + .16)
    s.raw(f'<ellipse cx="{x:.1f}" cy="{y-2:.1f}" rx="7" ry="4" fill="{s.lit("#ffc93c","top")}"/>')
    s.tree(i + 2.8, j + 1.35, .7, "b")
    return a + 1.05, b + .5, h + 1.05


# ------------------------------------------------------------------ the city

STOPS = [(3.15, 4.65), (6.9, 4.65), (6.6, 7.5), (2.5, 7.5), (2.3, 11.65), (6.6, 11.65)]
ROUTE = [(3.15, 4.65), (8.65, 4.65), (8.65, 7.5), (1.35, 7.5), (1.35, 11.65), (6.6, 11.65)]


def ground(s, i1, j1, river=True):
    dep, lip = 1.0, .13
    # cut faces of the block
    for side in "lr":
        def q(a, z):
            return (a, j1, z) if side == "l" else (i1, a, z)
        L = i1 if side == "l" else j1
        f = "left" if side == "l" else "right"
        rnd = random.Random(3 if side == "l" else 5)
        xs = [k * L / 14 for k in range(15)]
        s.poly([q(0, 0), q(L, 0)] + [q(x, -dep - (.16 if k % 2 else 0) * rnd.random() * (0 < k < 14)) for k, x in reversed(list(enumerate(xs)))], s.lit(ROCK, f))
        s.poly([q(0, 0), q(L, 0)] + [q(x, -.52 - .12 * rnd.random()) for x in reversed(xs)], s.lit(SOIL, f))
        s.poly([q(0, 0), q(L, 0), q(L, -lip), q(0, -lip)], s.lit("#7fae72", f))
    s.flat(0, 0, i1, j1, GRASS)


def water(s):
    r0, r1 = RIVER
    n = 24

    def edge(base, ph):
        return [(I * k / n, base + .09 * math.sin(k * .55 + ph)) for k in range(n + 1)]
    A, B = edge(r0, 0), edge(r1, 1.2)
    s.poly([(a, b, 0) for a, b in A] + [(a, b, 0) for a, b in reversed(B)], s.lit("#d9d3c0", "right"))
    s.poly([(a, b + .09, 0) for a, b in A] + [(a, b - .04, 0) for a, b in reversed(B)], s.lit(WATER, "flat"))
    hi = "#c9ecf5" if not s.p["night"] else "#5a86a8"
    for off, ph, op in ((.38, 0, .8), (.68, 20, .55), (1.0, 40, .7)):
        pts = [s.P(a, b + off) for a, b in A]
        s.raw(f'<path class="fl" d="{s.d(pts, False)}" fill="none" stroke="{hi}" stroke-width="2" stroke-dasharray="22 38" stroke-dashoffset="{ph}" stroke-linecap="round" opacity="{op}"/>')
    # waterfall over the cut face
    y0, y1 = A[-1][1] + .09, B[-1][1] - .04
    u = s.uid()
    c = s.lit(WATER, "flat")
    s.defs.append(f'<linearGradient id="{u}" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>')
    s.poly([(I, y1, 0), (I, y0, 0), (I, y0, -1.5), (I, y1, -1.5)], f"url(#{u})")
    for k in range(5):
        y = y0 + (y1 - y0) * (k + .5) / 5
        x, yy = s.P(I, y, -.02)
        s.raw(f'<path class="fl" d="M{x:.1f} {yy+46-k%2*8:.1f}V{yy:.1f}" stroke="{hi}" stroke-width="2.4" stroke-dasharray="14 16" stroke-linecap="round" opacity=".75"/>')


def road(s, i, j, w, d, dash=None):
    s.flat(i - .06, j - .06, w + .12, d + .12, PAVE)
    s.flat(i, j, w, d, ROAD)
    if dash:
        a, b = dash
        s.line([(*a, 0), (*b, 0)], "#ffffff" if not s.p["night"] else "#7f97a5", 1.8, ' stroke-dasharray="9 11" opacity=".8"')


def bridge(s, i, w, deck):
    a, b = RIVER[0] - .15, RIVER[1] + .15
    s.poly([(i - .1, a, -.0), (i + w + .55, a + .2, 0), (i + w + .55, b, 0), (i, b, 0)], "#0b1f2e", ' opacity=".16"')
    s.box(i - .07, a, w + .14, b - a, .14, SAND, 0, deck, False)
    for x in (i - .07, i + w + .01):
        s.box(x, a, .06, b - a, .1, WALL, .14, None, False)


def bus(s):
    """Small bus on the cross street, passing over the river."""
    a = s.P(4.82, .4)
    b = s.P(4.82, 14.4)
    c1, c2 = s.lit("#e2574c", "left"), s.lit("#e2574c", "right")
    t = s.lit("#f4efe6", "top")
    g = "#ffe6a3" if s.p["night"] else "#cfe4ea"

    def q(p):
        return "M" + "L".join(f"{(x-y)*TW:.1f} {(x+y)*TH-z*ZH:.1f}" for x, y, z in p) + "Z"
    w, d, h = .26, .78, .3
    body = (f'<path d="{q([(0,d,.04),(w,d,.04),(w,d,h),(0,d,h)])}" fill="{c1}"/><path d="{q([(w,d,.04),(w,0,.04),(w,0,h),(w,d,h)])}" fill="{c2}"/>'
            f'<path d="{q([(0,0,h),(w,0,h),(w,d,h),(0,d,h)])}" fill="{t}"/><path d="{q([(w,d-.05,.15),(w,.05,.15),(w,.05,.26),(w,d-.05,.26)])}" fill="{g}"/>'
            f'<path d="{q([(.03,d,.14),(w-.03,d,.14),(w-.03,d,.27),(.03,d,.27)])}" fill="{g}"/>')
    s.raw(f'<g class="mv" opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.04;.62;.66;1" dur="21s" repeatCount="indefinite"/>'
          f'<animateTransform attributeName="transform" type="translate" values="{a[0]:.1f} {a[1]:.1f};{b[0]:.1f} {b[1]:.1f};{b[0]:.1f} {b[1]:.1f}" keyTimes="0;.66;1" dur="21s" repeatCount="indefinite"/>{body}</g>')


def route(s):
    pts = [s.P(*p) for p in ROUTE]
    d = s.d(pts, False)
    s.raw(f'<path d="{d}" fill="none" stroke="{s.p["plate"]}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" opacity=".55"/>')
    s.raw(f'<path d="{d}" fill="none" stroke="{s.p["route"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray=".1 10.5"/>')
    for p in STOPS:
        x, y = s.P(*p)
        s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="11" ry="6" fill="{s.p["plate"]}" stroke="{s.p["route"]}" stroke-width="3"/>')
    s.raw(f'<g class="mv"><g><animateMotion dur="46s" repeatCount="indefinite" calcMode="linear" path="{d}"/>'
          f'<ellipse cy="2" rx="12" ry="6" fill="{s.p["walker"]}" opacity=".35"/><circle cy="-6" r="8.5" fill="{s.p["walker"]}" stroke="{s.p["walker_ring"]}" stroke-width="2.6"/></g></g>')


def sky(s):
    if s.p["night"]:
        for _ in range(26):
            x, y = s.rnd.uniform(10, 1230), s.rnd.uniform(8, 250)
            lim = 60 + abs(x - 745) * .5
            if y < lim - 30:
                s.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s.rnd.choice((1.2, 1.6, 2.2))}" fill="#cfe0ea" opacity="{s.rnd.uniform(.35,.85):.2f}"/>')
        s.raw('<path d="M210 60a44 44 0 1 0 42 62a36 36 0 1 1-42-62Z" fill="#ffe6a3"/>')
    else:
        c = s.p["sky"]
        s.raw(f'<circle cx="205" cy="100" r="40" fill="#ffd166"/>')
        for x, y, k in ((250, 128, 1), (1085, 92, .8)):
            s.raw(f'<g transform="translate({x} {y}) scale({k})"><path class="dr" d="M-62 0a20 20 0 0 1 8-38a34 34 0 0 1 62-10a26 26 0 0 1 40 18a16 16 0 0 1 6 30Z" fill="{c}"/></g>')


def hero(pal, labels=True):
    s = Scene(1248, 890, J * TW + 24, 206, pal, 11)
    sky(s)
    ground(s, I, J)
    road(s, 0, 4.3, 8.9, .7, ((0, 4.65), (8.4, 4.65)))
    road(s, 4.3, 0, .7, J, ((4.65, 0), (4.65, J)))
    road(s, 8.4, 4.3, .5, 3.4)
    road(s, 0, 11.3, 9.0, .7, ((0, 11.65), (9, 11.65)))
    s.flat(4.3, 4.3, .7, .7, ROAD)
    s.flat(4.3, 11.3, .7, .7, ROAD)
    s.flat(0, 7.28, 8.96, .46, PAVE)
    s.flat(4.3, 7.2, .7, .7, ROAD)
    water(s)
    bridge(s, 1.12, .46, "#cdb58a")
    bridge(s, 4.3, .7, ROAD)
    s.flat(1.12, 9.4, .46, 1.95, PAVE)
    route(s)
    for a, b in ((.9, 4.12), (5.2, 4.12), (7.9, 4.12), (4.12, 6.6), (5.2, 9.5), (4.12, 11.1), (7.7, 11.1), (.6, 12.15), (4.12, 13.3), (5.2, 14.2), (3.3, 7.86), (7.4, 7.86)):
        s.lamp(a, b)
    bus(s)

    pins = [castle(s, .05, .05), stadium(s, 5.15, .2)]
    T = s.tree
    for a, b in ((9.3, .5), (9.6, 1.1)):
        T(a, b, .8)
    pins.append(hall(s, .35, 5.12))
    pins.append(office(s, 5.2, 5.12))
    end = s.letters("VASYLYK", 9.62, 7.66, 1.06, .26, *LET(pal), gap=.15)
    T(9.4, end - .35, .85, "b")
    pins.append(clock(s, 1.75, 9.5))
    T(.35, 9.8, .9, "c"); T(.75, 10.6, .85, "b"); T(.3, 10.9, .7, "b")
    pins.append(arcade(s, 5.35, 9.5))
    # front rows
    for h in ((.25, 12.35, .8, .7, .42, "i", TILE), (1.5, 12.3, .7, .8, .42, "j", "#b9573f"), (2.75, 12.4, .95, .65, .4, "i", TILE),
              (5.45, 12.35, .8, .7, .42, "i", "#b9573f"), (6.75, 12.3, .72, .8, .42, "j", TILE)):
        s.house(*h)
    for a, b, k in ((1.25, 13.2, .7), (2.45, 13.0, .8), (3.95, 12.6, .8), (6.5, 13.0, .8), (7.8, 12.7, .75)):
        T(a, b, k)
    for h in ((.4, 13.8, .72, .8, .42, "j", SLATE), (1.7, 13.85, .95, .65, .42, "i", TILE), (3.1, 13.75, .7, .8, .4, "j", "#b9573f"),
              (5.4, 13.8, .72, .8, .42, "j", TILE), (6.7, 13.85, .9, .65, .42, "i", SLATE)):
        s.house(*h)
    for a, b, k in ((1.4, 14.6, .75), (2.95, 14.65, .7), (4.0, 14.5, .85), (6.4, 14.7, .7), (8.1, 14.0, .8), (8.3, 14.7, .7)):
        T(a, b, k)
    s.letters("ROMAN", 9.62, 14.82, 1.06, .26, *LET(pal), gap=.115)

    if labels:
        names = {0: (1, "Smart Tourism", "r"), 1: (2, "Safe Fitness", "r"), 3: (3, "Internship Manager", "l"), 2: (4, "nConnect", "r"),
                 4: (5, "Work Hours Tracker", "l"), 5: (6, "Games", "r")}
        for k in (0, 1, 2, 3, 4, 5):
            n, t, side = names[k]
            s.pin(*pins[k], n, t, side, lift=4)
    return s.svg("Roman Vasylyk: project city",
                 "Isometric city where every landmark is a project. 1 castle: Smart Tourism. 2 running track: Safe Fitness. "
                 "3 office: Internship Manager. 4 conference hall: nConnect. 5 clock tower: Work Hours Tracker. 6 arcade: Games. "
                 "Large letters at the edge spell Roman Vasylyk.")


def LET(pal):
    # face, side, top
    return ("#5dd5b3", "#1c5a50", "#a9f3de") if pal["night"] else ("#0e7c66", "#0a5044", "#3fb298")


TILES = [("smart-tourism", castle, 4.0, 4.0, 0, 0), ("safe-fitness", stadium, 3.5, 4.0, 0, 0), ("internship-manager", office, 3.5, 2.6, .15, .3),
         ("nconnect", hall, 3.9, 2.5, .15, .2), ("work-hours", clock, 2.8, 2.4, .1, .35), ("games", arcade, 3.4, 2.3, .15, .3)]


TOPS = (3.75, 1.45, 3.0, 1.25, 3.75, 2.15)  # height of each tile's tallest point


def tile(pal, k):
    """One landmark on its own small plot, scaled to a shared frame."""
    name, fn, w, d, a, b = TILES[k]
    W, H = 440, 340
    s = Scene(W, H, d * TW, 0, pal, 11)
    dep = .26
    y0 = min((a + b + 2.6) * TH - TOPS[k] * ZH, 0) - 6
    y1, x1 = (w + d) * TH + dep * ZH, (w + d) * TW
    f = max(x1 / (W - 16), (y1 - y0) / (H - 12))
    s.vb = f"{x1/2 - W*f/2:.1f} {y1 + 6*f - H*f:.1f} {W*f:.1f} {H*f:.1f}"
    for z, c in ((-dep, SOIL), (-.1, "#7fae72")):
        s.poly([(0, d, 0), (w, d, 0), (w, d, z), (0, d, z)], s.lit(c, "left"))
        s.poly([(w, d, 0), (w, 0, 0), (w, 0, z), (w, d, z)], s.lit(c, "right"))
    s.flat(0, 0, w, d, GRASS)
    fn(s, a, b)
    return name, s.svg(name.replace("-", " ").title(), "Isometric building for this project")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for tag, pal in (("light", DAY), ("dark", NIGHT)):
        (OUT / f"city-{tag}.svg").write_text(hero(pal))
        for k in range(6):
            n, x = tile(pal, k)
            (OUT / f"{n}-{tag}.svg").write_text(x)
    for f in sorted(OUT.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
