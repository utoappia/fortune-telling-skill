# House systems and chart angles.  Port of ts/src/core/houses.ts.
import math as _m
from .math import norm360, sind, cosd, tand, asind, atand, atan2d, acosd, angDiff
from ..jscompat import UNDEF

HOUSE_SYSTEMS = {
    "P": "Placidus", "K": "Koch", "R": "Regiomontanus", "C": "Campanus", "A": "Alcabitius", "O": "Porphyry",
    "E": "Equal (from Asc)", "W": "Whole Sign", "M": "Morinus", "T": "Topocentric (Polich-Page)", "X": "Meridian (axial rotation)",
}


def asc1(x, f, eps):
    """Ecliptic point on the circle of position with pole f whose oblique ascension is x (Swiss "Asc1")."""
    return norm360(atan2d(sind(x), cosd(x) * cosd(eps) - tand(f) * sind(eps)))


def raToEcl(ra, eps):
    """Ecliptic longitude of the point with right ascension ra (projection along hour circles)."""
    return norm360(atan2d(sind(ra), cosd(ra) * cosd(eps)))


def eclDec(lon, eps):
    """Declination of an ecliptic point (latitude 0)."""
    return asind(sind(eps) * sind(lon))


def angles(armc, lat, eps):
    """Keys: asc, mc, armc, vertex, eastPoint, dsc, ic."""
    mc = raToEcl(armc, eps)
    asc = asc1(armc + 90, lat, eps)
    # near the poles the formula can return the descendant; the Asc must be east of the meridian
    if angDiff(asc, mc) < 0:
        asc = norm360(asc + 180)
    # Vertex: western intersection of prime vertical and ecliptic = Asc of (armc - 90) at co-latitude
    if abs(lat) < 1e-9:
        vertex = norm360(mc + 180 + (0 if lat >= 0 else 0))  # degenerate at equator
    else:
        vertex = asc1(armc - 90, 90 - lat if lat >= 0 else -90 - lat, eps)
    if abs(lat) >= 1e-9 and angDiff(vertex, mc) > 0:
        vertex = norm360(vertex + 180)
    eastPoint = asc1(armc + 90, 0, eps)
    return {"asc": asc, "mc": mc, "armc": norm360(armc), "vertex": vertex, "eastPoint": eastPoint, "dsc": norm360(asc + 180), "ic": norm360(mc + 180)}


def porphyry(asc, mc):
    c = [0] * 13
    q1 = norm360(asc - mc)  # MC -> Asc arc (houses 10,11,12)
    q2 = 180 - q1           # Asc -> IC (houses 1,2,3)
    c[10] = mc; c[11] = norm360(mc + q1 / 3); c[12] = norm360(mc + 2 * q1 / 3)
    c[1] = asc; c[2] = norm360(asc + q2 / 3); c[3] = norm360(asc + 2 * q2 / 3)
    return c


def placidus(armc, lat, eps):
    """Placidus: trisect diurnal/nocturnal semi-arcs in time. Returns None when it does not converge (polar)."""
    c = [0] * 13

    def cusp(frac, upper):
        # upper: houses 11 (1/3), 12 (2/3); lower: houses 2 (2/3 from IC side), 3
        ra = armc + 90 * frac if upper else armc + 180 - 90 * frac
        lon = raToEcl(ra, eps)
        for _ in range(100):
            dec = eclDec(lon, eps)
            x = tand(lat) * tand(dec)
            if abs(x) >= 1:
                return None
            ad = asind(x)
            ra2 = armc + frac * (90 + ad) if upper else armc + 180 - frac * (90 - ad)
            lon2 = raToEcl(ra2, eps)
            if abs(angDiff(lon2, lon)) < 1e-10:
                lon = lon2; break
            lon = lon2; ra = ra2
        return lon

    h11 = cusp(1 / 3, True); h12 = cusp(2 / 3, True); h2 = cusp(2 / 3, False); h3 = cusp(1 / 3, False)
    if h11 is None or h12 is None or h2 is None or h3 is None:
        return None
    c[11] = h11; c[12] = h12; c[2] = h2; c[3] = h3
    return c


def houses(armc, lat, eps, system="P"):
    """Keys: system, systemName, cusps (12), angles, warning (UNDEF when none)."""
    sys_ = system.upper()
    ang = angles(armc, lat, eps)
    c = [0] * 13
    warning = UNDEF
    polar = abs(lat) >= 90 - eps
    if sys_ == "P":
        r = None if polar else placidus(armc, lat, eps)
        if r:
            c = r
        else:
            c = porphyry(ang["asc"], ang["mc"]); warning = "Placidus undefined at this latitude; Porphyry used"
    elif sys_ == "K":
        if polar:
            c = porphyry(ang["asc"], ang["mc"]); warning = "Koch undefined at this latitude; Porphyry used"
        else:
            ad = asind(tand(lat) * tand(eclDec(ang["mc"], eps)))  # ascensional difference of the MC degree
            dsa = 90 + ad
            c[11] = asc1(armc + 90 - 2 * dsa / 3, lat, eps)
            c[12] = asc1(armc + 90 - dsa / 3, lat, eps)
            c[2] = asc1(armc + 90 + dsa / 3, lat, eps)
            c[3] = asc1(armc + 90 + 2 * dsa / 3, lat, eps)
    elif sys_ == "R":
        f1 = atand(tand(lat) * 0.5); f2 = atand(tand(lat) * cosd(30))
        c[11] = asc1(armc + 30, f1, eps); c[12] = asc1(armc + 60, f2, eps)
        c[2] = asc1(armc + 120, f2, eps); c[3] = asc1(armc + 150, f1, eps)
    elif sys_ == "C":
        f1 = asind(sind(lat) / 2); f2 = asind(_m.sqrt(3) / 2 * sind(lat))
        cf = cosd(lat)
        x1 = 90 if cf == 0 else atand(_m.sqrt(3) / cf); x2 = 90 if cf == 0 else atand(1 / _m.sqrt(3) / cf)
        c[11] = asc1(armc + 90 - x1, f1, eps); c[12] = asc1(armc + 90 - x2, f2, eps)
        c[2] = asc1(armc + 90 + x2, f2, eps); c[3] = asc1(armc + 90 + x1, f1, eps)
    elif sys_ == "T":
        f1 = atand(tand(lat) / 3); f2 = atand(2 * tand(lat) / 3)
        c[11] = asc1(armc + 30, f1, eps); c[12] = asc1(armc + 60, f2, eps)
        c[2] = asc1(armc + 120, f2, eps); c[3] = asc1(armc + 150, f1, eps)
    elif sys_ == "A":
        x = tand(lat) * tand(eclDec(ang["asc"], eps))
        if abs(x) >= 1:
            c = porphyry(ang["asc"], ang["mc"]); warning = "Alcabitius undefined here; Porphyry used"
        else:
            dsa = 90 + asind(x); nsa = 180 - dsa
            c[11] = raToEcl(armc + dsa / 3, eps); c[12] = raToEcl(armc + 2 * dsa / 3, eps)
            c[2] = raToEcl(armc + 180 - 2 * nsa / 3, eps); c[3] = raToEcl(armc + 180 - nsa / 3, eps)
    elif sys_ == "O":
        c = porphyry(ang["asc"], ang["mc"])
    elif sys_ == "E":
        for i in range(1, 13):
            c[i] = norm360(ang["asc"] + 30 * (i - 1))
    elif sys_ == "W":
        s = _m.floor(ang["asc"] / 30) * 30
        for i in range(1, 13):
            c[i] = norm360(s + 30 * (i - 1))
    elif sys_ == "M":
        for i in range(1, 13):
            x = armc + 90 + 30 * (i - 1); c[i] = norm360(atan2d(sind(x) * cosd(eps), cosd(x)))
    elif sys_ == "X":
        for i in range(1, 13):
            c[i] = raToEcl(armc + 90 + 30 * (i - 1), eps)
    else:
        raise ValueError("unknown house system " + system)
    if sys_ not in ("E", "W", "M", "X"):
        # quadrant systems: angles are cusps 1 and 10; houses 4-9 are opposite 10-3
        c[1] = ang["asc"]; c[10] = ang["mc"]
        for a, b in ((4, 10), (5, 11), (6, 12), (7, 1), (8, 2), (9, 3)):
            c[a] = norm360(c[b] + 180)
    return {"system": sys_, "systemName": HOUSE_SYSTEMS[sys_], "cusps": c[1:], "angles": ang, "warning": warning}


def houseOf(lon, cusps):
    """House number (1..12) of an ecliptic longitude given 12 cusps (index 0 = house 1)."""
    for i in range(12):
        a = cusps[i]; b = cusps[(i + 1) % 12]
        span = norm360(b - a); d = norm360(lon - a)
        if d < span or (span == 0 and d == 0):
            return i + 1
    return 1


def wholeSignHouse(lon, asc):
    """Whole-sign house of a longitude relative to the Ascendant sign."""
    return ((_m.floor(norm360(lon) / 30) - _m.floor(norm360(asc) / 30) + 12) % 12) + 1


def diurnalData(ra, dec, armc, lat):
    """Semi-arcs & meridian distance for primary directions / mundane positions. Keys: md, dsa, nsa, aboveHorizon, ad."""
    x = tand(lat) * tand(dec)
    ad = asind(x) if abs(x) < 1 else (90 if x > 0 else -90)
    dsa = 90 + ad; nsa = 90 - ad
    md = angDiff(ra, armc)  # + = east... (ra > armc means not yet culminated: east)
    ha = -md  # hour angle west positive
    aboveHorizon = abs(ha) <= dsa
    return {"md": md, "dsa": dsa, "nsa": nsa, "aboveHorizon": aboveHorizon, "ad": ad}


acosd_ = acosd
