# Calendar date ranges of periods (流年, 流月, 大運, 紫微 大限/流年/流月) for time-frame readings.  Port of ts/src/periods.ts.
# A period that begins at an exact instant starts on the local civil date (period time zone) containing that instant; it ends on
# the day before the next period's start date.
from western.core.time import zoneOffsetAt, isoFromJd, calendarFromJd, julianDay, parseFixedOffset, zoneOffsetMinutes

DAY_RULE = "a period starts on the local date containing its exact start instant; that whole day belongs to the new period; end = the day before the next start"


def _pad(n, w=2):
    return str(n).rjust(w, "0")


def localIso(jd, z):
    """ISO local time with offset (2026-02-04T04:02:05+08:00) of a JD(UT) in the period zone z = {"tz", "lon"}."""
    off = int(zoneOffsetAt(jd, z["tz"], z["lon"]))
    s = isoFromJd(jd + off / 1440)
    a = abs(off)
    return s[:len(s) - 1] + ("-" if off < 0 else "+") + _pad(a // 60) + ":" + _pad(a % 60)


def ymdOf(D):
    """YYYY-MM-DD of a day number (JD at noon of the civil date)."""
    c = calendarFromJd(D)
    return f"{_pad(c['year'], 4)}-{_pad(c['month'])}-{_pad(c['day'])}"


def dayOfYmd(s):
    return julianDay(int(s[0:4]), int(s[5:7]), int(s[8:10]), 12)


def prevDate(s):
    return ymdOf(dayOfYmd(s) - 1)


def maxDate(a, b):
    return a if a > b else b


def minDate(a, b):
    return a if a < b else b


def checkPeriodTz(tz):
    """--period-tz: IANA zone, ±HH:MM or UTC (not LMT)."""
    if tz.upper() == "LMT" or tz == "":
        raise ValueError("--period-tz <IANA zone|±HH:MM|UTC> (LMT is not accepted)")
    if parseFixedOffset(tz) is not None:
        return
    try:
        zoneOffsetMinutes(tz, 0)
    except Exception:
        raise ValueError(f"--period-tz: unknown time zone '{tz}' (use an IANA name like Europe/London, or ±HH:MM, UTC)")
