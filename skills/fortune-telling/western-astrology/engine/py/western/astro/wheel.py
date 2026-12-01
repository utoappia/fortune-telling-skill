# Chart wheel renderer: builds a standalone SVG from already-computed positions.  Port of ts/src/astro/wheel.ts
# (mirrored line for line by c/src/wheel.c); all three engines must emit byte-identical SVG, so:
#  - every number in the SVG goes through fx() (integer hundredths, floor(x*100+0.5), manual decimal point);
#  - longitudes are quantised to 1e-6 degree (q6) before any use, so all engines start from identical doubles;
#  - collision avoidance uses only + - * / and comparisons; sorting is an explicit insertion sort with unique keys;
#  - trigonometry is used only for final coordinates.
import math as _m
from ..jscompat import js_str

PI = 3.141592653589793
W, H, CX, CY = 860, 920, 430, 500
R0, R1, ZR, ZF = 360, 318, 339, 22


def fx(x):
    """The only number formatter: round half up to hundredths, strip trailing zeros."""
    v = _m.floor(x * 100 + 0.5)
    if v == 0:
        return "0"
    neg = v < 0
    a = -v if neg else v
    ip = a // 100
    fp = a - ip * 100
    s = ("-" if neg else "") + str(ip)
    if fp != 0:
        s += "." + (str(fp // 10) if fp % 10 == 0 else ("0" if fp < 10 else "") + str(fp))
    return s


def n360(x):
    r = _m.fmod(x, 360)
    return r + 360 if r < 0 else r


def q6(x):
    """Quantise a longitude to 1e-6 degree in [0, 360)."""
    v = _m.floor(n360(x) * 1000000 + 0.5) / 1000000
    if v >= 360:
        v -= 360
    return v


def pad2(n): return ("0" if n < 10 else "") + js_str(n)


def xmlEsc(s):
    o = []
    for ch in s:
        o.append("&amp;" if ch == "&" else "&lt;" if ch == "<" else "&gt;" if ch == ">" else "&quot;" if ch == "\"" else "&apos;" if ch == "'" else ch)
    return "".join(o)


VS = "︎"
SIGN_GLYPHS = ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"]
BODY_GLYPHS = {
    "sun": "☉", "moon": "☽", "mercury": "☿", "venus": "♀", "mars": "♂", "jupiter": "♃", "saturn": "♄", "uranus": "♅",
    "neptune": "♆", "pluto": "♇", "chiron": "⚷", "northNode": "☊", "southNode": "☋", "lilith": "⚸",
    "ceres": "⚳", "pallas": "⚴", "juno": "⚵", "vesta": "⚶",
}
TEXT_GLYPHS = {"eris": "Er", "asc": "AC", "mc": "MC"}


def signGlyph(s): return SIGN_GLYPHS[s] + VS


def dms(lon):
    """Degree within sign, sign index and whole arc-minutes (truncated) of a quantised longitude."""
    s = _m.floor(lon / 30)
    d = lon - s * 30
    deg = _m.floor(d)
    mn = _m.floor((d - deg) * 60)
    return deg, s, mn


def spread(lons, sep):
    """Spread glyph positions so neighbours are at least `sep` degrees apart. Returns display longitudes in input order."""
    n = len(lons)
    out = list(lons)
    if n < 2:
        return out
    idx = []
    for i in range(n):  # insertion sort by (lon, index)
        j = len(idx)
        while j > 0 and lons[idx[j - 1]] > lons[i]:
            j -= 1
        idx.insert(j, i)
    best = -1; start = 0
    for k in range(n):
        gap = lons[idx[0]] + 360 - lons[idx[n - 1]] if k == n - 1 else lons[idx[k + 1]] - lons[idx[k]]
        if gap > best:
            best = gap; start = (k + 1) % n
    v = [lons[idx[(start + k) % n]] + (360 if start + k >= n else 0) for k in range(n)]
    cs, cn, cf = [], [], []

    def first(s, m):
        sm = 0
        for k in range(s, s + m):
            sm += v[k]
        return sm / m - (m - 1) * sep / 2
    for k in range(n):
        cs.append(k); cn.append(1); cf.append(v[k])
    changed = True
    while changed:
        changed = False
        j = 0
        while j + 1 < len(cs):
            lastA = cf[j] + (cn[j] - 1) * sep
            if cf[j + 1] - lastA < sep - 1e-9:
                cn[j] += cn[j + 1]
                del cs[j + 1]; del cn[j + 1]; del cf[j + 1]
                cf[j] = first(cs[j], cn[j]); changed = True
                break
            j += 1
    for j in range(len(cs)):
        for k in range(cs[j], cs[j] + cn[j]):
            out[idx[(start + k) % n]] = n360(cf[j] + (k - cs[j]) * sep)
    return out


THEMES = {
    "light": {"bg": "#ffffff", "fg": "#1f2328", "muted": "#5f6670", "line": "#b4b9c0", "ring": "#4b5563", "house": "#f3f4f6", "accent": "#7c3aed", "retro": "#c62828", "angle": "#111827",
              "fill": ["#fde4e1", "#e5f0da", "#fbf3d0", "#dde9f7"], "glyph": ["#c0392b", "#3f7d20", "#9a7200", "#1f5fa8"],
              "asp": {"conjunction": "#8e44ad", "opposition": "#c62828", "square": "#e4572e", "trine": "#1e6fd9", "sextile": "#1f9d8f", "quincunx": "#8d6e63", "minor": "#8a8f98"}},
    "dark": {"bg": "#12141a", "fg": "#e5e7eb", "muted": "#a3a9b3", "line": "#3f4552", "ring": "#9ca3af", "house": "#1b1e26", "accent": "#c4a7ff", "retro": "#ff6b6b", "angle": "#f3f4f6",
             "fill": ["#3d2020", "#1f2e1c", "#36301a", "#1a2639"], "glyph": ["#ff8a7a", "#8fd16a", "#f2cc5c", "#7ab8ff"],
             "asp": {"conjunction": "#c39bd3", "opposition": "#ff6b6b", "square": "#ff9a5c", "trine": "#6aa8ff", "sextile": "#4fd1c5", "quincunx": "#bcaaa4", "minor": "#8f96a3"}},
}
MAJOR_ASP = ["conjunction", "opposition", "square", "trine", "sextile", "quincunx"]


def renderWheel(sp):
    T = THEMES["dark"] if sp["dark"] else THEMES["light"]
    base = q6(sp["base"])
    out = []
    P = out.append
    cos, sin = _m.cos, _m.sin

    def ang(lon): return n360(lon - base) * (PI / 180)
    def X(r, lon): return fx(CX - r * cos(ang(lon)))
    def Y(r, lon): return fx(CY + r * sin(ang(lon)))
    def XY(r, lon): return X(r, lon) + " " + Y(r, lon)
    def line(r0, l0, r1, l1): return "M" + XY(r0, l0) + "L" + XY(r1, l1)

    def glyphOf(name):
        if name in BODY_GLYPHS:
            return BODY_GLYPHS[name] + VS, True
        return (TEXT_GLYPHS[name] if name in TEXT_GLYPHS else name[:2]), False

    def text(r, lon, fs, cls, body):
        a = ang(lon)
        P(f'<text x="{fx(CX - r * cos(a))}" y="{fx(CY + r * sin(a) + fs * 0.35)}" font-size="{fx(fs)}" class="{cls}">{body}</text>')
    outer = sp["outer"] is not None
    hpx = _m.floor(sp["size"] * H / W + 0.5)

    P(f'<svg xmlns="http://www.w3.org/2000/svg" width="{js_str(sp["size"])}" height="{hpx}" viewBox="0 0 {W} {H}">')
    P(f'<title>{xmlEsc(sp["title"])}</title>')
    P(f"<style>text{{font-family:'Helvetica Neue',Helvetica,Arial,'DejaVu Sans',sans-serif;fill:{T['fg']};text-anchor:middle}}"
      + ".g{font-family:'Segoe UI Symbol','Noto Sans Symbols','Noto Sans Symbols 2','Apple Symbols','DejaVu Sans',sans-serif}"
      + f".h1,.h2,.h3{{text-anchor:start}}.h1{{font-weight:bold}}.h3,.m{{fill:{T['muted']}}}.o{{fill:{T['accent']}}}.r{{fill:{T['retro']}}}.b{{font-weight:bold}}.hl text{{paint-order:stroke;stroke:{T['bg']};stroke-width:3px;stroke-linejoin:round}}"
      + f".f0{{fill:{T['glyph'][0]}}}.f1{{fill:{T['glyph'][1]}}}.f2{{fill:{T['glyph'][2]}}}.f3{{fill:{T['glyph'][3]}}}</style>")
    P(f'<rect width="{W}" height="{H}" fill="{T["bg"]}"/>')

    # header
    hy = 30
    for l in sp["header"]:
        fs = 19 if l["cls"] == "h1" else 12 if l["cls"] == "h3" else 13
        P(f'<text x="20" y="{hy}" font-size="{fs}" class="{l["cls"]}">{xmlEsc(l["text"])}</text>')
        hy += 22 if l["cls"] == "h1" else 17

    # zodiac ring: element-coloured sign segments, sign glyphs, degree ticks
    P(f'<g stroke="{T["ring"]}" stroke-width="1">')
    for s in range(12):
        a0, a1 = s * 30, s * 30 + 30
        P(f'<path d="M{XY(R0, a0)}A{R0} {R0} 0 0 0 {XY(R0, a1)}L{XY(R1, a1)}A{R1} {R1} 0 0 1 {XY(R1, a0)}Z" fill="{T["fill"][s % 4]}"/>')
    P("</g>")
    for s in range(12):
        text(ZR, s * 30 + 15, ZF, f"g f{s % 4}", signGlyph(s))
    ticks = []
    for d in range(360):
        if d % 30 == 0:
            continue
        ln = 11 if d % 10 == 0 else 7 if d % 5 == 0 else 4
        ticks.append(line(R1, d, R1 - ln, d))
    P(f'<path d="{"".join(ticks)}" stroke="{T["ring"]}" stroke-width="0.8" fill="none"/>')

    # band layout
    Rb = 238 if outer else R1
    inner = ({"gr": 224, "gf": 19, "lf": 10, "mf": 9, "sep": 6, "markOut": Rb, "markIn": Rb - 3, "compact": False, "cls": "p"} if outer
             else {"gr": 282, "gf": 22, "lf": 12, "mf": 11, "sep": 5.5, "markOut": R1 - 12, "markIn": R1 - 17, "compact": False, "cls": "p"})
    outerBand = {"gr": 290, "gf": 19, "lf": 9.5, "mf": 9.5, "sep": 5, "markOut": R1 - 12, "markIn": R1 - 17, "compact": True, "cls": "o"}
    Rh0 = 156 if outer else 200
    Rh1 = 134 if outer else 176
    Ra = Rh1 if sp["houses"] else Rh0

    # circles: inner band background, house ring, aspect area
    P(f'<g fill="none" stroke="{T["ring"]}" stroke-width="1">')
    if outer:
        P(f'<circle cx="{CX}" cy="{CY}" r="{Rb}"/>')
    if sp["houses"]:
        P(f'<circle cx="{CX}" cy="{CY}" r="{Rh0}" fill="{T["house"]}"/>')
    P(f'<circle cx="{CX}" cy="{CY}" r="{Ra}" fill="{T["bg"]}"/>')
    P("</g>")

    # houses
    if sp["houses"]:
        c = [q6(x) for x in sp["cusps"]]
        d = "".join(line(Rh1, c[i], Rb, c[i]) for i in range(12))
        P(f'<path d="{d}" stroke="{T["line"]}" stroke-width="1" fill="none"/>')
        for i in range(12):
            mid = n360(c[i] + n360(c[(i + 1) % 12] - c[i]) / 2)
            text((Rh0 + Rh1) / 2, mid, 12, "m", str(i + 1))

    # aspects
    P('<g fill="none" stroke-linecap="round">')
    for x in sp["aspects"]:
        col = T["asp"].get(x["type"], T["asp"]["minor"])
        w = 2.2 - q6(x["orb"]) * 0.18
        if w < 0.6:
            w = 0.6
        dash = "" if x["type"] in MAJOR_ASP and x["type"] != "quincunx" else ' stroke-dasharray="4 3"'
        P(f'<path d="{line(Ra, q6(x["a"]), Ra, q6(x["b"]))}" stroke="{col}" stroke-width="{fx(w)}"{dash}/>')
    P("</g>")

    # planets of one band: glyph at the spread position, then degree / sign / minutes / retrograde stacked inwards.
    def nch(t): return len(t)

    def bodies(lst, b):
        lons = [q6(p["lon"]) for p in lst]
        disp = spread(lons, b["sep"])
        marks = []
        for i in range(len(lst)):
            marks.append(line(b["markOut"], lons[i], b["markIn"], lons[i]) + "L" + XY(b["gr"] + b["gf"] * 0.5, disp[i]))
        P(f'<path d="{"".join(marks)}" stroke="{T["accent"] if b["cls"] == "o" else T["fg"]}" stroke-width="0.8" fill="none"/>')
        for i in range(len(lst)):
            p = lst[i]
            deg, s, mn = dms(lons[i])
            g, isSym = glyphOf(p["name"])
            rx = p["retro"] and p["name"] != "northNode" and p["name"] != "southNode"
            a = ang(disp[i]); c0 = cos(a); s0 = sin(a)
            ax = -c0 if c0 < 0 else c0
            ay = -s0 if s0 < 0 else s0

            def ext(w, h, ax=ax, ay=ay): return 0.5 * (w * ax + h * ay)
            gfs = b["gf"] if isSym else b["gf"] * 0.62
            text(b["gr"], disp[i], gfs, ("g " if isSym else "b ") + b["cls"], g)
            st = {"r": b["gr"], "e": ext(b["gf"], b["gf"] * 0.9) if isSym else ext(nch(g) * 0.58 * gfs, gfs * 0.9)}

            def put(fs, cls, t, w, st=st, ext=ext, i=i):
                e2 = ext(w, fs * 0.9)
                st["r"] = st["r"] - st["e"] - 1.5 - e2; st["e"] = e2
                text(st["r"], disp[i], fs, cls, t)
            dt = f"{deg}°"
            mt = f"{pad2(mn)}'{'℞' if rx else ''}" if b["compact"] else f"{pad2(mn)}'"
            put(b["lf"], b["cls"], dt, nch(dt) * 0.58 * b["lf"])
            if not b["compact"]:
                put(b["lf"], f"g f{s % 4}", signGlyph(s), b["lf"])
            put(b["mf"], b["cls"], mt, nch(mt) * 0.58 * b["mf"])
            if not b["compact"] and rx:
                put(b["mf"], "r", "℞", b["mf"] * 0.7)
    # angle lines go under the planets; glyphs and labels get a background-coloured halo (class hl)
    if sp["houses"]:
        d = "".join(line(Ra, q6(sp["angles"][i]), R0 + 8, q6(sp["angles"][i])) for i in range(4))
        P(f'<path d="{d}" stroke="{T["angle"]}" stroke-width="2.2" fill="none"/>')
    P('<g class="hl">')
    bodies(sp["inner"], inner)
    if sp["outer"] is not None:
        bodies(sp["outer"], outerBand)
    P("</g>")

    # angles
    if sp["houses"]:
        names = ["Asc", "MC", "Dsc", "IC"]
        for i in range(4):
            l = q6(sp["angles"][i]); a = ang(l); ux = -cos(a); uy = sin(a)
            ext = (-ux if ux < 0 else ux) * 26 + (-uy if uy < 0 else uy) * 15
            dd = R0 + 10 + ext; bx = CX + dd * ux; by = CY + dd * uy
            deg, s, mn = dms(l)
            P(f'<text x="{fx(bx)}" y="{fx(by - 2)}" font-size="14" class="b">{names[i]}</text>')
            P(f'<text x="{fx(bx)}" y="{fx(by + 12)}" font-size="11">{deg}°<tspan class="g f{s % 4}">{signGlyph(s)}</tspan>{pad2(mn)}\'</text>')
    P("</svg>")
    return "\n".join(out) + "\n"
