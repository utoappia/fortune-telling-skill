# Chinese calendar: 24 solar terms, lunisolar months (Beijing time, 1645 "zhongqi" leap rule), sexagenary pillars,
# true solar time. Built on the validated ephemeris of the Western engine.  Port of ts/src/calendar.ts.
import math
from western.core.ephem import lonAt, position
from western.core.time import ttFromUt, utFromTt, julianDay, calendarFromJd, isoFromJd
from western.core.search import angleCrossings, nextCrossing
from western.core.rise import lst
from western.core.math import norm360, norm180
from western.jscompat import js_mod, js_round

STEMS = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
# 24 solar terms indexed by k where the Sun's longitude = 15k (k=0 春分).
TERMS = ["春分", "清明", "穀雨", "立夏", "小滿", "芒種", "夏至", "小暑", "大暑", "立秋", "處暑", "白露", "秋分", "寒露", "霜降", "立冬", "小雪", "大雪", "冬至", "小寒", "大寒", "立春", "雨水", "驚蟄"]


def gz(n):
    return STEMS[n % 10] + BRANCHES[n % 12]


def gzIndex(s, b):
    """sexagenary index from stem & branch indices."""
    for n in range(60):
        if n % 10 == s and n % 12 == b:
            return n
    return -1


BJ = 8 / 24  # China Standard Time (UTC+8), used by the calendar from 1929
BJ_OLD = 116.4 / 360  # before 1929 the calendar was computed for Beijing local mean time (116 deg 25' E)
JD_1929 = 2425612.5


def bjDay(jdUt):
    """Beijing civil day number of a JD(UT) (calendar convention of the era)."""
    return math.floor(jdUt + 0.5 + (BJ_OLD if jdUt < JD_1929 else BJ))


# ------------------------------------------------------------------ solar terms
# Speed-up (exact): the apparent solar longitude at a given TT instant is memoised. The term scans evaluate the same grid
# points for every target angle (24 terms, 12 中氣), so the memo returns bit-identical values without recomputing them.
_SUN_MEMO = {}


def sunLonTT(t):
    v = _SUN_MEMO.get(t)
    if v is None:
        if len(_SUN_MEMO) > 400000:
            _SUN_MEMO.clear()
        v = lonAt("sun", t)
        _SUN_MEMO[t] = v
    return v


_SUNAT_MEMO = {}


def sunAtLon(lon, approxUt):
    """JD(UT) when the apparent Sun reaches longitude `lon`, searching from about `approxUt` (+-20 d)."""
    key = (lon, approxUt)
    hit = _SUNAT_MEMO.get(key)
    if hit is not None:
        return hit
    t0 = ttFromUt(approxUt) - 20
    t = nextCrossing(sunLonTT, lon, t0, 2, 45)
    if t is None:
        raise ValueError("solar term search failed")
    r = utFromTt(t)
    _SUNAT_MEMO[key] = r
    return r


def termsBetween(a, b):
    """All 24 terms between two JD(UT)."""
    out = []
    ta, tb = ttFromUt(a), ttFromUt(b)
    for k in range(24):
        for t in angleCrossings(sunLonTT, k * 15, ta, tb, 3):
            out.append({"jdUt": utFromTt(t), "k": k, "name": TERMS[k]})
    out.sort(key=lambda x: x["jdUt"])
    return out


_AROUND_MEMO = {}


def termAround(jdUt):
    """The most recent term at or before jdUt and the next one."""
    hit = _AROUND_MEMO.get(jdUt)
    if hit is not None:
        return hit
    ts = termsBetween(jdUt - 20, jdUt + 20)
    prev, nxt = ts[0], ts[len(ts) - 1]
    for t in ts:
        if t["jdUt"] <= jdUt:
            prev = t
        else:
            nxt = t
            break
    r = {"prev": prev, "next": nxt}
    if len(_AROUND_MEMO) > 100000:
        _AROUND_MEMO.clear()
    _AROUND_MEMO[jdUt] = r
    return r


# ------------------------------------------------------------------ lunisolar months
# Official almanac deviations from modern astronomy (1900-2100 checked day by day against the published calendar):
# 1906 4th month began 1906-04-24 (Qing 時憲曆 used older lunar theory; true new moon falls on the 23rd, Beijing time).
# 2097 7th month begins 2097-08-07 as in the Hong Kong Observatory table: the new moon is within two minutes of Beijing midnight, inside the Delta T uncertainty for that year (it falls 00:01 on the 8th with the current Delta T forecast).
HISTORICAL_OVERRIDES = {2417324: 2417325, 2487194: 2487193}


def monthStartDay(jdUt):
    d = bjDay(jdUt)
    return HISTORICAL_OVERRIDES.get(d, d)


def elongTT(t):
    return lonAt("moon", t) - lonAt("sun", t)


suiCache = {}


def sui(y):
    """Months of the 歲 (sui) running from the 11th month containing 冬至 of year y-1 up to (not incl.) the next 11th month."""
    hit = suiCache.get(y)
    if hit:
        return hit
    ws1, ws2 = sunAtLon(270, julianDay(y - 1, 12, 21)), sunAtLon(270, julianDay(y, 12, 21))
    d1, d2 = bjDay(ws1), bjDay(ws2)
    nm = [utFromTt(t) for t in angleCrossings(elongTT, 0, ttFromUt(ws1) - 40, ttFromUt(ws2) + 40, 1)]
    starts = [t for t in nm if bjDay(t) <= d1]
    m0 = starts[len(starts) - 1]
    lst_ = [t for t in nm if t >= m0 and bjDay(t) <= d2]  # month starts from M0 to the month containing ws2
    n = len(lst_) - 1  # number of months in this sui (13 -> contains a leap month)
    # 中氣 (Sun at multiples of 30 deg) as Beijing day numbers
    zq = []
    za, zb = ttFromUt(ws1) - 1, ttFromUt(ws2) + 40
    for k in range(12):
        for t in angleCrossings(sunLonTT, k * 30, za, zb, 3):
            zq.append(bjDay(utFromTt(t)))
    months = []
    leapDone = n != 13
    num = 11
    for i in range(n):
        s0, e0 = monthStartDay(lst_[i]), monthStartDay(lst_[i + 1])
        leap = False
        # the first month without a 中氣 in a 13-month sui is the leap month (it repeats the previous number)
        if not leapDone and i > 0 and not any(s0 <= z < e0 for z in zq):
            leap = True
            leapDone = True
        if not leap and i > 0:
            num = 1 if num == 12 else num + 1
        months.append({"startDay": s0, "startJd": lst_[i], "num": num, "leap": leap, "year": y})
    # months before the (non-leap) 1st month belong to the previous lunar year
    first = next((i for i, x in enumerate(months) if x["num"] == 1 and not x["leap"]), -1)
    for i, m in enumerate(months):
        m["year"] = y - 1 if i < first else y
    suiCache[y] = months
    return months


def lunarFromDay(day):
    """Lunar date of a Beijing civil day number."""
    cal = calendarFromJd(day - 0.25)
    for y in (cal["year"], cal["year"] + 1):
        ms, nx = sui(y), sui(y + 1)
        all_ = ms + [nx[0]]
        for i in range(len(ms)):
            if all_[i]["startDay"] <= day < all_[i + 1]["startDay"]:
                return {"year": ms[i]["year"], "month": ms[i]["num"], "day": day - ms[i]["startDay"] + 1, "leap": ms[i]["leap"],
                        "monthDays": all_[i + 1]["startDay"] - all_[i]["startDay"], "monthStartJd": ms[i]["startJd"]}
    raise ValueError("lunar date not found")


def dayFromLunar(year, month, day, leap=False):
    """Beijing day number of a lunar date."""
    for y in (year, year + 1):
        ms = sui(y)
        m = next((x for x in ms if x["year"] == year and x["num"] == month and x["leap"] == leap), None)
        if m:
            return m["startDay"] + day - 1
    raise ValueError(f"no lunar month {year}-{'閏' if leap else ''}{month}")


# ------------------------------------------------------------------ fast lunar month spans (period dates)
# A lunar month as a span of Beijing day numbers: startDay inclusive, endDay exclusive (the next month's start).
SYN, NM0, D2R = 29.530588861, 2451550.09766, math.pi / 180


def meeusNewMoon(k):
    """Meeus, Astronomical Algorithms ch. 49: true new moon number k as JDE (TT), without the planetary terms (|error| < 0.001 d)."""
    T = k / 1236.85
    T2 = T * T
    T3 = T2 * T
    T4 = T3 * T
    jde = NM0 + SYN * k + 0.00015437 * T2 - 0.00000015 * T3 + 0.00000000073 * T4
    E = 1 - 0.002516 * T - 0.0000074 * T2
    M = (2.5534 + 29.1053567 * k - 0.0000014 * T2 - 0.00000011 * T3) * D2R
    Mp = (201.5643 + 385.81693528 * k + 0.0107582 * T2 + 0.00001238 * T3 - 0.000000058 * T4) * D2R
    F = (160.7108 + 390.67050284 * k - 0.0016118 * T2 - 0.00000227 * T3 + 0.000000011 * T4) * D2R
    Om = (124.7746 - 1.56375588 * k + 0.0020672 * T2 + 0.00000215 * T3) * D2R
    sin = math.sin
    c = (-0.4072 * sin(Mp) + 0.17241 * E * sin(M) + 0.01608 * sin(2 * Mp) + 0.01039 * sin(2 * F) + 0.00739 * E * sin(Mp - M)
         - 0.00514 * E * sin(Mp + M) + 0.00208 * E * E * sin(2 * M) - 0.00111 * sin(Mp - 2 * F) - 0.00057 * sin(Mp + 2 * F) + 0.00056 * E * sin(2 * Mp + M)
         - 0.00042 * sin(3 * Mp) + 0.00042 * E * sin(M + 2 * F) + 0.00038 * E * sin(M - 2 * F) - 0.00024 * E * sin(2 * Mp - M) - 0.00017 * sin(Om)
         - 0.00007 * sin(Mp + 2 * M) + 0.00004 * sin(2 * Mp - 2 * F) + 0.00004 * sin(3 * M) + 0.00003 * sin(Mp + M - 2 * F) + 0.00003 * sin(2 * Mp + 2 * F)
         - 0.00003 * sin(Mp + M + 2 * F) + 0.00003 * sin(Mp - M + 2 * F) - 0.00002 * sin(Mp - M - 2 * F) - 0.00002 * sin(3 * Mp + M) + 0.00002 * sin(4 * Mp))
    return jde + c


def bjFrac(jdUt):
    """Fraction of the Beijing civil day at a JD(UT) (0 = midnight)."""
    v = jdUt + 0.5 + (BJ_OLD if jdUt < JD_1929 else BJ)
    return v - math.floor(v)


_NM_CACHE = {}
NAN = float("nan")


def nmDay(k):
    """Beijing day of new moon k (the engine ephemeris decides when Meeus is within 0.01 d of midnight); NaN when even the exact
    instant lies within 1e-6 d of midnight (the caller then falls back to sui())."""
    hit = _NM_CACHE.get(k)
    if hit is not None:
        return hit
    jde = meeusNewMoon(k)
    ut = utFromTt(jde)
    fr = bjFrac(ut)
    if 0.01 < fr < 0.99:
        r = bjDay(ut)
    else:
        x0 = jde
        f0 = norm180(elongTT(x0))
        x1 = x0 - f0 / 12.1907
        f1 = norm180(elongTT(x1))
        i = 0
        while i < 40 and f1 != 0 and f1 != f0 and abs(x1 - x0) > 1e-10:
            x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
            x0, f0, x1 = x1, f1, x2
            f1 = norm180(elongTT(x1))
            i += 1
        u2 = utFromTt(x1)
        f2 = bjFrac(u2)
        r = NAN if f2 < 1e-6 or f2 > 1 - 1e-6 else bjDay(u2)
    _NM_CACHE[k] = r
    return r


def _suiFastCore(y):
    ws1, ws2 = sunAtLon(270, julianDay(y - 1, 12, 21)), sunAtLon(270, julianDay(y, 12, 21))
    d1, d2 = bjDay(ws1), bjDay(ws2)
    k = js_round((ws1 - NM0) / SYN)
    dk = nmDay(k)
    if dk != dk:
        return None
    while dk > d1:
        k -= 1
        dk = nmDay(k)
        if dk != dk:
            return None
    while True:
        dn = nmDay(k + 1)
        if dn != dn:
            return None
        if dn > d1:
            break
        k += 1
        dk = dn
    lst_ = [dk]
    j = k + 1
    while True:
        d = nmDay(j)
        if d != d:
            return None
        if d > d2:
            break
        lst_.append(d)
        j += 1
    S = [HISTORICAL_OVERRIDES.get(d, d) for d in lst_]
    n = len(lst_) - 1
    zq = []  # 中氣 after the winter solstice (大寒, 雨水, …) as Beijing days, computed on demand

    def zqDay(q):
        while len(zq) < q:
            jj = len(zq) + 1
            u = sunAtLon((270 + 30 * jj) % 360, ws1 + 30.4368 * jj)
            f = bjFrac(u)
            zq.append(NAN if f < 1e-6 or f > 1 - 1e-6 else bjDay(u))
        return zq[q - 1]
    months = []
    leapDone = n != 13
    num = 11
    for i in range(n):
        s0, e0 = S[i], S[i + 1]
        leap = False
        if not leapDone and i > 0:
            has = False
            for q in range(1, 12):
                z = zqDay(q)
                if z != z:
                    return None
                if z >= e0:
                    break
                if z >= s0:
                    has = True
                    break
            if not has:
                leap = True
                leapDone = True
        if not leap and i > 0:
            num = 1 if num == 12 else num + 1
        months.append({"startDay": s0, "endDay": e0, "num": num, "leap": leap, "year": y})
    first = next((i for i, x in enumerate(months) if x["num"] == 1 and not x["leap"]), -1)
    for i, m in enumerate(months):
        m["year"] = y - 1 if i < first else y
    return months


_FAST_CACHE = {}


def suiSpans(y):
    """The months of sui(y) as day spans, the same as sui() gives (Meeus new moons checked against the ephemeris near midnight,
    中氣 only where a leap month is possible); falls back to sui() when an instant is within 1e-6 d of a Beijing midnight."""
    hit = _FAST_CACHE.get(y)
    if hit:
        return hit
    r = _suiFastCore(y)
    if r is None:
        ms, nx = sui(y), sui(y + 1)[0]
        r = [{"startDay": m["startDay"], "endDay": ms[i + 1]["startDay"] if i + 1 < len(ms) else nx["startDay"], "num": m["num"], "leap": m["leap"], "year": m["year"]}
             for i, m in enumerate(ms)]
    _FAST_CACHE[y] = r
    return r


def cnyDay(y):
    """Beijing day number of 正月初一 (Chinese New Year) of lunar year y."""
    return next(m for m in suiSpans(y) if m["year"] == y and m["num"] == 1 and not m["leap"])["startDay"]


def monthSpansBetween(frm, to):
    """Lunar months overlapping the day numbers [frm, to], in order."""
    out = []
    for y in range(calendarFromJd(frm)["year"], calendarFromJd(to)["year"] + 2):
        for m in suiSpans(y):
            if m["startDay"] <= to and m["endDay"] > frm:
                out.append(m)
    return out


# ------------------------------------------------------------------ pillars & solar time
def trueSolarHours(jdUt, lonEast):
    """Apparent (true) solar time in hours [0,24) at a place for JD(UT)."""
    p = position("sun", jdUt)
    return js_mod(js_mod(norm180(lst(jdUt, lonEast) - p["ra"]) / 15 + 12, 24) + 24, 24)


def meanSolarHours(jdUt, lonEast):
    """Local mean time hours [0,24)."""
    return js_mod(js_mod(js_mod(jdUt + 0.5, 1) * 24 + lonEast / 15, 24) + 24, 24)


def fourPillars(jdUt, localDay, hours, lateZi=False):
    """Four pillars. `localDay` = civil day number of the date the clock shows, `hours` = clock hours used for the hour pillar.
    Year changes at 立春, month at 節. lateZi: true -> 23:00-24:00 keeps the current day pillar; false -> day advances at 23:00."""
    lon = sunLonTT(ttFromUt(jdUt))
    cal = calendarFromJd(jdUt)
    lichun = sunAtLon(315, julianDay(cal["year"], 2, 4))
    y = cal["year"] if jdUt >= lichun else cal["year"] - 1
    yearIdx = (y - 4) % 60
    m = math.floor(norm360(lon - 315) / 30)  # 0 = 寅月
    monthStem = ((yearIdx % 10) % 5) * 2 + 2 + m
    monthIdx = gzIndex(monthStem % 10, (m + 2) % 12)
    dh = dayHourIdx(localDay, hours, lateZi)
    dayIdx, hourIdx = dh["dayIdx"], dh["hourIdx"]
    return {"year": gz(yearIdx), "month": gz(monthIdx), "day": gz(dayIdx), "hour": gz(hourIdx),
            "yearIdx": yearIdx, "monthIdx": monthIdx, "dayIdx": dayIdx, "hourIdx": hourIdx}


def dayHourIdx(localDay, hours, lateZi=False):
    """Day and hour pillars only (no astronomy): the day/hour part of fourPillars, shared with the 子午流注 timetables."""
    day = localDay
    if hours >= 23 and not lateZi:
        day += 1
    dayIdx = js_mod(js_mod(day + 49, 60) + 60, 60)
    hb = math.floor((hours + 1) / 2) % 12
    # hour stem by 五鼠遁 from the stem of the day that owns this hour (late-zi: next day's stem for 23-24h)
    stemDay = (dayIdx + 1) % 10 if hours >= 23 and lateZi else dayIdx % 10
    hourIdx = gzIndex(((stemDay % 5) * 2 + hb) % 10, hb)
    return {"dayIdx": dayIdx, "hourIdx": hourIdx}
