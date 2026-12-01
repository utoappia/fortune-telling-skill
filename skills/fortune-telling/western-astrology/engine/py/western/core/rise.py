# Rising/setting and altitude.  Port of ts/src/core/rise.ts.
from .math import norm360, asind, sind, cosd
from .ephem import position
from .time import gmst, ttFromUt
from .frames import nutation, meanObliquity
from .search import refine


def lst(jdUt, lonEast):
    """Local apparent sidereal time (degrees) for JD(UT) and east longitude."""
    tt = ttFromUt(jdUt)
    n = nutation(tt)
    return norm360(gmst(jdUt) + n["dpsi"] * cosd(meanObliquity(tt) + n["deps"]) + lonEast)


def altitude(body, jdUt, lat, lonEast):
    p = position(body, jdUt)
    H = lst(jdUt, lonEast) - p["ra"]
    return asind(sind(lat) * sind(p["dec"]) + cosd(lat) * cosd(p["dec"]) * cosd(H))


# Standard altitude of the event: Sun -0.8333 deg (upper limb + refraction); others -0.5667 (Moon ~ +0.125).
H0 = {"sun": -0.8333, "moon": 0.125}


def riseSet(body, jdStart, jdEnd, lat, lonEast):
    """Rise/set events of a body between jdStart and jdEnd (UT). Returns {"rise": [...], "set": [...]}."""
    h0 = H0.get(body)
    if h0 is None:
        h0 = -0.5667
    f = lambda t: altitude(body, t, lat, lonEast) - h0
    rise = []; set_ = []
    step = 1 / 24
    t0 = jdStart; f0 = f(t0)
    while t0 < jdEnd:
        t1 = t0 + step; f1 = f(t1)
        if (f0 < 0) != (f1 < 0):
            r = refine(f, t0, t1, 1e-6)
            (rise if f1 > f0 else set_).append(r)
        t0 = t1; f0 = f1
    return {"rise": rise, "set": set_}
