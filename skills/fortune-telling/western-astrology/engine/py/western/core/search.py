# Generic event search: zero crossings of angle-difference functions.  Port of ts/src/core/search.ts.
import math as _m
from .math import norm180


def _div(x, y):
    """JavaScript x / y (Python raises on division by zero)."""
    try:
        return x / y
    except ZeroDivisionError:
        if x != x or x == 0:
            return _m.nan
        return _m.copysign(_m.inf, x) * _m.copysign(1.0, y)


def refine(f, a, b, tol=1e-7):
    """Refine a root of f between a and b where f(a), f(b) have opposite signs (bisection + secant)."""
    fa = f(a); fb = f(b)
    i = 0
    while i < 100 and b - a > tol:
        m = a - _div(fa * (b - a), fb - fa)  # secant
        if not (m > a and m < b) or i % 3 == 2:
            m = (a + b) / 2  # fall back to bisection periodically
        fm = f(m)
        if fm == 0:
            return m
        if (fm < 0) == (fa < 0):
            a = m; fa = fm
        else:
            b = m; fb = fm
        i += 1
    return (a + b) / 2


def _min(a, b):
    """Math.min for two numbers (NaN-propagating)."""
    if a != a or b != b:
        return _m.nan
    return b if b < a else a


def angleCrossings(g, target, start, end, step):
    """Find all t in [start,end] where the angle function g(t) (degrees, any range) crosses `target`.
    g is wrapped to (-180,180] relative to target; jumps across +-180 are ignored."""
    f = lambda t: norm180(g(t) - target)
    out = []
    t0 = start; f0 = f(t0)
    while t0 < end:
        t1 = _min(end, t0 + step); f1 = f(t1)
        if f0 == 0:
            out.append(t0)
        elif (f0 < 0) != (f1 < 0) and abs(f0 - f1) < 180:
            out.append(refine(f, t0, t1))
        t0 = t1; f0 = f1
    return out


def scalarCrossings(f, start, end, step):
    """Find all sign changes of a smooth scalar function (e.g. speed for stations)."""
    out = []
    t0 = start; f0 = f(t0)
    while t0 < end:
        t1 = _min(end, t0 + step); f1 = f(t1)
        if (f0 < 0) != (f1 < 0):
            out.append(refine(f, t0, t1))
        t0 = t1; f0 = f1
    return out


def nextCrossing(g, target, start, step, maxDays):
    """Next time after `start` when g crosses target (searching forward up to maxDays). None when not found."""
    f = lambda t: norm180(g(t) - target)
    t0 = start; f0 = f(t0)
    t = start + step
    while t <= start + maxDays + step:
        f1 = f(t)
        if (f0 < 0) != (f1 < 0) and abs(f0 - f1) < 180:
            return refine(f, t0, t)
        t0 = t; f0 = f1
        t += step
    return None
