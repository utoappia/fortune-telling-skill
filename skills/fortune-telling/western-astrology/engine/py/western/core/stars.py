# Fixed stars: proper motion + precession + nutation + aberration -> apparent tropical longitude.
# Port of ts/src/core/stars.ts.
from .math import J2000, LIGHT_TIME_DAYS_PER_AU, cosd, sph2vec, vec2sph, vadd, vscale, vsub, norm360
from .frames import precessEquatorialJ2000ToDate, eqToEcl, meanObliquity, nutation
from .ephem import earthHelio
from ..data.stars import STARS


def _max(a, b):
    """Math.max for two numbers (NaN-propagating)."""
    if a != a or b != b:
        return float("nan")
    return b if b > a else a


def starPositions(jdTt):
    """List of {name, desig, lon, lat, ra, dec, mag}."""
    yrs = (jdTt - J2000) / 365.25
    eps0 = meanObliquity(jdTt); nut = nutation(jdTt)
    dt = 0.005
    vE = vscale(vsub(earthHelio(jdTt + dt), earthHelio(jdTt - dt)), 1 / (2 * dt))
    out = []
    for name, desig, ra0, dec0, pmra, pmdec, mag in STARS:
        dec1 = dec0 + pmdec * yrs / 3600
        ra1 = ra0 + (pmra * yrs / 3600) / _max(1e-9, cosd(dec0))
        eq = precessEquatorialJ2000ToDate(ra1, dec1, jdTt)
        ecl = eqToEcl(eq["ra"], eq["dec"], eps0)               # mean ecliptic of date
        u = sph2vec(ecl["lon"], ecl["lat"], 1)
        s = vec2sph(vadd(u, vscale(vE, LIGHT_TIME_DAYS_PER_AU)))  # annual aberration
        lon = norm360(s["lon"] + nut["dpsi"])
        out.append({"name": name, "desig": desig, "lon": lon, "lat": s["lat"], "ra": eq["ra"], "dec": eq["dec"], "mag": mag})
    return out
