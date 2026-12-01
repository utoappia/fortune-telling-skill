# Basic angle helpers. All public angles are in DEGREES unless the name ends in "Rad".  Port of ts/src/core/math.ts.
import math as _m
from ..jscompat import js_round, pad_start, js_hypot

DEG = _m.pi / 180
RAD = 180 / _m.pi
ARCSEC = DEG / 3600
J2000 = 2451545.0
AU_KM = 149597870.7
C_AU_PER_DAY = 173.1446326846693  # speed of light
LIGHT_TIME_DAYS_PER_AU = 1 / C_AU_PER_DAY


def norm360(x):
    r = _m.fmod(x, 360)
    return r + 360 if r < 0 else r


def norm180(x):
    r = norm360(x)
    return r - 360 if r > 180 else r


def normRad(x):
    t = 2 * _m.pi
    r = _m.fmod(x, t)
    return r + t if r < 0 else r


def sind(x): return _m.sin(x * DEG)
def cosd(x): return _m.cos(x * DEG)
def tand(x): return _m.tan(x * DEG)
def asind(x): return _m.asin(max(-1, min(1, x))) * RAD
def acosd(x): return _m.acos(max(-1, min(1, x))) * RAD
def atand(x): return _m.atan(x) * RAD
def atan2d(y, x): return _m.atan2(y, x) * RAD


def angDiff(a, b):
    """Signed shortest difference a-b in (-180,180]."""
    return norm180(a - b)


def separation(a, b):
    """Unsigned separation in [0,180]."""
    return abs(norm180(a - b))


def midpoint(a, b):
    """Midpoint on the shorter arc."""
    return norm360(b + norm180(a - b) / 2)


def sph2vec(lonDeg, latDeg, r):
    cl = cosd(latDeg)
    return [r * cl * cosd(lonDeg), r * cl * sind(lonDeg), r * sind(latDeg)]


def vec2sph(v):
    r = js_hypot(v[0], v[1], v[2])
    return {"lon": norm360(atan2d(v[1], v[0])), "lat": asind(v[2] / r), "r": r}


def vsub(a, b): return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
def vadd(a, b): return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]
def vscale(a, k): return [a[0] * k, a[1] * k, a[2] * k]
def vdot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def vcross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def vlen(a): return js_hypot(a[0], a[1], a[2])


SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]


def fmtLon(lon):
    """Format a longitude as e.g. 15°07'23" Leo"""
    l = norm360(lon)
    s = _m.floor(l / 30)
    d = l - s * 30
    deg = _m.floor(d); d = (d - deg) * 60
    mn = _m.floor(d); sec = js_round((d - mn) * 60)
    if sec == 60: sec = 0; mn += 1
    if mn == 60: mn = 0; deg += 1
    if deg == 30: return fmtLon(_m.ceil(l / 30) * 30 + 1e-9)
    return f"{deg}°{pad_start(int(mn), 2, '0')}'{pad_start(int(sec), 2, '0')}\" {SIGNS[s]}"


def round(x, n=6):  # noqa: A001 - mirrors the TS name
    k = 10 ** n
    return js_round(x * k) / k
