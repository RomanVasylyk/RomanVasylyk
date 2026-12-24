from city import *

I, J = 10, 17.9
RIVER = (7.9, 9.3)


def castle(s, i, j):
    for r, z in ((1.95, 0), (1.55, .3), (1.2, .6)):
        s.cyl(i + 2, j + 2, r, z, .3, "#8dbb7e", "#a4cd92")
    z = .9
    c = WALL
    s.box(i + 1.15, j + 1.15, 1.75, 1.75, .22, SAND, z, "#d8c79f", False)
    zz = z + .22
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
    cx, cy = i + 1.75, j + 2.0

    def oval(a, b, z=.02, n=18):
        pts = []
        for q, (mx, sg) in enumerate(((cx + a, -90), (cx - a, 90))):
            for t in range(n + 1):
                th = math.radians(sg + 180 * t / n)
                pts.append((mx + b * math.cos(th), cy + b * math.sin(th), z))
        return pts
    s.flat(i + .05, j + .25, 3.4, 3.5, PAVE)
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
    s.flat(i, j, 3.1, 2.0, PAVE)
    s.box(i + .35, j + .35, 1.0, .95, .95, SAND)
    s.windows(i + .35, j + .35, 1.0, .95, 0, .95, 3, 3, 3)
    a, b, w, d, h = i + 1.2, j + .45, 1.45, 1.05, 1.75
    s.box(a, b, w, d, h, "#dfe8ea", top="#c4d0d4")
    s.windows(a, b, w, d, .3, h - .3, 5, 4, 5, m=.1, fw=.62, fh=.6)
    s.wl(a + .55, b + d, 0, .36, .3, s.lit("#3c6e63", "left"))
    s.box(a + .1, b + .1, w - .2, d - .2, .07, "#b5c2c6", h, None, False)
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
    s.flat(i, j, 3.6, 2.1, PAVE)
    a, b, w, d, h = i + .5, j + .35, 2.55, 1.2, .62
    s.box(a, b, w, d, h, WALL)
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


COIN, STEEL, BELT, SAFETY, INK, MARKER = "#f0b429", "#c3ced3", "#2f7d68", "#ef8637", "#2b3a42", "#cbf03c"


def coin(s, x, y, mark=True, extra=""):
    top, side, ink = ("#e8b13a", "#a8741c", "#8f6114") if s.p["night"] else (COIN, "#c98a16", "#b87a10")
    ring = f'<ellipse cy="-3.4" rx="5.4" ry="2.7" fill="none" stroke="{ink}" stroke-width="1.3"{extra}/>' if mark else ""
    return (f'<g transform="translate({x:.1f} {y:.1f})"><path d="M-8.8-3.4V0A8.8 4.4 0 0 0 8.8 0V-3.4Z" fill="{side}"/>'
            f'<ellipse cy="-3.4" rx="8.8" ry="4.4" fill="{top}"/>{ring}</g>')


def tray(s, i, j, z, full=True):
    s.box(i, j, .56, .56, .15, "#d9a066", z, "#a87443", z == 0)
    for k, (a, b) in enumerate(((.16, .16), (.4, .16), (.16, .4), (.4, .4))):
        if full or k < 3:
            s.raw(coin(s, *s.P(i + a, j + b, z + .15)))


def frames(name, steps):
    return f"@keyframes {name}{{" + "".join(f"{p:g}%{{{v}}}" for p, v in steps) + "}"


def machine(s, i, j):
    n = s.p["night"]
    s.flat(i, j, 6.1, 1.9, PAVE)
    s.raw(f'<path d="{s.d([s.P(i + p, j + q) for p, q in ((.08, .1), (6.02, .1), (6.02, 1.8), (.08, 1.8))])}" fill="none" stroke="{s.lit("#f2b632", "flat")}" stroke-width="2.4" stroke-dasharray="12 7"/>')
    m, z = j + .83, .36
    s.box(i + .62, j + .45, 5.26, .76, z, STEEL, top="#dbe3e6")
    for k in range(6):
        s.wl(i + .7 + k * .87, j + 1.21, .07, .75, .21, s.lit("#98a9b2", "left"))

    s.box(i + .1, j + .4, .47, .7, 1.12, "#4d5d68")
    s.wl(i + .15, j + 1.1, .5, .37, .5, "#0f1d27")
    for k, (u, w, c) in enumerate(((0, .2, "#5dd5b3"), (.05, .22, "#eef4f2"), (.05, .15, "#ffc861"), (.1, .16, "#eef4f2"), (0, .1, "#5dd5b3"))):
        s.wl(i + .19 + u, j + 1.1, .91 - k * .085, w, .035, c)
    x, y = s.P(i + .33, j + .75, 1.12)
    s.raw(f'<path d="M{x:.1f} {y:.1f}v-7" stroke="{s.lit("#7b8b94", "left")}" stroke-width="3"/>')
    for k, c in enumerate(("#43c78a", "#f2b632", "#e2574c")):
        s.raw(f'<rect x="{x - 4:.1f}" y="{y - 14 - k * 8:.1f}" width="8" height="7.4" rx="1.6" fill="{mul(c, .5) if n and k else c}"/>')

    def belt(a, w):
        s.box(i + a, m - .2, w, .4, .07, "#71828c", z, BELT, False)
        s.line([(i + a + .04, m, z + .07), (i + a + w - .04, m, z + .07)], "#7cc7ad" if not n else "#3f8f7c", 2.2, ' class="fl" style="animation-duration:2s" stroke-dasharray="3 12" stroke-linecap="round"')

    x, y = s.P(i + 1.0, m, z)
    s.cyl(i + 1.0, m, .21, z, .05, "#8595a0")
    for k in range(9):
        s.raw(coin(s, x, y - 3 - k * 4.7, False))
    g = "#ffffff" if not n else "#a9c4e4"
    s.raw(f'<path d="M{x - 11.5:.1f} {y - 58:.1f}V{y - 2:.1f}A11.5 5.8 0 0 0 {x + 11.5:.1f} {y - 2:.1f}V{y - 58:.1f}A11.5 5.8 0 0 1 {x - 11.5:.1f} {y - 58:.1f}Z" fill="{g}" opacity=".3"/>'
          f'<path d="M{x - 11.5:.1f} {y - 58:.1f}V{y - 2:.1f}A11.5 5.8 0 0 0 {x + 11.5:.1f} {y - 2:.1f}V{y - 58:.1f}" fill="none" stroke="{s.lit("#9fb2bd", "left")}" stroke-width="1.6"/>'
          f'<ellipse cx="{x:.1f}" cy="{y - 58:.1f}" rx="11.5" ry="5.8" fill="{g}" fill-opacity=".35" stroke="{s.lit("#9fb2bd", "left")}" stroke-width="1.6"/>'
          f'<path d="M{x - 7:.1f} {y - 50:.1f}V{y - 6:.1f}" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" opacity="{.35 if n else .8}"/>')
    belt(1.3, 1.4)

    p, q, r = i + 3.1, m - .2, .633
    pick, put = 161.6, 18.4

    def tip(t, zz=z + .09):
        return s.P(p + r * math.cos(math.radians(t)), q + r * math.sin(math.radians(t)), zz)
    s.cyl(p, q, .15, z, .38, "#5b6b75")
    s.box(i + 3.53, j + .2, .36, .26, 1.1, "#5b6b75", z, None, False)
    s.cyl(i + 3.7, m, .2, z, .08, "#8595a0")
    belt(4.0, 1.1)
    for a in (4.62, 5.72):
        s.box(i + a, j + .3, .1, .1, .86, "#8595a0", z, None, False)
    s.box(i + 4.54, j + .28, 1.36, .14, .13, STEEL, z + .86, None, False)
    tray(s, i + 5.2, j + .55, z, False)

    o = s.P(i + 1.24, m, z + .07)

    def at(pt):
        return f"transform:translate({pt[0] - o[0]:.1f}px,{pt[1] - o[1]:.1f}px)"
    drop = s.P(i + 5.6, j + .95, z + .15)
    end = s.P(i + 4.9, m, z + .07)
    dx, dy = .7 * TW, .7 * TH
    over = (end[0] + dx, end[1] + dy - 14)
    box = f"transform:translate({dx:.1f}px,{dy:.1f}px)"
    way = [(0, o), (30, s.P(i + 2.5, m, z + .07)), (35, tip(pick))]
    way += [(35 + 12.5 * k / 6, tip(pick + (put - pick) * k / 6)) for k in range(1, 7)]
    way += [(62.5, tip(put)), (66, s.P(i + 4.12, m, z + .07)), (87.5, end), (89.5, end), (91.5, (end[0], end[1] - 14)), (96.5, over), (98.5, drop), (100, drop)]
    arc = [(22 - 18 * k / 6, pick + (put - pick) * k / 6) for k in range(6, -1, -1)] + [(70 + 25 * k / 6, pick + (put - pick) * k / 6) for k in range(7)]
    t0 = tip(pick)

    def swing(t):
        a = tip(t)
        return f"transform:translate({a[0] - t0[0]:.1f}px,{a[1] - t0[1]:.1f}px)"
    s.css.append(
        frames("co", [(a, at(b)) for a, b in way]) + frames("cv", [(0, "opacity:0"), (2, "opacity:1"), (98.5, "opacity:1"), (100, "opacity:0")])
        + frames("cm", [(0, "opacity:0"), (57, "opacity:0"), (58, "opacity:1"), (100, "opacity:1")])
        + frames("ar", [(0, f"transform:rotate({put}deg)"), (4, f"transform:rotate({put}deg)"), (22, f"transform:rotate({pick}deg)"), (70, f"transform:rotate({pick}deg)"), (95, f"transform:rotate({put}deg)"), (100, f"transform:rotate({put}deg)")])
        + frames("cu", [(0, swing(put))] + [(a, swing(t)) for a, t in arc] + [(100, swing(put))])
        + frames("ra", [(0, "transform:translateY(0)"), (11, "transform:translateY(0)"), (15, "transform:translateY(19px)"), (18, "transform:translateY(19px)"), (26, "transform:translateY(0)"), (100, "transform:translateY(0)")])
        + frames("ca", [(0, box), (4, box), (30, "transform:translate(0,0)"), (83, "transform:translate(0,0)"), (93, box), (100, box)])
        + frames("ax", [(0, "transform:translateY(-14px)"), (70, "transform:translateY(-14px)"), (75, "transform:translateY(0)"), (79, "transform:translateY(0)"), (83, "transform:translateY(-14px)"), (93, "transform:translateY(-14px)"), (97, "transform:translateY(-3px)"), (100, "transform:translateY(-14px)")])
        + frames("le", [(0, "opacity:.2"), (59, "opacity:.2"), (60, "opacity:1"), (72, "opacity:1"), (73, "opacity:.2"), (100, "opacity:.2")])
        + f".co{{animation:co 10s linear infinite,cv 10s linear infinite;{at(s.P(i + 2.0, m, z + .07))}}}.cb{{animation-delay:-5s;{at(s.P(i + 4.55, m, z + .07))}}}.cm{{animation:cm 10s linear infinite}}.cb .cm{{animation-delay:-5s}}"
        f".ar{{animation:ar 5s linear infinite;transform:rotate({pick}deg)}}.cu{{animation:cu 5s linear infinite}}.ra{{animation:ra 5s ease-in-out infinite}}"
        ".ca{animation:ca 5s ease-in-out infinite}.ax{animation:ax 5s ease-in-out infinite}.le{animation:le 5s linear infinite}"
        "@media (prefers-reduced-motion:reduce){.co,.cm,.ar,.cu,.ra,.ca,.ax,.le{animation:none}}")
    for c in ("co", "co cb"):
        s.raw(f'<g transform="translate({o[0]:.1f} {o[1]:.1f})"><g class="{c}">{coin(s, 0, 0, True, " class=" + chr(34) + "cm" + chr(34))}</g></g>')

    x, y = s.P(i + 2.55, j + 1.12, z)
    s.raw(f'<path d="M{x:.1f} {y:.1f}v-11" stroke="{s.lit("#5b6b75", "left")}" stroke-width="4"/><circle cx="{x:.1f}" cy="{y - 13:.1f}" r="7" fill="#43e0a0" class="le" opacity=".2"/><circle cx="{x:.1f}" cy="{y - 13:.1f}" r="3" fill="#43c78a"/>')

    x, y = t0[0], s.P(p, q, z + .4)[1] + (t0[1] - s.P(p, q, z + .09)[1])
    s.raw(f'<g class="cu"><path d="M{x:.1f} {y:.1f}V{t0[1] - 8:.1f}" stroke="{s.lit("#46545e", "left")}" stroke-width="4"/><ellipse cx="{x:.1f}" cy="{t0[1] - 7:.1f}" rx="5.4" ry="2.7" fill="{s.lit("#2c363d", "top")}"/></g>')
    for zz, c in ((z + .38, "right"), (z + .45, "top")):
        x, y = s.P(p, q, zz)
        s.raw(f'<g transform="matrix({TW} {TH} {-TW} {TH} {x:.1f} {y:.1f})"><g class="ar"><path d="M0 0H{r}" stroke="{s.lit(SAFETY, c)}" stroke-width=".2" stroke-linecap="round"/></g></g>')
    x, y = s.P(p, q, z + .45)
    s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="2.5" fill="{s.lit("#46545e", "top")}"/>')

    x, y = s.P(i + 3.7, m, z + .53)
    s.raw(f'<g class="ra"><path d="M{x:.1f} {y:.1f}v-30" stroke="{s.lit("#dfe6e9", "left")}" stroke-width="5"/>'
          f'<path d="M{x - 8:.1f} {y - 6:.1f}V{y + 2:.1f}A8 4 0 0 0 {x + 8:.1f} {y + 2:.1f}V{y - 6:.1f}Z" fill="{s.lit("#46545e", "left")}"/><ellipse cx="{x:.1f}" cy="{y - 6:.1f}" rx="8" ry="4" fill="{s.lit("#6b7b86", "top")}"/></g>')
    s.box(i + 3.47, j + .2, .47, .84, .28, SAFETY, z + .9, None, False)
    s.wl(i + 3.55, j + 1.04, z + 1.02, .31, .05, s.lit("#ffffff", "left"))

    x, y = s.P(i + 4.9, m, z + .07)
    top = s.P(i + 4.9, m, z + 1.0)[1]
    s.raw(f'<g class="ca"><g class="ax"><path d="M{x:.1f} {y - 9:.1f}V{top - 16:.1f}" stroke="{s.lit("#dfe6e9", "left")}" stroke-width="4.4"/><ellipse cx="{x:.1f}" cy="{y - 8:.1f}" rx="5.4" ry="2.7" fill="{s.lit("#2c363d", "top")}"/></g>')
    s.box(i + 4.78, j + .28, .24, .68, .16, SAFETY, z + .99, None, False)
    s.raw("</g>")
    tray(s, i + 4.62, j + 1.28, 0)
    tray(s, i + 5.32, j + 1.28, 0)
    return i + .33, j + .75, 1.68


def shop(s, i, j):
    n = s.p["night"]
    s.flat(i, j, 3.0, 2.5, PAVE)
    a, b, w, d, h = i + .3, j + .2, 2.4, 1.15, .95
    f = b + d
    s.box(a, b, w, d, h, "#f2b84b")
    s.box(a - .05, b - .05, w + .1, d + .1, .1, "#ffffff", h, None, False)
    s.flat(a + .04, b + .04, w - .08, d - .08, "#d9d3c4", h + .1, "top")
    s.glass("l", a + 1.62, f, .16, .6, .42, 1)
    s.glass("l", a + 1.28, f, 0, .26, .58, 1)
    for k in range(3):
        s.wl(a + 1.62 + k * .2, f, .16, .015, .42, s.lit("#8a7a55", "left"))
    s.wl(a + 1.62, f, .33, .6, .02, s.lit("#8a7a55", "left"))
    for k in (0, 1):
        s.glass("r", a + w, f - .5 - k * .32, .34, .2, .3, .9)
    s.wr(a + w, f - .14, .24, .24, .46, s.lit("#d8483c", "right") if not n else "#a8443c")
    s.sign(a + w + .005, f - .26, .36, "right", "%", .27, "#ffffff", "middle")

    s.poly([(a + 1.2, f, .72), (a + 2.3, f, .72), (a + 2.3, f + .3, .56), (a + 1.2, f + .3, .56)], "#0b1f2e", ' opacity=".12" transform="translate(0 9)"')
    for k in range(8):
        u, c = 1.1 / 8, ("#0e7c66", "#ffffff")[k % 2]
        q = a + 1.2 + k * u
        s.poly([(q, f, .74), (q + u, f, .74), (q + u, f + .3, .6), (q, f + .3, .6)], s.lit(c, "top"))
        s.poly([(q, f + .3, .6), (q + u, f + .3, .6), (q + u, f + .3, .52), (q + u / 2, f + .3, .49), (q, f + .3, .52)], s.lit(c, "left"))
    for k, c in enumerate(("#e8743b", "#6fae4a")):
        q = a + 1.66 + k * .36
        s.box(q, f + .16, .3, .24, .14, "#b98b62")
        for r in range(6):
            x, y = s.P(q + .07 + r % 3 * .08, f + .21 + r // 3 * .11, .16)
            s.raw(f'<circle cx="{x:.1f}" cy="{y - 1.5:.1f}" r="3.3" fill="{s.lit(c, "top")}"/>')

    r0, rw = a + .14, .98
    s.box(r0 - .09, b + .22, rw + .18, .5, .24, INK, h + .1, None, False)
    paper = ("#fdfaf1", "#f1ecdd", "#c3c4bb") if not n else ("#efeadb", "#d9d5c8", "#7f8798")
    z0, R, cj = h + .34, .3, b + .78
    pts = [(cj - R, z0), (cj - R, z0 + .2)] + [(cj - R * math.cos(math.pi * k / 12), z0 + .2 + R * math.sin(math.pi * k / 12)) for k in range(1, 13)]
    front = f + .08
    pts += [(cj + R + (front - cj - R) * .6, z0 - .05), (front, z0 - .3), (front, .14), (front + .05, .05), (front + .16, .015), (f + 1.08, .015)]
    s.poly([(r0, front, .01), (r0 + rw, front, .01), (r0 + rw + .12, front + .1, .01), (r0 + rw + .12, f + 1.1, .01), (r0 + .1, f + 1.1, .01)], "#0b1f2e", f' opacity="{.3 if n else .12}"')
    for (y0, a0), (y1, a1) in zip(pts, pts[1:]):
        ln = math.hypot(y1 - y0, a1 - a0) or 1
        up, fw = (y1 - y0) / ln, -(a1 - a0) / ln
        c = mix(paper[1], paper[0], max(0, up)) if fw > -.35 or up > .4 else paper[2]
        s.poly([(r0, y0, a0), (r0 + rw, y0, a0), (r0 + rw, y1, a1), (r0, y1, a1)], c, f' stroke="{c}" stroke-width=".7"')
    edge = "#cdc8b6" if not n else "#8f93a0"
    for q in (r0, r0 + rw):
        s.line([(q, y, zz) for y, zz in (pts if q > r0 else pts[4:])], edge, 1.1, ' stroke-linejoin="round" stroke-linecap="round"')
    s.line([(r0, *pts[4]), (r0 + rw, *pts[4])], edge, 1.1, ' stroke-linecap="round"')
    e = f + 1.08
    s.poly([(r0, e - .01, .015)] + [(r0 + rw * k / 16, e + (.08 if k % 2 else 0), .015) for k in range(17)] + [(r0 + rw, e - .01, .015)], paper[0])

    ink = INK if not n else "#22303a"
    soft = mix(ink, paper[1], .45)
    s.wl(r0 + .2, front, z0 - .42, rw - .4, .09, ink)
    for k, (u, v) in enumerate(((.42, .17), (.3, .14), (.5, .17), (.36, .2))):
        zz = z0 - .58 - k * .1
        s.wl(r0 + .1, front, zz, u, .04, soft)
        s.wl(r0 + rw - .1 - v, front, zz, v, .04, soft)
    s.wl(r0 + .05, front, .2, rw - .1, .17, MARKER)
    s.wl(r0 + .11, front, .25, .3, .07, ink)
    s.wl(r0 + rw - .37, front, .25, .26, .07, ink)
    m, q0, q1 = .062, r0 + (rw - .62) / 2, front + .27

    def tile_at(u, v, k, c):
        s.poly([(q0 + u, q1 + v, .015), (q0 + u + k, q1 + v, .015), (q0 + u + k, q1 + v + k, .015), (q0 + u, q1 + v + k, .015)], c)
    dots = random.Random(5)
    for r in range(10):
        for c in range(10):
            if not ((r < 4 or r > 5) and c < 4 or r < 4 and c > 5) and dots.random() < .56:
                tile_at(c * m, r * m, m * 1.05, ink)
    for u, v in ((0, 0), (.4, 0), (0, .4)):
        tile_at(u, v, .22, ink)
        tile_at(u + .042, v + .042, .136, paper[0])
        tile_at(u + .075, v + .075, .07, ink)
    g = s.p["pin"]
    o, u, v = .06, .62, .16
    for x0, y0, dx, dy in ((q0 - o, q1 - o, 1, 1), (q0 + u + o, q1 - o, -1, 1), (q0 - o, q1 + u + o, 1, -1), (q0 + u + o, q1 + u + o, -1, -1)):
        s.line([(x0 + dx * v, y0, .015), (x0, y0, .015), (x0, y0 + dy * v, .015)], g, 2.6, ' stroke-linecap="round" stroke-linejoin="round"')
    x0, y0 = s.P(q0 - .1, q1, .015)
    x1, y1 = s.P(q0 + u + .1, q1, .015)
    s.raw(f'<path class="sc" d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{g}" stroke-width="3" stroke-linecap="round"/>')
    s.css.append(frames("sc", [(0, "transform:translate(0,0)"), (45, f"transform:translate({-u * TW:.1f}px,{u * TH:.1f}px)"), (55, f"transform:translate({-u * TW:.1f}px,{u * TH:.1f}px)"), (100, "transform:translate(0,0)")])
                 + f".sc{{transform:translate({-u * TW / 2:.1f}px,{u * TH / 2:.1f}px);animation:sc 4s ease-in-out infinite}}@media (prefers-reduced-motion:reduce){{.sc{{animation:none}}}}")
    s.tree(i + .14, j + 2.2, .6, "b")
    s.tree(i + 2.8, j + 2.2, .7, "b")
    return r0 + rw / 2, cj, z0 + .5


def heat(s, x, y, rx, ry):
    if not any('id="heat"' in d for d in s.defs):
        s.defs.append('<radialGradient id="heat"><stop offset="0" stop-color="#fff1c1"/><stop offset=".28" stop-color="#ffb547"/><stop offset=".58" stop-color="#ff6a3d"/>'
                      '<stop offset=".82" stop-color="#c63aa0"/><stop offset="1" stop-color="#c63aa0" stop-opacity="0"/></radialGradient>')
    s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="url(#heat)"/>')


def meal(s, i, j):
    n = s.p["night"]
    s.flat(i, j, 3.28, 2.35, PAVE)
    cx, cy, a, w, h, t = i + 1.14, j + 1.08, i + 2.24, 1.0, 2.15, .13
    f = j + 2.08
    mat = (i + .06, j + .1, 2.1, 1.96)
    s.box(*mat, .07, "#d9694f", 0, "#e2785c")
    x, y = s.P(cx, cy, .15)

    def lit(c):
        return s.lit(c, "top") if not n else mix(c, s.lit(c, "top"), .32)
    k = s.lit("#f4efe6", "top")
    s.raw(f'<g transform="{s.plane(i + .17, j + .6, .07, "flat")}" fill="none" stroke="{k}" stroke-linecap="round"><path d="M0 .3V1.02" stroke-width=".07"/>'
          f'<path d="M-.075 0V.18Q-.075 .3 0 .3Q.075 .3 .075 .18V0M0 0V.3" stroke-width=".035"/></g>')
    s.cyl(cx, cy, .9, .07, .08, "#ffffff")
    s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="47" ry="23.5" fill="{s.lit("#e6ecee", "flat")}"/>')
    s.raw(f'<path d="M{x - 45:.1f} {y - 1:.1f}c-1-10 10-16 22-15c9 0 12 4 19 4c8 1 9 9 3 13c-7 5-15 2-23 6c-9 4-20 0-21-8Z" fill="{lit("#ffffff")}" stroke="{lit("#d9dedb")}" stroke-width="1"/>'
          f'<ellipse cx="{x - 24:.1f}" cy="{y - 4:.1f}" rx="10" ry="6.6" fill="{lit("#f5a623")}"/><ellipse cx="{x - 27:.1f}" cy="{y - 6.4:.1f}" rx="3.4" ry="1.7" fill="#ffffff" opacity=".6"/>')
    s.raw(f'<path d="M{x - 12:.1f} {y + 14:.1f}q14-13 36-8" stroke="{lit("#f08a6c")}" stroke-width="12" stroke-linecap="round" fill="none"/>'
          f'<path d="M{x - 6:.1f} {y + 7:.1f}q5 2 8 5M{x + 3:.1f} {y + 3.5:.1f}q5 2 8 5M{x + 12:.1f} {y + 1.6:.1f}q5 2 8 5" stroke="{lit("#ffd2bf")}" stroke-width="1.9" stroke-linecap="round" fill="none"/>')
    for u, v in ((11, -13), (22, -9), (17, -18)):
        s.raw(f'<path d="M{x + u:.1f} {y + v + 9:.1f}v-6" stroke="{lit("#a9c77b")}" stroke-width="4"/><circle cx="{x + u:.1f}" cy="{y + v:.1f}" r="6.8" fill="{lit("#4f9a4a")}"/><circle cx="{x + u - 2:.1f}" cy="{y + v - 2:.1f}" r="3.7" fill="{lit("#74ba62")}"/>')
    for u, v in ((35, 4), (37, -5), (27, 10)):
        s.raw(f'<circle cx="{x + u:.1f}" cy="{y + v:.1f}" r="4.8" fill="{lit("#d8483c")}"/><circle cx="{x + u - 1.5:.1f}" cy="{y + v - 1.7:.1f}" r="1.4" fill="#fff" opacity=".6"/>')

    s.shadow(a, f - t, w, t, h * .5)
    r = .13
    for k in range(9):
        c = s.lit("#4a4468", "right") if k < 8 else "#14102a"
        s.raw(f'<g transform="{s.plane(a, f - t * (8 - k) / 8, h, "left")}"><rect width="{w}" height="{h}" rx="{r}" fill="{c}"/></g>')
    u, m = s.uid(), .065
    s.defs.append(f'<clipPath id="{u}"><path transform="{s.plane(a, f, h, "left")}" d="M{m + .08} {m}H{w - m - .08:.3f}Q{w - m:.3f} {m} {w - m:.3f} {m + .08}V{h - m - .08:.3f}Q{w - m:.3f} {h - m:.3f} {w - m - .08:.3f} {h - m:.3f}H{m + .08}Q{m} {h - m:.3f} {m} {h - m - .08:.3f}V{m + .08}Q{m} {m} {m + .08} {m}Z"/></clipPath>')
    s.raw(f'<g clip-path="url(#{u})">')
    s.poly([(a, f, 0), (a + w, f, 0), (a + w, f, h), (a, f, h)], "#231f66")
    s.poly([(mat[0], mat[1], .07), (mat[0] + mat[2], mat[1], .07), (mat[0] + mat[2], mat[1] + mat[3], .07), (mat[0], mat[1] + mat[3], .07)], "#3b2f95")
    s.raw(f'<ellipse cx="{x:.1f}" cy="{y + 4:.1f}" rx="61" ry="30.5" fill="#5034b0"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="61" ry="30.5" fill="#6a3fd4"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="47" ry="23.5" fill="#7d43d0"/>')
    heat(s, x - 21, y - 2, 28, 16)
    heat(s, x + 8, y + 7, 32, 16)
    heat(s, x + 17, y - 12, 18, 14)
    heat(s, x + 35, y + 2, 11, 12)
    s.poly([(a, f, 0), (a + w, f, 0), (a + w, f, .62), (a, f, .62)], "#14102a")
    s.raw("</g>")
    c = "#fff1c1"
    for u, v, dx, dy in ((.18, .2, 1, 1), (w - .18, .2, -1, 1), (.18, h - .74, 1, -1), (w - .18, h - .74, -1, -1)):
        s.line([(a + u + dx * .17, f, h - v), (a + u, f, h - v), (a + u, f, h - v - dy * .17)], c, 2.4, ' stroke-linecap="round" stroke-linejoin="round"')
    s.sign(a + .14, f, .32, "left", "620", .28, c)
    s.sign(a + .62, f, .32, "left", "kcal", .145, "#ffb547", "start", "semibold")
    q = a + .14
    for v, c in ((.26, "#ffb547"), (.18, "#ff6a3d"), (.22, "#c63aa0")):
        s.wl(q, f, .18, v, .05, c)
        q += v + .03
    return a + w / 2, f - t / 2, h + .02


STOPS = [(3.15, 4.65), (7.75, 4.65), (6.6, 7.5), (2.5, 7.5), (1.35, 10.55), (.42, 15.15), (1.72, 15.15), (6.6, 15.15), (6.9, 11.65)]
ROUTE = [(3.15, 4.65), (8.65, 4.65), (8.65, 7.5), (1.35, 7.5), (1.35, 11.65), (.35, 11.65), (.35, 15.15), (8.65, 15.15), (8.65, 11.65), (6.9, 11.65)]


def ground(s, i1, j1, river=True):
    dep, lip = 1.0, .13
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
    s.raw(f'<g class="mv"><g><animateMotion dur="70s" repeatCount="indefinite" calcMode="linear" path="{d}"/>'
          f'<ellipse cy="2" rx="12" ry="6" fill="{s.p["walker"]}" opacity=".35"/><circle cy="-6" r="8.5" fill="{s.p["walker"]}" stroke="{s.p["walker_ring"]}" stroke-width="2.6"/></g></g>')


def sky(s):
    if s.p["night"]:
        for _ in range(26):
            x, y = s.rnd.uniform(10, s.w - 18), s.rnd.uniform(8, 250)
            lim = 60 + abs(x - s.ox - 1) * .5
            if y < lim - 30:
                s.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s.rnd.choice((1.2, 1.6, 2.2))}" fill="#cfe0ea" opacity="{s.rnd.uniform(.35,.85):.2f}"/>')
        s.raw('<path d="M210 60a44 44 0 1 0 42 62a36 36 0 1 1-42-62Z" fill="#ffe6a3"/>')
    else:
        c = s.p["sky"]
        s.raw(f'<circle cx="205" cy="100" r="40" fill="#ffd166"/>')
        for x, y, k in ((250, 128, 1), (1265, 128, .8)):
            s.raw(f'<g transform="translate({x} {y}) scale({k})"><path class="dr" d="M-62 0a20 20 0 0 1 8-38a34 34 0 0 1 62-10a26 26 0 0 1 40 18a16 16 0 0 1 6 30Z" fill="{c}"/></g>')


def hero(pal, labels=True):
    s = Scene(1387, 960, J * TW + 24, 206, pal, 11)
    sky(s)
    ground(s, I, J)
    road(s, 0, 4.3, 8.9, .7, ((0, 4.65), (8.4, 4.65)))
    road(s, 4.3, 0, .7, 15.4, ((4.65, 0), (4.65, 14.8)))
    road(s, 8.4, 4.3, .5, 3.4)
    road(s, .1, 11.4, .5, 3.6)
    road(s, 8.4, 11.4, .5, 3.6)
    road(s, 0, 11.3, 9.0, .7, ((0, 11.65), (9, 11.65)))
    road(s, 0, 14.8, 9.0, .7, ((0, 15.15), (9, 15.15)))
    for a, b, w, d in ((4.3, 4.3, .7, .7), (4.3, 11.3, .7, .8), (4.3, 14.7, .7, .7), (.1, 11.9, .5, .2), (.1, 14.7, .5, .2), (8.4, 11.9, .5, .2), (8.4, 14.7, .5, .2)):
        s.flat(a, b, w, d, ROAD)
    s.flat(0, 7.28, 8.96, .46, PAVE)
    s.flat(4.3, 7.2, .7, .7, ROAD)
    water(s)
    bridge(s, 1.12, .46, "#cdb58a")
    bridge(s, 4.3, .7, ROAD)
    s.flat(1.12, 9.4, .46, 1.95, PAVE)
    route(s)
    for a, b in ((.9, 4.12), (5.2, 4.12), (7.9, 4.12), (4.12, 6.6), (5.2, 9.5), (4.12, 11.1), (7.7, 11.1), (.8, 12.15), (.78, 14.58), (6.45, 15.72), (8.2, 12.2), (3.3, 7.86), (7.4, 7.86)):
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
    T(.3, 11.0, .6, "b"); T(.68, 11.02, .65, "b"); T(.4, 9.55, .8, "c")
    pins.append(arcade(s, 5.45, 9.5))
    for a, b, k in ((.95, 12.7, .75), (1.0, 13.7, .65)):
        T(a, b, k)
    pins.append(shop(s, 1.18, 12.2))
    pins.append(meal(s, 5.08, 12.32))
    s.letters("ROMAN", 9.62, 14.82, 1.06, .26, *LET(pal), gap=.115)
    pins.append(machine(s, .12, 15.93))
    for h in ((6.8, 15.95, .8, .7, .42, "i", TILE), (8.05, 15.9, .72, .8, .42, "j", "#b9573f"), (8.98, 16.0, .72, .68, .42, "i", SLATE),
              (7.35, 16.95, .72, .72, .42, "j", SLATE), (8.5, 17.0, .9, .65, .42, "i", TILE)):
        s.house(*h)
    for a, b, k in ((7.85, 16.85, .65), (6.75, 17.3, .75), (8.2, 17.6, .6), (9.7, 17.0, .7), (9.75, 17.65, .6), (9.75, 15.5, .75)):
        T(a, b, k)

    if labels:
        order = [(0, "Smart Tourism", "r"), (1, "Safe Fitness", "r"), (3, "Internship Manager", "l"), (2, "nConnect", "r"), (4, "Work Hours Tracker", "l"),
                 (8, "Coin machine", "r"), (6, "Chek", "r"), (7, "CalAI", "l"), (5, "Games", "r")]
        for n, (k, name, side) in enumerate(order, 1):
            s.pin(*pins[k], n, name, side, lift=4)
    return s.svg("Roman Vasylyk: project city",
                 "Isometric city where every landmark is a project. 1 castle: Smart Tourism. 2 running track: Safe Fitness. "
                 "3 office: Internship Manager. 4 conference hall: nConnect. 5 clock tower: Work Hours Tracker. "
                 "6 production line: coin machine at Mühlbauer. 7 shop with a long receipt: Chek. 8 plate seen through a phone: CalAI. 9 arcade: Games. "
                 "Large letters at the edge spell Roman Vasylyk.")


def LET(pal):
    return ("#5dd5b3", "#1c5a50", "#a9f3de") if pal["night"] else ("#0e7c66", "#0a5044", "#3fb298")


TILES = [("smart-tourism", castle, 4.0, 4.0, 0, 0), ("safe-fitness", stadium, 3.5, 4.0, 0, 0), ("internship-manager", office, 3.5, 2.6, .15, .3),
         ("nconnect", hall, 3.9, 2.5, .15, .2), ("work-hours", clock, 2.8, 2.4, .1, .35), ("coin-machine", machine, 6.5, 2.4, .2, .25),
         ("chek", shop, 3.4, 3.0, .2, .2), ("calai", meal, 3.6, 2.75, .15, .2), ("games", arcade, 3.4, 2.3, .15, .3)]


TOPS = (3.75, 1.45, 3.0, 1.25, 3.75, 2.7, 2.4, 1.3, 2.15)


def tile(pal, k):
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
        (OUT / f"city-{tag}.svg").write_text(hero(pal), encoding="utf-8")
        for k in range(len(TILES)):
            n, x = tile(pal, k)
            (OUT / f"{n}-{tag}.svg").write_text(x, encoding="utf-8")
    for f in sorted(OUT.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
