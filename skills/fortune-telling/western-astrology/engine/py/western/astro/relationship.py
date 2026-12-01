# Synastry (inter-aspects, house overlays), composite (midpoints) and Davison charts.
# Port of ts/src/astro/relationship.ts.
from ..jscompat import UNDEF
from ..core.math import midpoint, norm360, norm180, round, separation
from ..core.houses import houseOf, houses as calcHouses, raToEcl, asc1
from ..core.ephem import obliquity
from ..core.time import ttFromUt
from ..core.frames import eclToEq
from .constants import MODERN_PLANETS, SIGN_NAMES, signOf, elementOf, modalityOf
from .aspects import aspectsBetween, aspectsAmong
from .chart import computeChart, describeLon

SYN_POINTS = [*MODERN_PLANETS, "chiron", "northNode", "lilith"]


def _sp(x):
    v = x.get("speed", UNDEF)
    return 0 if v is None or v is UNDEF else v


def ptsOf(c, withAngles):
    p = [{"name": x["name"], "lon": x["lon"], "speed": _sp(x), "dec": x.get("dec", UNDEF)} for x in c["points"] if x["name"] in SYN_POINTS]
    if withAngles:
        p.append({"name": "asc", "lon": c["angles"]["asc"]["lon"], "speed": 0, "isAngle": True})
        p.append({"name": "mc", "lon": c["angles"]["mc"]["lon"], "speed": 0, "isAngle": True})
        p.append({"name": "dsc", "lon": c["angles"]["dsc"]["lon"], "speed": 0, "isAngle": True})
    return p


def lon(c, n):
    for p in c["points"]:
        if p["name"] == n:
            return p["lon"]
    raise ValueError(f"Cannot read properties of undefined (reading 'lon')")


def synastry(A, B, opt):
    aT, bT = A["input"]["options"]["timeKnown"], B["input"]["options"]["timeKnown"]
    inter = [{**x, "orb": round(x["orb"], 3), "applying": UNDEF, "exactIn": UNDEF} for x in aspectsBetween(ptsOf(A, aT), ptsOf(B, bT), opt, "A", "B")]

    def overlay(X, Y):
        if not Y["input"]["options"]["timeKnown"]:
            return "partner's birth time unknown: no house overlays"
        ycusps = [c["lon"] for c in Y["houses"]["cusps"]]
        return [{"planet": p["name"], "pos": p["pos"], "house": houseOf(p["lon"], ycusps)} for p in X["points"] if p["name"] in SYN_POINTS]

    def bal(c): return {"elements": c["emphasis"]["elements"], "modalities": c["emphasis"]["modalities"]}
    return {
        "interAspects": inter,
        "overlays": {"AinB": overlay(A, B), "BinA": overlay(B, A)},
        "balance": {"A": bal(A), "B": bal(B)},
        "sunMoon": {
            "A_sun_B_moon": round(separation(lon(A, "sun"), lon(B, "moon")), 3),
            "B_sun_A_moon": round(separation(lon(B, "sun"), lon(A, "moon")), 3),
        },
        "note": "No single compatibility score: see references/synastry.md for the weighted reading procedure.",
    }


def composite(A, B, method, houseSystem, opt, atLat=None):
    """Composite chart from shorter-arc midpoints (angles "derived" from the composite MC, or "midpoint")."""
    pts = []
    for n in SYN_POINTS:
        l = midpoint(lon(A, n), lon(B, n))
        nearOpp = abs(separation(lon(A, n), lon(B, n)) - 180) < 2
        x = {"name": n, "lon": round(l, 6), **describeLon(l)}
        if nearOpp:
            x["warning"] = "positions nearly opposite: midpoint ambiguous (other point = +180)"
        pts.append(x)
    mc = midpoint(A["angles"]["mc"]["lon"], B["angles"]["mc"]["lon"])
    meanLat = atLat if atLat is not None else (A["input"]["lat"] + B["input"]["lat"]) / 2  # latitude used to derive the houses
    jdMid = (A["input"]["jdUt"] + B["input"]["jdUt"]) / 2
    eps = obliquity(ttFromUt(jdMid))
    if method == "derived":
        armc = eclToEq(mc, 0, eps)["ra"]
        h = calcHouses(armc, meanLat, eps, houseSystem)
        asc = h["angles"]["asc"]; cusps = h["cusps"]
    else:
        asc = midpoint(A["angles"]["asc"]["lon"], B["angles"]["asc"]["lon"])
        cusps = [midpoint(A["houses"]["cusps"][i]["lon"], B["houses"]["cusps"][i]["lon"]) for i in range(12)]
    withHouses = [{**p, "house": houseOf(p["lon"], cusps)} for p in pts]
    aspPts = [{"name": p["name"], "lon": p["lon"], "speed": 0} for p in withHouses]
    aspPts.append({"name": "asc", "lon": asc, "speed": 0, "isAngle": True})
    aspPts.append({"name": "mc", "lon": mc, "speed": 0, "isAngle": True})
    return {
        "method": method, "meanLatitude": meanLat,
        "angles": {"asc": {"lon": round(asc, 6), **describeLon(asc)}, "mc": {"lon": round(mc, 6), **describeLon(mc)}},
        "cusps": [{"lon": round(c, 4), **describeLon(c)} for c in cusps],
        "points": withHouses,
        "aspects": [{**a, "applying": UNDEF, "exactIn": UNDEF, "orb": round(a["orb"], 3)} for a in aspectsAmong(aspPts, opt)],
        "elements": count([elementOf(signOf(p["lon"])) for p in withHouses if p["name"] in MODERN_PLANETS]),
        "modalities": count([modalityOf(signOf(p["lon"])) for p in withHouses if p["name"] in MODERN_PLANETS]),
    }


def count(xs):
    m = {}
    for x in xs:
        m[x] = m.get(x, 0) + 1
    return m


def davison(A, B, opts):
    """Davison relationship chart: midpoint in time (UT) and space (mean latitude, shorter-arc mean longitude)."""
    jd = (A["input"]["jdUt"] + B["input"]["jdUt"]) / 2
    lat = (A["input"]["lat"] + B["input"]["lat"]) / 2
    lonE = norm180(B["input"]["lon"] + norm180(A["input"]["lon"] - B["input"]["lon"]) / 2)
    return {"davisonMoment": {"jdUt": jd, "lat": lat, "lon": lonE}, "chart": computeChart(jd, lat, lonE, opts)}


_u = {"norm360": norm360, "SIGN_NAMES": SIGN_NAMES, "raToEcl": raToEcl, "asc1": asc1}
