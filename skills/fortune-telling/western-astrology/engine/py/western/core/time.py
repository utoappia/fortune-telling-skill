# Calendar <-> Julian Day, Delta T, time zones, sidereal time.  Port of ts/src/core/time.ts.
import math as _m
import re
from datetime import datetime, timezone
from .math import norm360, J2000
from ..jscompat import js_round, pad_start, UNDEF

floor = _m.floor


def julianDay(year, month, day, hour=0, gregorian=None):
    """Julian Day from calendar date. Gregorian from 1582-10-15, Julian before (like most astrology software)."""
    greg = gregorian if gregorian is not None else (year > 1582 or (year == 1582 and (month > 10 or (month == 10 and day >= 15))))
    y, m = year, month
    if m <= 2:
        y -= 1; m += 12
    b = 0
    if greg:
        a = floor(y / 100); b = 2 - a + floor(a / 4)
    return floor(365.25 * (y + 4716)) + floor(30.6001 * (m + 1)) + day + b - 1524.5 + hour / 24


def calendarFromJd(jd):
    """Calendar date (Gregorian after JD 2299160.5, else Julian) from JD. Returns a dict like the TS CalDate."""
    z = floor(jd + 0.5)
    f = jd + 0.5 - z
    a = z
    if z >= 2299161:
        al = floor((z - 1867216.25) / 36524.25); a = z + 1 + al - floor(al / 4)
    b = a + 1524; c = floor((b - 122.1) / 365.25); d = floor(365.25 * c); e = floor((b - d) / 30.6001)
    dayF = b - d - floor(30.6001 * e) + f
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    day = floor(dayF)
    secs = js_round((dayF - day) * 86400)
    hour = floor(secs / 3600); secs -= hour * 3600
    minute = floor(secs / 60); second = secs - minute * 60
    if hour == 24:
        return calendarFromJd(floor(jd - 0.5) + 1.5)  # rounding edge
    return {"year": year, "month": month, "day": day, "hour": hour, "minute": minute, "second": int(second)}


def isoFromJd(jd):
    c = calendarFromJd(jd)
    p = lambda n, w=2: pad_start(int(n), w, "0")
    y = "-" + p(-c["year"], 4) if c["year"] < 0 else p(c["year"], 4)
    return f"{y}-{p(c['month'])}-{p(c['day'])}T{p(c['hour'])}:{p(c['minute'])}:{p(c['second'])}Z"


# Delta T = TT - UT in seconds, by decimal year.
# - 720 BC to AD 2016: the cubic splines of Stephenson, Morrison & Hohenkerk (2016), Proc. R. Soc. A 472: 20160404,
#   Table S15 (2020 update). Rows: from, to, a3, a2, a1, a0; dT = ((a3 t + a2) t + a1) t + a0, t = (y - from) / (to - from).
# - 2016 to the last value: measured, IERS / USNO (deltat.data, 1 January each year, then 1 October 2026).
# - Outside: their long-term parabola -320 + 32.5 ((y - 1825) / 100)^2, reached through cubic bridges that match value
#   and slope: 1520-720 BC, and from the last measured value (with its slope over the past year) to AD 2800.
DT_S15 = [
    [-720, -100, 409.16, 776.247, -9999.586, 20371.848], [-100, 400, -503.433, 1303.151, -5822.27, 11557.668],
    [400, 1000, 1085.087, -298.291, -5671.519, 6535.116], [1000, 1150, -25.346, 184.811, -753.21, 1650.393],
    [1150, 1300, -24.641, 108.771, -459.628, 1056.647], [1300, 1500, -29.414, 61.953, -421.345, 681.149],
    [1500, 1600, 16.197, -6.572, -192.841, 292.343], [1600, 1650, 3.018, 10.505, -78.697, 109.127],
    [1650, 1720, -2.127, 38.333, -68.089, 43.952], [1720, 1800, -37.939, 41.731, 2.507, 12.068],
    [1800, 1810, 1.918, -1.126, -3.481, 18.367], [1810, 1820, -3.812, 4.629, 0.021, 15.678],
    [1820, 1830, 3.25, -6.806, -2.157, 16.516], [1830, 1840, -0.096, 2.944, -6.018, 10.804],
    [1840, 1850, -0.539, 2.658, -0.416, 7.634], [1850, 1855, -0.883, 0.261, 1.642, 9.338],
    [1855, 1860, 1.558, -2.389, -0.486, 10.357], [1860, 1865, -2.477, 2.284, -0.591, 9.04],
    [1865, 1870, 2.72, -5.148, -3.456, 8.255], [1870, 1875, -0.914, 3.011, -5.593, 2.371],
    [1875, 1880, -0.039, 0.269, -2.314, -1.126], [1880, 1885, 0.563, 0.152, -1.893, -3.21],
    [1885, 1890, -1.438, 1.842, 0.101, -4.388], [1890, 1895, 1.871, -2.474, -0.531, -3.884],
    [1895, 1900, -0.232, 3.138, 0.134, -5.017], [1900, 1905, -1.257, 2.443, 5.715, -1.977],
    [1905, 1910, 0.72, -1.329, 6.828, 4.923], [1910, 1915, -0.825, 0.831, 6.33, 11.142],
    [1915, 1920, 0.262, -1.643, 5.518, 17.479], [1920, 1925, 0.008, -0.856, 3.02, 21.617],
    [1925, 1930, 0.127, -0.831, 1.333, 23.789], [1930, 1935, 0.142, -0.449, 0.052, 24.418],
    [1935, 1940, 0.702, -0.022, -0.419, 24.164], [1940, 1945, -1.106, 2.086, 1.645, 24.426],
    [1945, 1950, 0.614, -1.232, 2.499, 27.05], [1950, 1953, -0.277, 0.22, 1.127, 28.932],
    [1953, 1956, 0.631, -0.61, 0.737, 30.002], [1956, 1959, -0.799, 1.282, 1.409, 30.76],
    [1959, 1962, 0.507, -1.115, 1.577, 32.652], [1962, 1965, 0.199, 0.406, 0.868, 33.621],
    [1965, 1968, -0.414, 1.002, 2.275, 35.093], [1968, 1971, 0.202, -0.242, 3.035, 37.956],
    [1971, 1974, -0.229, 0.364, 3.157, 40.951], [1974, 1977, 0.172, -0.323, 3.199, 44.244],
    [1977, 1980, -0.192, 0.193, 3.069, 47.291], [1980, 1983, 0.081, -0.384, 2.878, 50.361],
    [1983, 1986, -0.165, -0.14, 2.354, 52.936], [1986, 1989, 0.448, -0.637, 1.577, 54.984],
    [1989, 1992, -0.276, 0.708, 1.648, 56.373], [1992, 1995, 0.11, -0.121, 2.235, 58.453],
    [1995, 1998, -0.313, 0.21, 2.324, 60.678], [1998, 2001, 0.109, -0.729, 1.804, 62.898],
    [2001, 2004, 0.199, -0.402, 0.674, 64.083], [2004, 2007, -0.017, 0.194, 0.466, 64.553],
    [2007, 2010, -0.084, 0.144, 0.804, 65.197], [2010, 2013, 0.128, -0.109, 0.839, 66.061],
    [2013, 2016, -0.095, 0.277, 1.007, 66.92],
]
DT_OBS = [
    [2016, 68.109], [2017.0007, 68.5927], [2018, 68.9676], [2018.9993, 69.2202], [2019.9986, 69.3612],
    [2021.0007, 69.3594], [2022, 69.2945], [2022.9993, 69.2039], [2023.9986, 69.1752], [2025.0007, 69.1377],
    [2026, 69.1099], [2026.7474, 69.2065],
]
DT_END_SLOPE = 0.1157  # s per year over the last measured year
DT_LEFT, DT_RIGHT = -1520, 2800


def _dtParabola(y):
    u = (y - 1825) / 100; return -320 + 32.5 * u * u


def _dtParabolaSlope(y): return 0.65 * (y - 1825) / 100


def _hermite(x, x0, y0, m0, x1, y1, m1):
    """Cubic through (x0, y0) and (x1, y1) with slopes m0, m1."""
    w = x1 - x0; t = (x - x0) / w; t2 = t * t; t3 = t2 * t
    return y0 * (2 * t3 - 3 * t2 + 1) + m0 * w * (t3 - 2 * t2 + t) + y1 * (3 * t2 - 2 * t3) + m1 * w * (t3 - t2)


def deltaT(y):
    """Delta T = TT - UT in seconds (Stephenson, Morrison & Hohenkerk 2016 splines; IERS measured values; see above)."""
    n = len(DT_S15); last = DT_OBS[-1]
    if y < DT_S15[0][0]:
        if y < DT_LEFT:
            return _dtParabola(y)
        r = DT_S15[0]
        return _hermite(y, DT_LEFT, _dtParabola(DT_LEFT), _dtParabolaSlope(DT_LEFT), r[0], r[5], r[4] / (r[1] - r[0]))
    if y < DT_S15[n - 1][1]:
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi + 1) >> 1
            if DT_S15[mid][0] <= y:
                lo = mid
            else:
                hi = mid - 1
        r = DT_S15[lo]; t = (y - r[0]) / (r[1] - r[0])
        return ((r[2] * t + r[3]) * t + r[4]) * t + r[5]
    if y < last[0]:
        i = 1
        while y >= DT_OBS[i][0]:
            i += 1
        y0, v0 = DT_OBS[i - 1]; y1, v1 = DT_OBS[i]
        return v0 + (v1 - v0) * (y - y0) / (y1 - y0)
    if y < DT_RIGHT:
        return _hermite(y, last[0], last[1], DT_END_SLOPE, DT_RIGHT, _dtParabola(DT_RIGHT), _dtParabolaSlope(DT_RIGHT))
    return _dtParabola(y)


def decimalYearFromJd(jd): return 2000 + (jd - J2000) / 365.25
def ttFromUt(jdUt): return jdUt + deltaT(decimalYearFromJd(jdUt)) / 86400


def utFromTt(jdTt):
    ut = jdTt
    for _ in range(3):
        ut = jdTt - deltaT(decimalYearFromJd(ut)) / 86400
    return ut


def gmst(jdUt):
    """Greenwich mean sidereal time in degrees (IAU 1982) for JD(UT)."""
    t = (jdUt - J2000) / 36525
    return norm360(280.46061837 + 360.98564736629 * (jdUt - J2000) + 0.000387933 * t * t - t * t * t / 38710000)


# ------------------------------------------------------------------ time zones
def _days_from_civil(y, m, d):
    """Days since 1970-01-01 in the proleptic Gregorian calendar (any year), like Date.UTC."""
    y -= m <= 2
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


_ZONES = {}
_MIN_MS = -62135596800000 + 86400000 * 2      # 0001-01-03: datetime's range (keeps local time representable)
_MAX_MS = 253402300799000 - 86400000 * 2      # 9999-12-29


def _zone(name):
    z = _ZONES.get(name)
    if z is None:
        from zoneinfo import ZoneInfo
        try:
            z = ZoneInfo(name)
        except Exception:
            raise ValueError(f"Invalid time zone specified: {name}")
        _ZONES[name] = z
    return z


# Zone rules newer than some tz databases still in use: British Columbia has kept UTC-7 all year since
# 2026-03-08 10:00 UTC (BC Reg. 20/2026); a database from before that change would give UTC-8 each winter.
_BC_ZONES = ("America/Vancouver", "Canada/Pacific")
_BC_FROM_MS = 1772964000000


def zoneOffsetMinutes(zone, utcMs):
    """UTC offset (minutes east of Greenwich) of an IANA zone at a UTC instant (ms). Uses the tz database (zoneinfo).
    Like the TS version (Intl, whole seconds), the offset may be fractional for LMT offsets with seconds."""
    if zone in _BC_ZONES and utcMs >= _BC_FROM_MS:
        _zone(zone)
        return -420
    z = _zone(zone)
    sec = floor(utcMs / 1000)
    sec = min(max(sec, _MIN_MS // 1000), _MAX_MS // 1000)  # outside datetime's range: nearest supported instant
    dt = datetime.fromtimestamp(sec, tz=timezone.utc).astimezone(z)
    off = dt.utcoffset()
    return off.days * 1440 + off.seconds / 60 if off.seconds % 60 else off.days * 1440 + off.seconds // 60


def localToJdUt(year, month, day, hour, minute, second, tz, lonEast=0):
    """Local civil time -> JD(UT). tz: IANA name, a fixed offset like "+05:30" / "-4" / "UTC", or "LMT" (needs lon).
    Returns {"jdUt", "offsetMinutes", "note"} (note may be UNDEF)."""
    localHours = hour + minute / 60 + second / 3600
    fixed = parseFixedOffset(tz)
    if fixed is not None or tz.upper() == "LMT":
        off = fixed if fixed is not None else lonEast * 4  # LMT: 4 min per degree
        jd = julianDay(year, month, day, localHours) - off / 1440
        return {"jdUt": jd, "offsetMinutes": off, "note": "Local Mean Time from longitude" if fixed is None else UNDEF}
    # the tz database uses the proleptic Gregorian calendar; dates before 1582-10-15 are Julian (as in julianDay)
    calShift = julianDay(year, month, day, 0) - (_days_from_civil(year, month, day) + 2440587.5)
    naive = (_days_from_civil(year, month, day) * 86400 + hour * 3600 + minute * 60 + floor(second)) * 1000 + js_round(_m.fmod(second, 1) * 1000)
    off = zoneOffsetMinutes(tz, naive)
    off2 = zoneOffsetMinutes(tz, naive - off * 60000)
    note = UNDEF
    if off2 != off:
        off3 = zoneOffsetMinutes(tz, naive - off2 * 60000)
        if off3 == off2:
            off = off2
        else:
            note = "local time falls in a DST gap/overlap; earlier offset used"
    utcMs = naive - js_round(off * 60000)
    jdUt = utcMs / 86400000 + 2440587.5 + calShift
    off = js_round(off)
    return {"jdUt": jdUt, "offsetMinutes": off, "note": note}


def zoneOffsetAt(jdUt, tz, lonEast=0):
    """UTC offset (whole minutes) of a zone at an instant: IANA name, fixed "+08:00"/"UTC", or "LMT" (from longitude)."""
    fx = parseFixedOffset(tz)
    if fx is not None:
        return fx
    if tz.upper() == "LMT":
        return js_round(lonEast * 4)
    return js_round(zoneOffsetMinutes(tz, (jdUt - 2440587.5) * 86400000))


_FIX = re.compile(r"^(?:UTC|GMT)?([+-])(\d{1,2})(?::?(\d{2}))?$")


def parseFixedOffset(tz):
    s = tz.strip().upper()
    if s in ("UTC", "UT", "GMT", "Z"):
        return 0
    m = _FIX.match(s)
    if not m:
        return None
    v = int(m.group(2)) * 60 + int(m.group(3) or 0)
    return -v if m.group(1) == "-" else v
