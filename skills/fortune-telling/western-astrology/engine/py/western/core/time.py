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


# Observed Delta T (s) at the start of each year 1955..2025 every 5 y (IERS / USNO), then extrapolated.
DT_OBS = [
    [1955, 31.1], [1960, 33.15], [1965, 35.73], [1970, 40.18], [1975, 45.48], [1980, 50.54], [1985, 54.34],
    [1990, 56.86], [1995, 60.78], [2000, 63.83], [2005, 64.69], [2010, 66.07], [2015, 67.64], [2020, 69.36], [2025, 69.1],
]


def deltaT(year):
    """Delta T = TT - UT in seconds (Espenak & Meeus 2006 polynomials, observed values 1955-2025)."""
    y = year
    if 1955 <= y <= 2025:
        for i in range(len(DT_OBS) - 1):
            y0, v0 = DT_OBS[i]; y1, v1 = DT_OBS[i + 1]
            if y <= y1:
                return v0 + (v1 - v0) * (y - y0) / (y1 - y0)
    if 2025 < y <= 2050:
        return 69.1 + (93.0 - 69.1) * (y - 2025) / 25
    if 2050 < y <= 2150:
        u = (y - 1820) / 100; return -20 + 32 * u * u - 0.5628 * (2150 - y)
    if y > 2150:
        u = (y - 1820) / 100; return -20 + 32 * u * u
    if y < -500:
        u = (y - 1820) / 100; return -20 + 32 * u * u
    if y < 500:
        u = y / 100; return 10583.6 - 1014.41 * u + 33.78311 * u ** 2 - 5.952053 * u ** 3 - 0.1798452 * u ** 4 + 0.022174192 * u ** 5 + 0.0090316521 * u ** 6
    if y < 1600:
        u = (y - 1000) / 100; return 1574.2 - 556.01 * u + 71.23472 * u ** 2 + 0.319781 * u ** 3 - 0.8503463 * u ** 4 - 0.005050998 * u ** 5 + 0.0083572073 * u ** 6
    if y < 1700:
        t = y - 1600; return 120 - 0.9808 * t - 0.01532 * t ** 2 + t ** 3 / 7129
    if y < 1800:
        t = y - 1700; return 8.83 + 0.1603 * t - 0.0059285 * t ** 2 + 0.00013336 * t ** 3 - t ** 4 / 1174000
    if y < 1860:
        t = y - 1800; return 13.72 - 0.332447 * t + 0.0068612 * t ** 2 + 0.0041116 * t ** 3 - 0.00037436 * t ** 4 + 0.0000121272 * t ** 5 - 0.0000001699 * t ** 6 + 0.000000000875 * t ** 7
    if y < 1900:
        t = y - 1860; return 7.62 + 0.5737 * t - 0.251754 * t ** 2 + 0.01680668 * t ** 3 - 0.0004473624 * t ** 4 + t ** 5 / 233174
    if y < 1920:
        t = y - 1900; return -2.79 + 1.494119 * t - 0.0598939 * t ** 2 + 0.0061966 * t ** 3 - 0.000197 * t ** 4
    if y < 1941:
        t = y - 1920; return 21.20 + 0.84493 * t - 0.076100 * t ** 2 + 0.0020936 * t ** 3
    t = y - 1950; return 29.07 + 0.407 * t - t ** 2 / 233 + t ** 3 / 2547  # 1941..1955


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
    jdUt = utcMs / 86400000 + 2440587.5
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
