# Astrocartography (Jim Lewis style): MC/IC/ASC/DSC lines, parans, distance of places from lines, local space.
# Port of ts/src/astro/acg.ts.
import math as _m
from functools import cmp_to_key
from ..jscompat import js_round, js_sign
from ..core.math import norm180, norm360, round, tand, acosd, sind, cosd, asind, atan2d
from ..core.ephem import position, obliquity
from ..core.time import ttFromUt, gmst
from ..core.frames import nutation, eclToEq

R_KM = 6371.0
ACG_BODIES = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "chiron", "trueNode"]


def raDec(body, jdUt, inMundo):
    """RA/Dec used for lines. inMundo: actual body (with latitude); else ecliptic degree, latitude 0."""
    p = position(body, jdUt)
    if inMundo:
        return {"ra": p["ra"], "dec": p["dec"]}
    eps = obliquity(ttFromUt(jdUt))
    return eclToEq(p["lon"], 0, eps)


def gast(jdUt):
    """Greenwich apparent sidereal time (deg)."""
    tt = ttFromUt(jdUt)
    n = nutation(tt)
    return norm360(gmst(jdUt) + n["dpsi"] * cosd(obliquity(tt)))


def acgLines(jdUt, bodies, inMundo=True, latStep=2, maxLat=75):
    theta = gast(jdUt)
    out = []
    for b in bodies:
        rd = raDec(b, jdUt, inMundo)
        ra, dec = rd["ra"], rd["dec"]
        lonMC = norm180(ra - theta)
        out.append({"body": b, "angle": "MC", "points": [[-maxLat, round(lonMC, 4)], [maxLat, round(lonMC, 4)]]})
        out.append({"body": b, "angle": "IC", "points": [[-maxLat, round(norm180(lonMC + 180), 4)], [maxLat, round(norm180(lonMC + 180), 4)]]})
        asc, dsc = [], []
        lat = -maxLat
        while lat <= maxLat + 1e-9:
            x = -tand(lat) * tand(dec)
            if not abs(x) > 1:  # else circumpolar / never rises at this latitude
                H0 = acosd(x)
                asc.append([lat, round(norm180(ra - H0 - theta), 4)])
                dsc.append([lat, round(norm180(ra + H0 - theta), 4)])
            lat += latStep
        out.append({"body": b, "angle": "ASC", "points": asc})
        out.append({"body": b, "angle": "DSC", "points": dsc})
    return out


def gcDistance(lat1, lon1, lat2, lon2):
    """Great-circle distance in km."""
    a = sind((lat2 - lat1) / 2) ** 2 + cosd(lat1) * cosd(lat2) * sind((lon2 - lon1) / 2) ** 2
    return 2 * R_KM * _m.asin(min(1, _m.sqrt(a)))


def linesNearPlace(jdUt, lat, lon, bodies, inMundo=True, maxKm=1500):
    """For a place: each body's angular lines with their distance (km) -- exact solve, not from sampled curves."""
    theta = gast(jdUt)
    res = []
    for b in bodies:
        rd = raDec(b, jdUt, inMundo)
        ra, dec = rd["ra"], rd["dec"]
        lonMC = norm180(ra - theta)
        for ang, L in (("MC", lonMC), ("IC", norm180(lonMC + 180))):
            # distance from point to a meridian (great circle): asin(cos(lat) * sin(dLon))
            d = abs(asind(cosd(lat) * sind(norm180(lon - L)))) * _m.pi / 180 * R_KM
            if abs(norm180(lon - L)) < 90 and d <= maxKm:
                res.append({"body": b, "angle": ang, "distanceKm": round(d, 1), "lineLonAtThisLat": round(L, 3)})
        # ASC/DSC: minimise distance over the curve numerically
        for ang in ("ASC", "DSC"):
            best = _m.inf; bestLon = _m.nan
            la = max(-80, lat - 25)
            hi = min(80, lat + 25)
            while la <= hi:
                x = -tand(la) * tand(dec)
                if not abs(x) > 1:
                    H0 = acosd(x)
                    L = norm180((ra - H0 if ang == "ASC" else ra + H0) - theta)
                    d = gcDistance(lat, lon, la, L)
                    if d < best:
                        best = d; bestLon = L
                la += 0.25
            if best <= maxKm:
                res.append({"body": b, "angle": ang, "distanceKm": round(best, 1), "lineLonAtThisLat": round(bestLon, 3)})
    return sorted(res, key=lambda r: r["distanceKm"])


def parans(jdUt, bodies, inMundo=True, maxLat=70):
    """Parans: latitudes where two bodies are simultaneously on angles (Brady-style 24h parans)."""
    rd = [{"b": b, **raDec(b, jdUt, inMundo)} for b in bodies]

    # local sidereal time at which a body is on a given angle, as a function of latitude
    def lstOn(ra, dec, ang, lat):
        if ang == "MC":
            return ra
        if ang == "IC":
            return norm360(ra + 180)
        x = -tand(lat) * tand(dec)
        if abs(x) > 1:
            return None
        H0 = acosd(x)
        return norm360(ra - H0 if ang == "ASC" else ra + H0)
    ANG = ["ASC", "DSC", "MC", "IC"]
    out = []
    n = len(rd)
    for i in range(n):
        for j in range(i + 1, n):
            for aA in ANG:
                for aB in ANG:
                    if (aA == "MC" or aA == "IC") and (aB == "MC" or aB == "IC"):
                        continue  # meridian-meridian never parans by latitude
                    ri, rj = rd[i], rd[j]

                    def f(lat, ri=ri, rj=rj, aA=aA, aB=aB):
                        x = lstOn(ri["ra"], ri["dec"], aA, lat); y = lstOn(rj["ra"], rj["dec"], aB, lat)
                        return None if x is None or y is None else norm180(x - y)
                    prev = None; prevLat = -maxLat
                    lat = -maxLat
                    while lat <= maxLat:
                        v = f(lat)
                        if v is not None and prev is not None and js_sign(v) != js_sign(prev) and abs(v - prev) < 90:
                            lo, hi, flo = prevLat, lat, prev
                            for _ in range(40):
                                m = (lo + hi) / 2
                                fm = f(m)
                                if fm is None:
                                    break
                                if js_sign(fm) == js_sign(flo):
                                    lo = m; flo = fm
                                else:
                                    hi = m
                            out.append({"a": ri["b"], "angleA": aA, "b": rj["b"], "angleB": aB, "latitude": (lo + hi) / 2})
                        prev = v; prevLat = lat
                        lat += 0.5

    def k(p): return f"{p['a']}|{p['angleA']}|{p['b']}|{p['angleB']}"

    def cmp(x, y):
        d = js_round(x["latitude"] * 1e6) - js_round(y["latitude"] * 1e6)
        if d:
            return d
        return -1 if k(x) < k(y) else 1
    return sorted(out, key=cmp_to_key(cmp))


def localSpace(jdUt, lat, lon, bodies):
    """Local space: azimuth (from north, clockwise) and altitude of each body at a place."""
    lstv = norm360(gast(jdUt) + lon)
    out = []
    for b in bodies:
        p = position(b, jdUt)
        H = lstv - p["ra"]
        alt = asind(sind(lat) * sind(p["dec"]) + cosd(lat) * cosd(p["dec"]) * cosd(H))
        az = norm360(atan2d(-cosd(p["dec"]) * sind(H), sind(p["dec"]) * cosd(lat) - cosd(p["dec"]) * sind(lat) * cosd(H)))
        out.append({"body": b, "azimuth": round(az, 3), "altitude": round(alt, 3)})
    return out


# ------------------------------------------------------------------ other projections
def geodeticLines(jdUt, bodies, variant, latStep=2, maxLat=75):
    """Geodetic equivalents: "sepharial" (MC degree = east longitude as ecliptic degree) or "johndro" (ARMC = east longitude)."""
    eps = obliquity(ttFromUt(jdUt))
    out = []
    for b in bodies:
        p = position(b, jdUt)
        q = eclToEq(p["lon"], 0, eps)
        ra, dec = q["ra"], q["dec"]

        def armcToLon(armc): return norm180(armc) if variant == "johndro" else norm180(atan2d(sind(armc), cosd(armc) * cosd(eps)))
        mcL = armcToLon(ra)
        out.append({"body": b, "angle": "MC", "points": [[-maxLat, round(mcL, 4)], [maxLat, round(mcL, 4)]]})
        out.append({"body": b, "angle": "IC", "points": [[-maxLat, round(norm180(mcL + 180), 4)], [maxLat, round(norm180(mcL + 180), 4)]]})
        asc, dsc = [], []
        lat = -maxLat
        while lat <= maxLat + 1e-9:
            x = -tand(lat) * tand(dec)
            if not abs(x) > 1:
                H0 = acosd(x)
                asc.append([lat, round(armcToLon(ra - H0), 4)]); dsc.append([lat, round(armcToLon(ra + H0), 4)])
            lat += latStep
        out.append({"body": b, "angle": "ASC", "points": asc})
        out.append({"body": b, "angle": "DSC", "points": dsc})
    return out


def localSpaceLines(jdUt, lat, lon, bodies, stepDeg=3):
    """Local-space lines: great circles leaving the birthplace in each planet's azimuth (and the opposite direction)."""
    res = []
    for ls in localSpace(jdUt, lat, lon, bodies):
        pts = []
        d = 0
        while d <= 180 + 1e-9:  # distance along the great circle (degrees of arc)
            la = asind(sind(lat) * cosd(d) + cosd(lat) * sind(d) * cosd(ls["azimuth"]))
            lo = lon + atan2d(sind(ls["azimuth"]) * sind(d) * cosd(lat), cosd(d) - sind(lat) * sind(la))
            pts.append([round(la, 4), round(norm180(lo), 4)])
            d += stepDeg
        res.append({"body": ls["body"], "azimuth": ls["azimuth"], "altitude": ls["altitude"], "points": pts, "note": "first point = birthplace; 180 deg later = antipode (the line continues as the opposite azimuth)"})
    return res
