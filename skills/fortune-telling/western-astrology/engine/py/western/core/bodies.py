# Raw theories: VSOP87D planets, ELP/MPP02 Moon, osculating-element small bodies.  Port of ts/src/core/bodies.ts.
# Speed: the series are compiled at import time into straight-line Python functions with the coefficients as
# constants (no loop, no tuple unpacking: ~20% faster than a loop). Each term is the same expression as in TS,
# `s += A * cos(B + C * T)`, summed left to right in the same order, so the doubles are identical.
import math as _m
from math import sin as _sin, cos as _cos, sqrt as _sqrt
from .math import J2000, ARCSEC, DEG
from ..data.vsop87d import VSOP_INDEX, VSOP_TERMS
from ..data.elp import ELP_W1, ELP_INDEX, ELP_TERMS
from ..data.smallbodies import SB_META, SB_PLUTO, SB_CHIRON, SB_CERES, SB_PALLAS, SB_JUNO, SB_VESTA, SB_ERIS
from .frames import precessEclipticJ2000ToDate

VSOP_PLANETS = ["mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"]


def _split_vsop():
    out = []
    for planet in range(len(VSOP_PLANETS)):
        pl = []
        for v in range(3):
            ser = []
            for p in range(6):
                k = (planet * 18 + v * 6 + p) * 2
                off = VSOP_INDEX[k] * 3; n = VSOP_INDEX[k + 1]
                blk = VSOP_TERMS[off:off + n * 3]
                ser.append(tuple(zip(blk[0::3], blk[1::3], blk[2::3])))
            pl.append(tuple(ser))
        out.append(tuple(pl))
    return tuple(out)


_VSOP = _split_vsop()


_CHUNK = 40  # terms per statement: `s = s + t1 + t2 + ...` is ((s + t1) + t2) + ..., the TS order


def _num(x):
    return repr(float(x))  # shortest repr: round-trips to the same double


def _compile(name, src, fn):
    ns = {"cos": _cos, "sin": _sin}
    exec(compile(src, "<western.core.bodies:%s>" % name, "exec"), ns)
    return ns[fn]


def _series_src(series, term, acc):
    """Source lines summing a list of power-series blocks: per block s = sum of terms, acc += s * tp; tp *= T."""
    L = ["    %s = 0; tp = 1" % acc]
    for rows in series:
        terms = [term(r) for r in rows]
        if not terms:
            L.append("    s = 0")
        for i in range(0, len(terms), _CHUNK):
            L.append("    s = %s + %s" % ("0" if i == 0 else "s", " + ".join(terms[i:i + _CHUNK])))
        L.append("    %s += s * tp; tp *= T" % acc)
    return L


def _gen_vsop(pi):
    term = lambda r: "%s * cos(%s + %s * T)" % (_num(r[0]), _num(r[1]), _num(r[2]))
    L = ["def f(T, cos=cos):"]
    for v, series in enumerate(_VSOP[pi]):
        L += _series_src(series, term, "v%d" % v)
    L.append("    return [v0, v1, v2]")
    return _compile("vsop%d" % pi, "\n".join(L), "f")


_VSOP_FN = tuple(_gen_vsop(i) for i in range(len(VSOP_PLANETS)))


def vsopLBR(planetIndex, jdTt):
    """Heliocentric L, B (radians) and R (AU), dynamical ecliptic & equinox of date, JD(TT)."""
    return _VSOP_FN[planetIndex]((jdTt - J2000) / 365250)


def _split_elp():
    out = []
    for v in range(3):
        ser = []
        for p in range(4):
            k = (v * 4 + p) * 2
            off = ELP_INDEX[k] * 6; n = ELP_INDEX[k + 1]
            blk = ELP_TERMS[off:off + n * 6]
            ser.append(tuple(zip(*(blk[c::6] for c in range(6)))))
        out.append(tuple(ser))
    return tuple(out)


_ELP = _split_elp()


def _gen_elp():
    def term(r):
        # a * sin(p0 + T * (p1 + T * (p2 + T * (p3 + T * p4)))), with trailing zero coefficients dropped: T * 0 is +-0
        # and p + (+-0) == p for the highest nonzero p below them (97 terms have p2 = p3 = p4 = 0). Exact.
        a, p = r[0], list(r[1:])
        while len(p) > 1 and p[-1] == 0 and any(x != 0 for x in p[:-1]):
            p.pop()
        inner = _num(p[-1])
        for x in reversed(p[:-1]):
            inner = "%s + T * %s" % (_num(x), inner if " " not in inner else "(" + inner + ")")
        return "%s * sin(%s)" % (_num(a), inner)

    L = ["def f(T, sin=sin):"]
    for v, series in enumerate(_ELP):
        L += _series_src(series, term, "v%d" % v)
    L.append("    return [v0, v1, v2]")
    return _compile("elp", "\n".join(L), "f")


_ELP_FN = _gen_elp()
_MOON_CACHE = {}


def moonGeocentric(jdTt):
    """Geocentric Moon, ELP/MPP02: rectangular coordinates (km) referred to the mean ecliptic and equinox of DATE.
    Series give coordinates on the mean ecliptic of date from the inertial departure point; we rotate to the
    J2000 inertial frame with Laskar's P,Q (as in the ELP/MPP02 documentation) and then precess to date."""
    r = _MOON_CACHE.get(jdTt)
    if r is None:
        r = _moonGeocentric(jdTt)
        if len(_MOON_CACHE) > 4096:
            _MOON_CACHE.clear()
        _MOON_CACHE[jdTt] = r
    return [r[0], r[1], r[2]]


def _moonGeocentric(jdTt):
    T = (jdTt - J2000) / 36525
    sums = _ELP_FN(T)  # per coordinate: total += (sum of A*sin(phi0 + T*(phi1 + ...))) * T^p, p = 0..3
    W1 = ELP_W1[0] + T * (ELP_W1[1] + T * (ELP_W1[2] + T * (ELP_W1[3] + T * ELP_W1[4])))
    L = W1 + sums[0] * ARCSEC; B = sums[1] * ARCSEC; R = sums[2]
    x = R * _cos(L) * _cos(B); y = R * _sin(L) * _cos(B); z = R * _sin(B)
    P = T * (0.10180391e-4 + T * (0.47020439e-6 + T * (-0.5417367e-9 + T * (-0.2507948e-11 + T * 0.463486e-14))))
    Q = T * (-0.113469002e-3 + T * (0.12372674e-6 + T * (0.1265417e-8 + T * (-0.1371808e-11 + T * -0.320334e-14))))
    sq = _sqrt(1 - P * P - Q * Q)
    j2000 = [
        (1 - 2 * P * P) * x + 2 * P * Q * y + 2 * P * sq * z,
        2 * P * Q * x + (1 - 2 * Q * Q) * y - 2 * Q * sq * z,
        -2 * P * sq * x + 2 * Q * sq * y + (1 - 2 * P * P - 2 * Q * Q) * z,
    ]
    return tuple(precessEclipticJ2000ToDate(j2000, jdTt))


# ------------------------------------------------------------------ small bodies
SB_ROWS = {
    "pluto": SB_PLUTO, "chiron": SB_CHIRON, "ceres": SB_CERES, "pallas": SB_PALLAS, "juno": SB_JUNO, "vesta": SB_VESTA, "eris": SB_ERIS,
}
SMALL_BODIES = list(SB_ROWS.keys())


def keplerPosition(rows, row, epoch, t):
    o = row * 7
    e = rows[o]; q = rows[o + 1]; inc = rows[o + 2] * DEG; node = rows[o + 3] * DEG; w = rows[o + 4] * DEG
    M = (rows[o + 5] + rows[o + 6] * (t - epoch)) * DEG
    a = q / (1 - e)
    E = M + e * _sin(M)
    for _ in range(30):
        dE = (E - e * _sin(E) - M) / (1 - e * _cos(E))
        E -= dE
        if abs(dE) < 1e-14:
            break
    xv = a * (_cos(E) - e); yv = a * _sqrt(1 - e * e) * _sin(E)
    cO = _cos(node); sO = _sin(node); ci = _cos(inc); si = _sin(inc); cw = _cos(w); sw = _sin(w)
    return [
        (cO * cw - sO * sw * ci) * xv + (-cO * sw - sO * cw * ci) * yv,
        (sO * cw + cO * sw * ci) * xv + (-sO * sw + cO * cw * ci) * yv,
        sw * si * xv + cw * si * yv,
    ]


_SB_META_BY_NAME = {}
for _m_ in SB_META:
    _SB_META_BY_NAME.setdefault(_m_["name"], _m_)  # first match, like Array.find
del _m_


def smallBodyHelioJ2000(name, jdTt):
    """Heliocentric position (AU) on the J2000 ecliptic. `inRange` false when extrapolating outside the table (Pluto 1002 BC-AD 3002, the others 1600-2500).
    Returns {"v": [x, y, z], "inRange": bool}."""
    meta = _SB_META_BY_NAME.get(name)
    rows = SB_ROWS.get(name)
    if not meta or not rows:
        raise ValueError("unknown small body " + str(name))
    f = (jdTt - meta["jd0"]) / meta["step"]
    k = _m.floor(f)
    inRange = k >= 0 and k < meta["count"] - 1
    if not inRange:
        r = max(0, min(meta["count"] - 1, k))
        return {"v": keplerPosition(rows, r, meta["jd0"] + r * meta["step"], jdTt), "inRange": inRange}
    # 4-point Lagrange blend of two-body propagations from neighbouring osculating epochs
    k = max(1, min(meta["count"] - 3, k))
    idx = [k - 1, k, k + 1, k + 2]
    out = [0, 0, 0]
    for a in range(4):
        L = 1
        for b in range(4):
            if b != a:
                L *= (f - idx[b]) / (idx[a] - idx[b])
        p = keplerPosition(rows, idx[a], meta["jd0"] + idx[a] * meta["step"], jdTt)
        out[0] += L * p[0]; out[1] += L * p[1]; out[2] += L * p[2]
    return {"v": out, "inRange": inRange}
