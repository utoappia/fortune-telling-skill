# Predictive techniques: transits, stations, ingresses, returns, secondary progressions, solar arcs, primary directions.
# Port of ts/src/astro/predict.ts.
import math as _m
from ..jscompat import js_sign
from ..core.math import norm360, norm180, angDiff, separation, round, sind, cosd, tand, asind, atan2d
from ..core.ephem import position, lonAt, obliquity
from ..core.time import ttFromUt, utFromTt, isoFromJd
from ..core.search import angleCrossings, scalarCrossings, nextCrossing, refine
from ..core.houses import houses as calcHouses, houseOf, asc1, raToEcl
from ..core.frames import eclToEq
from ..core.rise import lst
from .constants import SIGN_NAMES, signOf, ASPECTS
from .chart import describeLon

MAX_SPEED = {"sun": 1.02, "moon": 15.4, "mercury": 2.2, "venus": 1.26, "mars": 0.8, "jupiter": 0.25, "saturn": 0.13, "uranus": 0.07, "neptune": 0.04, "pluto": 0.04, "chiron": 0.15, "ceres": 0.5, "pallas": 0.8, "juno": 0.6, "vesta": 0.6, "eris": 0.01, "meanNode": 0.06, "trueNode": 0.3, "meanLilith": 0.12, "oscLilith": 7}


def stepFor(b):
    """Step (days) such that a body moves < ~2 deg between samples."""
    return min(2, 2 / MAX_SPEED.get(b, 1))


def _lonMemo():
    """lonAt(b, t) memoised (lonAt is pure: same doubles, less repeated ephemeris work when a grid is rescanned)."""
    cache = {}

    def L(b, t):
        m = cache.get(b)
        if m is None:
            m = cache[b] = {}
        v = m.get(t)
        if v is None:
            v = m[t] = lonAt(b, t)
        return v
    return L


def bodyId(n): return "trueNode" if n == "northNode" else "meanLilith" if n == "lilith" else n


# ------------------------------------------------------------------ transits
class LonSampler:
    """Longitudes sampled once on a regular grid; crossings are detected on the grid and refined on the real function."""

    def __init__(self, g, s, e, step):
        self.ts = []; self.ls = []
        self.g = g; self.s = s; self.e = e
        t = s
        while t < e + step:
            self.ts.append(t); self.ls.append(g(t))
            t += step

    def crossings(self, target, from_=None, to=None):
        if from_ is None:
            from_ = self.s
        if to is None:
            to = self.e
        out = []
        g = self.g

        def f(t): return norm180(g(t) - target)
        ts, ls = self.ts, self.ls
        for i in range(len(ts) - 1):
            t0, t1 = ts[i], ts[i + 1]
            if t1 < from_ or t0 > to:
                continue
            f0 = norm180(ls[i] - target); f1 = norm180(ls[i + 1] - target)
            if (f0 < 0) != (f1 < 0) and abs(f0 - f1) < 180:
                r = refine(f, t0, t1)
                if from_ <= r <= to:
                    out.append(r)
        return out


def transits(natal, startUt, endUt, bodies, aspectNames, orb, _lon=None):
    """_lon (Python only): optional memoised lonAt shared between calls that sample the same body on the same grid."""
    lon_ = _lon or lonAt
    out = []
    s, e = ttFromUt(startUt), ttFromUt(endUt)
    defs = [a for a in ASPECTS if a["name"] in aspectNames]
    for b in bodies:
        id_ = bodyId(b)
        step = stepFor(id_)
        margin = min(400, 40 * step) if orb > 0 else 0
        S = LonSampler(lambda t, id_=id_: lon_(id_, t), s - margin, e + margin, step)
        for n in natal:
            for d in defs:
                targets = [norm360(n["lon"] + d["angle"])] if d["angle"] == 0 or d["angle"] == 180 else [norm360(n["lon"] + d["angle"]), norm360(n["lon"] - d["angle"])]
                for tg in targets:
                    for t in S.crossings(tg, s, e):
                        p = position(id_, t, True)
                        hit = {
                            "date": isoFromJd(utFromTt(t)), "jdUt": round(utFromTt(t), 6), "transiting": b, "aspect": d["name"], "natal": n["name"],
                            "natalPos": describeLon(n["lon"])["pos"], "transitPos": describeLon(p["lon"])["pos"], "retrograde": p["retrograde"],
                        }
                        if orb > 0:
                            # orb window: last entry before and first exit after the exact hit (direction-aware)
                            dir_ = js_sign(p["speed"] or 1)
                            en = S.crossings(tg - dir_ * orb, t - margin, t)
                            lv = S.crossings(tg + dir_ * orb, t, t + margin)
                            if en:
                                hit["enter"] = isoFromJd(utFromTt(en[-1]))
                            if lv:
                                hit["leave"] = isoFromJd(utFromTt(lv[0]))
                        out.append(hit)
    return sorted(out, key=lambda h: h["jdUt"])


def stations(startUt, endUt, bodies):
    out = []
    for b in bodies:
        if b == "sun" or b == "moon":
            continue
        id_ = bodyId(b)

        def speed(t, id_=id_): return norm180(lonAt(id_, t + 0.05) - lonAt(id_, t - 0.05))
        for t in scalarCrossings(speed, ttFromUt(startUt), ttFromUt(endUt), min(2, stepFor(id_))):
            after = speed(t + 0.5)
            out.append({"date": isoFromJd(utFromTt(t)), "jdUt": round(utFromTt(t), 6), "body": b, "type": "station retrograde" if after < 0 else "station direct", "pos": describeLon(lonAt(id_, t))["pos"]})
    return sorted(out, key=lambda h: h["jdUt"])


def ingresses(startUt, endUt, bodies):
    out = []
    L = _lonMemo()  # the 12 sign searches rescan the same grid
    for b in bodies:
        id_ = bodyId(b)
        for k in range(12):
            for t in angleCrossings(lambda x, id_=id_: L(id_, x), k * 30, ttFromUt(startUt), ttFromUt(endUt), stepFor(id_)):
                sp = norm180(lonAt(id_, t + 0.01) - lonAt(id_, t - 0.01))
                out.append({"date": isoFromJd(utFromTt(t)), "jdUt": round(utFromTt(t), 6), "body": b, "sign": SIGN_NAMES[(k + 11) % 12 if sp < 0 else k], "retrograde": sp < 0})
    return sorted(out, key=lambda h: h["jdUt"])


# ------------------------------------------------------------------ returns
def nextReturn(body, lon, startUt, precessFromUt=None):
    """Exact return of `body` to longitude `lon` (tropical), first one after startUt. Optional precession correction."""
    id_ = bodyId(body)
    t0 = ttFromUt(startUt)

    def g(t):
        L = lonAt(id_, t)
        if precessFromUt is not None:
            L -= 50.29 / 3600 * (t - ttFromUt(precessFromUt)) / 365.25  # precession since birth
        return L
    maxDays = 30 if body == "moon" else 370 if body == "sun" else 40000
    t = nextCrossing(g, lon, t0, stepFor(id_), maxDays)
    return None if t is None else utFromTt(t)


# ------------------------------------------------------------------ secondary progressions
YEAR_TROPICAL = 365.24219


def progressedJd(birthUt, targetUt, rate=1):
    # day-for-a-year (rate 1); tertiary = 1/27.321582 year per day... see options
    return birthUt + (targetUt - birthUt) / YEAR_TROPICAL * rate


def progressedAngles(birthUt, progUt, lat, lonEast, method, years, houseSystem):
    """Progressed MC/ASC from natal ARMC by the chosen method."""
    ttB, ttP = ttFromUt(birthUt), ttFromUt(progUt)
    eps = obliquity(ttP)
    armc0 = lst(birthUt, lonEast)
    sunB, sunP = position("sun", birthUt), position("sun", progUt)
    if method == "sa-ra":
        armc = armc0 + norm360(sunP["ra"] - sunB["ra"])
    elif method == "naibod-ra":
        armc = armc0 + 0.98564733 * years
    elif method == "sa-long":
        mc = norm360(raToEcl(armc0, obliquity(ttB)) + norm360(sunP["lon"] - sunB["lon"]))
        armc = eclToEq(mc, 0, eps)["ra"]
    elif method == "naibod-long":
        mc = norm360(raToEcl(armc0, obliquity(ttB)) + 0.98564733 * years)
        armc = eclToEq(mc, 0, eps)["ra"]
    elif method == "quotidian":
        armc = lst(progUt, lonEast)
    else:
        armc = _m.nan  # unknown method: undefined in TS
    h = calcHouses(norm360(armc), lat, eps, houseSystem)
    return {"method": method, "armc": round(norm360(armc), 6), "asc": h["angles"]["asc"], "mc": h["angles"]["mc"], "cusps": h["cusps"]}


# ------------------------------------------------------------------ solar arc
def solarArc(birthUt, targetUt, key="solar"):
    years = (targetUt - birthUt) / YEAR_TROPICAL
    if key == "naibod":
        return 0.98564733 * years
    pj = progressedJd(birthUt, targetUt)
    return norm360(position("sun", pj)["lon"] - position("sun", birthUt)["lon"])


def solarArcHits(natal, birthUt, startUt, endUt, aspectNames, key="solar", sgn=1):
    """Dates when directed point (natal + arc) makes an exact aspect to a natal point, between two dates."""
    out = []
    defs = [a for a in ASPECTS if a["name"] in aspectNames]
    memo = {}

    def arcAt(t):
        # pure function of t: memoised (the bisections below revisit the same midpoints for every pair)
        v = memo.get(t)
        if v is None:
            v = memo[t] = solarArc(birthUt, t, key)
        return v
    a0, a1 = arcAt(startUt), arcAt(endUt)
    for d in natal:
        for n in natal:
            if d["name"] == n["name"]:
                continue
            for df in defs:
                signs = [1] if df["angle"] == 0 or df["angle"] == 180 else [1, -1]
                for sg in signs:
                    # need arc A with d.lon + A = n.lon + sg*angle (mod 360)
                    A = norm360(sgn * (n["lon"] + sg * df["angle"] - d["lon"]))  # converse (sgn=-1): directed = natal - arc
                    if A < a0 or A > a1:
                        continue
                    # invert arc(t) = A by bisection (arc is monotonic)
                    lo, hi = startUt, endUt
                    for _ in range(60):
                        m = (lo + hi) / 2
                        if arcAt(m) < A:
                            lo = m
                        else:
                            hi = m
                    t = (lo + hi) / 2
                    out.append({"date": isoFromJd(t), "jdUt": round(t, 5), "age": round((t - birthUt) / YEAR_TROPICAL, 3), "directed": d["name"], "aspect": df["name"], "natal": n["name"], "arc": round(A, 4)})
    return sorted(out, key=lambda h: h["jdUt"])


# ------------------------------------------------------------------ primary directions (Placidus semi-arc)
def mundane(ra, dec, armc, lat):
    x = tand(lat) * tand(dec)
    ad = asind(x) if abs(x) < 1 else js_sign(x) * 90
    dsa, nsa = 90 + ad, 90 - ad
    mdU = norm180(ra - armc)            # distance from upper meridian (+ = east, not yet culminated)
    upper = abs(mdU) <= dsa             # above horizon
    md = mdU if upper else norm180(ra - armc - 180)  # from the meridian of its own half
    return {"ra": ra, "dec": dec, "md": md, "sa": dsa if upper else nsa, "upper": upper, "east": mdU > 0}


def primaryDirections(chartLons, birthUt, lat, lonEast, opts):
    """Placidus semi-arc primary directions (see the TS source for the conventions)."""
    tt = ttFromUt(birthUt); eps = obliquity(tt); armc = lst(birthUt, lonEast)
    out = []
    keyRate = 0.98564733 if opts["key"] == "naibod" else 1

    def sigPos(name):
        if name == "asc" or name == "mc":
            return name
        p = chartLons[name]
        eq = eclToEq(p["lon"], p["lat"], eps)
        return mundane(eq["ra"], eq["dec"], armc, lat)
    defs = [a for a in ASPECTS if a["name"] in opts["aspects"]]

    def addResult(sig, prom, asp, arc, mode):
        for type_, a in (("direct", arc), ("converse", -arc)):
            if type_ == "converse" and not opts["converse"]:
                continue
            A = norm360(a)
            age = A / keyRate
            if age > 0.01 and age <= opts["maxAge"]:
                out.append({"significator": sig, "promissor": prom, "aspect": asp, "type": type_, "mode": mode, "arc": round(A, 4), "age": round(age, 3), "date": isoFromJd(birthUt + age * YEAR_TROPICAL)})

    # Arc needed for promissor (ra,dec) to reach the significator's proportional mundane position.
    def arcTo(sig, ra, dec):
        x = tand(lat) * tand(dec)
        ad = asind(x) if abs(x) < 1 else js_sign(x) * 90
        if sig == "mc":
            return norm360(ra - armc)
        if sig == "asc":
            return norm360((ra - ad) - (armc + 90))  # oblique ascension of promissor minus OA of the East point
        # proportional semi-arc: the promissor must reach meridian distance md_s * (SA_p / SA_s) in the same quadrant
        saP = 90 + ad if sig["upper"] else 90 - ad
        targetMd = sig["md"] * saP / sig["sa"]
        targetRa = (armc if sig["upper"] else armc + 180) + targetMd
        return norm360(ra - targetRa)
    for sigName in opts["significators"]:
        sig = sigPos(sigName)
        for prom in opts["promissors"]:
            if prom == sigName or not chartLons.get(prom):
                continue
            p = chartLons[prom]
            for df in defs:
                offs = [df["angle"]] if df["angle"] == 0 or df["angle"] == 180 else [df["angle"], -df["angle"]]
                for off in offs:
                    if opts["zodiacal"]:  # aspect point on the ecliptic (latitude 0; conjunction keeps the planet's latitude)
                        eq = eclToEq(norm360(p["lon"] + off), p["lat"] if off == 0 else 0, eps)
                        addResult(sigName, prom, df["name"] + (" (dexter)" if off < 0 else " (sinister)" if off > 0 and off != 180 else ""), arcTo(sig, eq["ra"], eq["dec"]), "zodiacal")
                    if opts["mundane"] and off == 0:
                        eq = eclToEq(p["lon"], p["lat"], eps)
                        addResult(sigName, prom, df["name"], arcTo(sig, eq["ra"], eq["dec"]), "mundane")
    return sorted(out, key=lambda h: h["age"])


_u = {"angDiff": angDiff, "separation": separation, "sind": sind, "cosd": cosd, "atan2d": atan2d, "asc1": asc1, "houseOf": houseOf, "signOf": signOf}
