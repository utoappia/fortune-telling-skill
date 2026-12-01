# Lunations and eclipses (geocentric shadow geometry; times are of greatest eclipse ~ syzygy).
# Port of ts/src/astro/eclipses.ts.
import math as _m
from ..jscompat import js_round, js_sign, js_mod
from ..core.math import AU_KM, round, vlen, vsub, vdot, vscale, sph2vec, separation
from ..core.ephem import apparentLonLat, lonAt
from ..core.time import ttFromUt, utFromTt, isoFromJd
from ..core.search import angleCrossings, refine
from .chart import describeLon

R_EARTH = 6378.137
R_SUN = 696000
R_MOON = 1737.4


def geoVec(b, tt):
    p = apparentLonLat(b, tt)
    return sph2vec(p["lon"], p["lat"], p["dist"] * AU_KM)


def solarEclipse(tt0):
    """Solar eclipse check at a New Moon (tt). Returns None if none."""
    # minimise distance of Earth's centre from the shadow axis around the conjunction
    def axisDist(tt):
        S = geoVec("sun", tt); M = geoVec("moon", tt)
        d = vsub(M, S); u = vscale(d, 1 / vlen(d))
        along = vdot(M, u)                  # M·u
        perp = vsub(M, vscale(u, along))    # component of Moon position perpendicular to axis
        return {"p": vlen(perp), "S": S, "M": M, "u": u, "z": -along, "sunDist": vlen(d)}

    def f(t): return axisDist(t + 1e-4)["p"] - axisDist(t - 1e-4)["p"]
    t = refine(f, tt0 - 0.25, tt0 + 0.25, 1e-6)
    g = axisDist(t)
    tanF1 = (R_SUN + R_MOON) / g["sunDist"]; tanF2 = (R_SUN - R_MOON) / g["sunDist"]
    rPen = R_MOON + g["z"] * tanF1   # penumbra radius in the fundamental plane through Earth's centre
    gam = g["p"] / R_EARTH
    zSurf = g["z"] - R_EARTH * _m.sqrt(1 - gam * gam) if gam < 1 else g["z"]
    rUmb = R_MOON - zSurf * tanF2
    gamma = gam * js_sign(apparentLonLat("moon", t)["lat"] or 1)
    if g["p"] > R_EARTH + rPen:
        return None
    if g["p"] < R_EARTH:
        type_ = "total" if rUmb > 0 else "annular"
    elif g["p"] < R_EARTH + abs(rUmb):
        type_ = "total (non-central)" if rUmb > 0 else "annular (non-central)"
    else:
        type_ = "partial"
    # hybrid: total where the surface bulges toward the Moon, annular near the path ends (centre-plane distance)
    if g["p"] < R_EARTH and rUmb > 0 and R_MOON - g["z"] * tanF2 < 0:
        type_ = "hybrid (total at greatest eclipse)"
    return {"kind": "solar", "type": type_, "gamma": round(gamma, 4), "tt": t}


def lunarEclipse(tt0):
    """Lunar eclipse check at a Full Moon (tt)."""
    def sep(tt):
        s = apparentLonLat("sun", tt); m = apparentLonLat("moon", tt)
        return {"s": s, "m": m, "d": angularDistance(m["lon"], m["lat"], s["lon"] + 180, -s["lat"])}

    def f(t): return sep(t + 1e-4)["d"] - sep(t - 1e-4)["d"]
    t = refine(f, tt0 - 0.25, tt0 + 0.25, 1e-6)
    r = sep(t)
    s, m, d = r["s"], r["m"], r["d"]
    piM = _m.asin(R_EARTH / (m["dist"] * AU_KM)) * 180 / _m.pi
    piS = 8.794 / 3600 / s["dist"]
    sS = _m.asin(R_SUN / (s["dist"] * AU_KM)) * 180 / _m.pi
    sM = _m.asin(R_MOON / (m["dist"] * AU_KM)) * 180 / _m.pi
    umb = 1.02 * (0.99834 * piM + piS - sS); pen = 1.02 * (0.99834 * piM + piS + sS)  # Danjon enlargement
    magU = (umb + sM - d) / (2 * sM); magP = (pen + sM - d) / (2 * sM)
    if magP <= 0:
        return None
    type_ = "total" if magU >= 1 else "partial" if magU > 0 else "penumbral"
    return {"kind": "lunar", "type": type_, "umbralMagnitude": round(magU, 4), "penumbralMagnitude": round(magP, 4), "tt": t}


def angularDistance(l1, b1, l2, b2):
    a = sph2vec(l1, b1, 1); b = sph2vec(l2, b2, 1)
    return _m.acos(max(-1, min(1, vdot(a, b)))) * 180 / _m.pi


def lunations(startUt, endUt, quarters=False):
    from .predict import _lonMemo
    L = _lonMemo()  # every phase search rescans the same grid (lonAt is pure: identical values)

    def g(t): return L("moon", t) - L("sun", t)
    s, e = ttFromUt(startUt), ttFromUt(endUt)
    kinds = [[0, "New Moon"], [90, "First Quarter"], [180, "Full Moon"], [270, "Last Quarter"]] if quarters else [[0, "New Moon"], [180, "Full Moon"]]
    out = []
    for ang, name in kinds:
        for t in angleCrossings(g, ang, s, e, 1):
            lon = lonAt("sun", t) if ang == 0 else lonAt("moon", t)  # the Moon's degree for quarters and full moons
            ecl = solarEclipse(t) if ang == 0 else lunarEclipse(t) if ang == 180 else None
            row = {"date": isoFromJd(utFromTt(t)), "jdUt": round(utFromTt(t), 6), "type": name, "lon": round(lon, 4), "pos": describeLon(lon)["pos"]}
            if ecl:
                tt = ecl["tt"]
                rest = {k: v for k, v in ecl.items() if k != "tt"}
                row["eclipse"] = {**rest, "greatest": isoFromJd(utFromTt(tt)), "saros": sarosNumber(ecl["kind"], utFromTt(tt))}
            out.append(row)
    return sorted(out, key=lambda r: r["jdUt"])


def eclipses(startUt, endUt):
    return [x for x in lunations(startUt, endUt) if x.get("eclipse")]


# ------------------------------------------------------------------ Saros series number
def sarosNumber(kind, jdUt):
    """Saros number via the inex/saros lattice: lunation offset dk = 223*a + 358*b from an anchor eclipse; saros = s0 + b."""
    LUN = 29.530588861
    anchor = {"jd": 2460409.263, "s": 139} if kind == "solar" else {"jd": 2460748.789, "s": 123}  # 2024-04-08 solar (139), 2025-03-14 lunar (123)
    dk = int(js_round((jdUt - anchor["jd"]) / LUN))
    b = js_mod(js_mod(dk * 38, 223) + 223, 223)  # 38 = inverse of 358 (mod 223)
    if b > 111:
        b -= 223
    return anchor["s"] + b


_u = {"separation": separation}
