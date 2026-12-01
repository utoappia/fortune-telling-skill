# Obliquity, nutation (IAU 1980), precession, and coordinate transforms.  Port of ts/src/core/frames.ts.
import math as _m
from math import sin as _sin, cos as _cos, atan2 as _atan2
from .math import DEG, RAD, ARCSEC, J2000, norm360, sind, cosd, asind, atan2d
from ..jscompat import js_hypot as _hypot
from ..data.nutation import NUT_TERMS


def _asin(x):
    """Math.asin: NaN outside [-1, 1] (Python raises)."""
    return _m.asin(x) if -1 <= x <= 1 else _m.nan


def meanObliquity(jdTt):
    """Mean obliquity of the ecliptic (IAU 1980 / Lieske), degrees, JD(TT)."""
    t = (jdTt - J2000) / 36525
    return 23.439291111111 + (-46.815 * t - 0.00059 * t * t + 0.001813 * t * t * t) / 3600


# NUT_TERMS split into rows of 9 once: D, M, Mp, F, O multipliers, dpsi0, dpsi1, deps0, deps1
_NROWS = tuple(zip(*(NUT_TERMS[k::9] for k in range(9))))
# nutation by JD(TT), stored as complex(dpsi, deps) (exact, and a third of the memory of a tuple); large because
# searches over several bodies walk the same time grid (524,288 entries, ~45 MB at most; cleared when full)
_NUT_CACHE = {}
_NUT_CACHE_MAX = 1 << 19


def _gen_nutation():
    """Straight-line nutation series (compiled once). Exact simplifications only, so the doubles are unchanged:
    a 0 multiplier in the argument contributes +-0, which never changes a sum that is or becomes nonzero
    (every argument has a nonzero multiplier); `(s0 + 0 * t)` is `s0` for s0 != 0; a term whose two amplitudes are 0
    adds +-0 to a nonzero sum. Every sin/cos call of the TS loop is still made, in the same order."""
    L = ["def f(t, D, M, Mp, F, O, sin=sin, cos=cos):", "    dpsi = 0; deps = 0"]
    for row in _NROWS:
        mult, (s0, s1, c0, c1) = row[:5], row[5:]
        parts = ["%s * %s" % (repr(float(m)), x) for m, x in zip(mult, ("D", "M", "Mp", "F", "O")) if m != 0]
        L.append("    arg = " + " + ".join(parts))
        for acc, fn, a0, a1 in (("dpsi", "sin", s0, s1), ("deps", "cos", c0, c1)):
            if a1 != 0:
                L.append("    %s += (%s + %s * t) * %s(arg)" % (acc, repr(float(a0)), repr(float(a1)), fn))
            elif a0 != 0:
                L.append("    %s += %s * %s(arg)" % (acc, repr(float(a0)), fn))
            else:
                L.append("    %s(arg)" % fn)  # amplitude 0: no contribution (call kept so the call sequence matches TS)
    L.append("    return (dpsi * 0.0001 / 3600, deps * 0.0001 / 3600)")
    ns = {"sin": _sin, "cos": _cos}
    exec(compile("\n".join(L), "<western.core.frames:nutation>", "exec"), ns)
    return ns["f"]


_NUT_FN = _gen_nutation()


def nutation(jdTt):
    """Nutation in longitude and obliquity (degrees), IAU 1980 theory, JD(TT). Returns {"dpsi", "deps"}."""
    r = _NUT_CACHE.get(jdTt)
    if r is None:
        dpsi, deps = _nutation(jdTt)
        r = complex(dpsi, deps)
        if len(_NUT_CACHE) >= _NUT_CACHE_MAX:
            _NUT_CACHE.clear()
        _NUT_CACHE[jdTt] = r
    return {"dpsi": r.real, "deps": r.imag}


def _nutation(jdTt):
    t = (jdTt - J2000) / 36525
    D = (297.85036 + 445267.111480 * t - 0.0019142 * t * t + t ** 3 / 189474) * DEG
    M = (357.52772 + 35999.050340 * t - 0.0001603 * t * t - t ** 3 / 300000) * DEG
    Mp = (134.96298 + 477198.867398 * t + 0.0086972 * t * t + t ** 3 / 56250) * DEG
    F = (93.27191 + 483202.017538 * t - 0.0036825 * t * t + t ** 3 / 327270) * DEG
    O = (125.04452 - 1934.136261 * t + 0.0020708 * t * t + t ** 3 / 450000) * DEG
    return _NUT_FN(t, D, M, Mp, F, O)


def trueObliquity(jdTt):
    return meanObliquity(jdTt) + nutation(jdTt)["deps"]


def precessEclipticJ2000ToDate(v, jdTt):
    """Precess ecliptic coordinates from the J2000 ecliptic/equinox to the mean ecliptic/equinox of date
    (Lieske 1977 / Meeus eq. 21.5 with epoch J2000). Works on vectors."""
    t = (jdTt - J2000) / 36525
    eta = (47.0029 * t - 0.03302 * t * t + 0.00006 * t ** 3) * ARCSEC
    Pi = 174.876384 * DEG + (-869.8089 * t + 0.03536 * t * t) * ARCSEC
    p = (5029.0966 * t + 1.11113 * t * t - 0.000006 * t ** 3) * ARCSEC
    r = _hypot(v[0], v[1], v[2])
    l0 = _atan2(v[1], v[0]); b0 = _asin(v[2] / r)
    A = _cos(eta) * _cos(b0) * _sin(Pi - l0) - _sin(eta) * _sin(b0)
    B = _cos(b0) * _cos(Pi - l0)
    C = _cos(eta) * _sin(b0) + _sin(eta) * _cos(b0) * _sin(Pi - l0)
    l = p + Pi - _atan2(A, B); b = _m.asin(max(-1, min(1, C)))
    return [r * _cos(b) * _cos(l), r * _cos(b) * _sin(l), r * _sin(b)]


def precessEquatorialJ2000ToDate(raDeg, decDeg, jdTt):
    """Precess equatorial (RA,Dec) J2000 -> mean equator/equinox of date (Lieske, Meeus 21.2-21.4)."""
    t = (jdTt - J2000) / 36525
    zeta = (2306.2181 * t + 0.30188 * t * t + 0.017998 * t ** 3) * ARCSEC
    z = (2306.2181 * t + 1.09468 * t * t + 0.018203 * t ** 3) * ARCSEC
    theta = (2004.3109 * t - 0.42665 * t * t - 0.041833 * t ** 3) * ARCSEC
    ra = raDeg * DEG; dec = decDeg * DEG
    A = _cos(dec) * _sin(ra + zeta)
    B = _cos(theta) * _cos(dec) * _cos(ra + zeta) - _sin(theta) * _sin(dec)
    C = _sin(theta) * _cos(dec) * _cos(ra + zeta) + _cos(theta) * _sin(dec)
    return {"ra": norm360((_atan2(A, B) + z) * RAD), "dec": _m.asin(max(-1, min(1, C))) * RAD}


def eclToEq(lon, lat, eps):
    """Ecliptic (lon,lat) -> equatorial (RA,Dec), obliquity eps, degrees."""
    ra = atan2d(sind(lon) * cosd(eps) - _m.tan(lat * DEG) * sind(eps), cosd(lon))
    dec = asind(sind(lat) * cosd(eps) + cosd(lat) * sind(eps) * sind(lon))
    return {"ra": norm360(ra), "dec": dec}


def eqToEcl(ra, dec, eps):
    """Equatorial -> ecliptic."""
    lon = atan2d(sind(ra) * cosd(eps) + _m.tan(dec * DEG) * sind(eps), cosd(ra))
    lat = asind(sind(dec) * cosd(eps) - cosd(dec) * sind(eps) * sind(ra))
    return {"lon": norm360(lon), "lat": lat}


def eqToHorizon(ra, dec, lstDeg, latDeg):
    """Horizontal coordinates: azimuth measured from NORTH through east (0..360), altitude."""
    H = (lstDeg - ra) * DEG; d = dec * DEG; f = latDeg * DEG
    alt = _asin(_sin(f) * _sin(d) + _cos(f) * _cos(d) * _cos(H)) * RAD
    az = _atan2(-_cos(d) * _sin(H), _sin(d) * _cos(f) - _cos(d) * _sin(f) * _cos(H)) * RAD
    return {"az": norm360(az), "alt": alt}


def vsopToFk5(lon, lat, jdTt):
    """FK5 correction for VSOP87 dynamical-frame longitudes/latitudes (Meeus 32.3), degrees."""
    t = (jdTt - J2000) / 36525
    lp = (lon - 1.397 * t - 0.00031 * t * t) * DEG
    dl = -0.09033 + 0.03916 * (_cos(lp) + _sin(lp)) * _m.tan(lat * DEG)
    db = 0.03916 * (_cos(lp) - _sin(lp))
    return {"lon": lon + dl / 3600, "lat": lat + db / 3600}
