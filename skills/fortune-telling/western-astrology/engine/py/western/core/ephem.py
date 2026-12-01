# Apparent geocentric positions (tropical, ecliptic & true equinox of date) for every supported body.
# Port of ts/src/core/ephem.ts.
from math import atan2 as _atan2, sin as _sin, cos as _cos, asin as _asin
from .math import DEG, RAD, AU_KM, LIGHT_TIME_DAYS_PER_AU, J2000, norm360, norm180, vsub, vadd, vscale, vlen, vcross, sph2vec, vec2sph
from .bodies import vsopLBR, VSOP_PLANETS, moonGeocentric, smallBodyHelioJ2000, SMALL_BODIES
from .frames import nutation, meanObliquity, eclToEq, vsopToFk5, precessEclipticJ2000ToDate
from .time import ttFromUt

BODIES = [
    "sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto",
    "chiron", "ceres", "pallas", "juno", "vesta", "eris",
    "meanNode", "trueNode", "meanLilith", "oscLilith",
]

_VSOP_IDX = {n: i for i, n in enumerate(VSOP_PLANETS)}
# Earth vectors by JD(TT). Every body's apparent position needs the Earth at jd and jd +- 0.005, and searches over
# several bodies/pairs walk the same time grid, so this cache is large (524,288 entries, ~110 MB at most; cleared
# when full). For the other planets only the last evaluation is kept (key: the body name): the last light-time
# iterations usually land on the same JD(TT) double, so the series need not be summed again.
_HELIO_CACHE = {}
_HELIO_CACHE_MAX = 1 << 19


def helioVsopFk5(name, jdTt):
    if name == "earth":
        r = _HELIO_CACHE.get(jdTt)
        if r is None:
            r = _helioVsopFk5(2, jdTt)
            if len(_HELIO_CACHE) >= _HELIO_CACHE_MAX:
                _HELIO_CACHE.clear()
            _HELIO_CACHE[jdTt] = r
        return [r[0], r[1], r[2]]
    last = _HELIO_CACHE.get(name)
    if last is not None and last[0] == jdTt:
        r = last[1]
    else:
        r = _helioVsopFk5(_VSOP_IDX.get(name, -1), jdTt)
        _HELIO_CACHE[name] = (jdTt, r)
    return [r[0], r[1], r[2]]


def _helioVsopFk5(planetIndex, jdTt):
    L, B, R = vsopLBR(planetIndex, jdTt)
    c = vsopToFk5(L * RAD, B * RAD, jdTt)
    return tuple(sph2vec(c["lon"], c["lat"], R))


def helio(name, jdTt):
    """Heliocentric ecliptic-of-date vector (AU) of a planet/small body. Returns {"v", "approx"}."""
    if name in _VSOP_IDX:
        return {"v": helioVsopFk5(name, jdTt), "approx": False}
    last = _HELIO_CACHE.get(name)  # last evaluation of this small body (see _HELIO_CACHE)
    if last is not None and last[0] == jdTt:
        v, approx = last[1], last[2]
    else:
        r = smallBodyHelioJ2000(name, jdTt)
        v, approx = tuple(precessEclipticJ2000ToDate(r["v"], jdTt)), not r["inRange"]
        _HELIO_CACHE[name] = (jdTt, v, approx)
    return {"v": [v[0], v[1], v[2]], "approx": approx}


def earthHelio(jdTt):
    return helioVsopFk5("earth", jdTt)


def moonVector(jdTt):
    """Geocentric GEOMETRIC Moon vector, km, mean ecliptic/equinox of date (no light-time, no nutation)."""
    return moonGeocentric(jdTt)


def apparentLonLat(body, jdTt):
    """Apparent geocentric ecliptic coordinates (no speed). Longitude includes nutation.
    Returns {"lon", "lat", "dist", "approx"}."""
    nut = nutation(jdTt)["dpsi"]
    if body == "moon":
        tau = 0; g = moonGeocentric(jdTt)
        for _ in range(2):
            tau = vlen(g) / AU_KM * LIGHT_TIME_DAYS_PER_AU; g = moonGeocentric(jdTt - tau)
        s = vec2sph(g)
        return {"lon": norm360(s["lon"] + nut), "lat": s["lat"], "dist": s["r"] / AU_KM, "approx": False}
    if body == "meanNode" or body == "trueNode" or body == "meanLilith" or body == "oscLilith":
        r = lunarPoint(body, jdTt)
        r["dist"] = 0; r["approx"] = False
        return r
    E = earthHelio(jdTt)
    dt = 0.005
    vE = vscale(vsub(earthHelio(jdTt + dt), earthHelio(jdTt - dt)), 1 / (2 * dt))  # AU/day
    approx = False
    if body == "sun":
        geo = vscale(E, -1)
    else:
        tau = 0; h = helio(body, jdTt)
        geo = vsub(h["v"], E)
        for _ in range(3):
            tau = vlen(geo) * LIGHT_TIME_DAYS_PER_AU
            h = helio(body, jdTt - tau)
            geo = vsub(h["v"], E)
        approx = h["approx"]
    # annual aberration (first order, classical)
    d = vlen(geo)
    app = vadd(geo, vscale(vE, d * LIGHT_TIME_DAYS_PER_AU))
    s = vec2sph(app)
    return {"lon": norm360(s["lon"] + nut), "lat": s["lat"], "dist": d, "approx": approx}


def lunarPoint(body, jdTt):
    """Lunar nodes and Black Moon Lilith (apparent: include nutation). Returns {"lon", "lat"}."""
    T = (jdTt - J2000) / 36525
    nut = nutation(jdTt)["dpsi"]
    if body == "meanNode":
        om = 125.0445479 - 1934.1362891 * T + 0.0020754 * T * T + T ** 3 / 467441 - T ** 4 / 60616000
        return {"lon": norm360(om + nut), "lat": 0}
    if body == "meanLilith":
        # mean lunar apogee = mean perigee + 180 (Chapront/Meeus 47; matches common "mean Black Moon")
        # The apogee lies on the inclined lunar orbit: project it onto the ecliptic (as the Swiss Ephemeris does).
        per = 83.3532465 + 4069.0137287 * T - 0.01032 * T * T - T ** 3 / 80053 + T ** 4 / 18999000
        om = 125.0445479 - 1934.1362891 * T + 0.0020754 * T * T + T ** 3 / 467441 - T ** 4 / 60616000
        u = (per + 180 - om) * DEG; inc = 5.1453964 * DEG
        lon = om + _atan2(_cos(inc) * _sin(u), _cos(u)) * RAD
        lat = _asin(_sin(inc) * _sin(u)) * RAD
        return {"lon": norm360(lon + nut), "lat": lat}
    # osculating elements from geometric position/velocity
    h = 0.01
    r = moonGeocentric(jdTt)
    v = vscale(vsub(moonGeocentric(jdTt + h), moonGeocentric(jdTt - h)), 1 / (2 * h))  # km/day
    hv = vcross(r, v)
    if body == "trueNode":
        return {"lon": norm360(_atan2(hv[0], -hv[1]) * RAD + nut), "lat": 0}
    # osculating apogee: opposite of the eccentricity vector, mu = GM(Earth+Moon)
    mu = 403503.2357 * 86400 * 86400  # km^3/day^2
    rl = vlen(r)
    ev = vsub(vscale(vcross(v, hv), 1 / mu), vscale(r, 1 / rl))
    s = vec2sph(vscale(ev, -1))
    return {"lon": norm360(s["lon"] + nut), "lat": s["lat"]}


def position(body, jd, isTt=False):
    """Full apparent position with speeds, RA/Dec. jd is UT unless isTt is true.
    Keys: lon, lat, dist, speed, speedLat, speedDist, ra, dec, retrograde[, approx]."""
    jdTt = jd if isTt else ttFromUt(jd)
    p0 = apparentLonLat(body, jdTt)
    h = 0.02 if body == "moon" else 0.1
    pm = apparentLonLat(body, jdTt - h); pp = apparentLonLat(body, jdTt + h)
    speed = norm180(pp["lon"] - pm["lon"]) / (2 * h)
    eps = meanObliquity(jdTt) + nutation(jdTt)["deps"]
    eq = eclToEq(p0["lon"], p0["lat"], eps)
    out = {
        "lon": p0["lon"], "lat": p0["lat"], "dist": p0["dist"],
        "speed": speed, "speedLat": (pp["lat"] - pm["lat"]) / (2 * h), "speedDist": (pp["dist"] - pm["dist"]) / (2 * h),
        "ra": eq["ra"], "dec": eq["dec"], "retrograde": speed < 0,
    }
    if p0["approx"]:
        out["approx"] = True
    return out


def lonAt(body, jdTt):
    """Fast longitude only (for searches)."""
    return apparentLonLat(body, jdTt)["lon"]


def obliquity(jdTt):
    return meanObliquity(jdTt) + nutation(jdTt)["deps"]


DEG_ = DEG
