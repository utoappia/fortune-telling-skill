#!/usr/bin/env python3
# Chinese metaphysics engine (Python port of ts/cn.ts): calendar, 紫微斗數, 奇門遁甲, 八字, 擇日. Usage: python3 cn.py <command> [flags] -> JSON
import math
import os
import re
import sys
import time as _time

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(_HERE, "..", "..", "..", "western-astrology", "engine", "py"), _HERE):
    _p = os.path.normpath(_p)
    if _p not in sys.path:
        sys.path.insert(0, _p)

from western.cli.args import parseArgs, num, str_, momentFrom, checkFlags  # noqa: E402
from western.core.time import calendarFromJd, isoFromJd, julianDay, zoneOffsetMinutes, parseFixedOffset, localToJdUt  # noqa: E402
from western.jscompat import js_dumps, js_round, js_mod, js_str, pad_start, UNDEF  # noqa: E402
from cnengine.calendar import lunarFromDay, dayFromLunar, fourPillars, trueSolarHours, meanSolarHours, termsBetween, termAround, sui, gz, gzIndex, STEMS, BRANCHES, cnyDay, monthSpansBetween  # noqa: E402
from cnengine.ziwei import (ziweiChart, ziweiHoroscope, ZIWEI_VARIANTS, DAILY_RULES, DAILY_RULE_TEXT, liuriPalace, flowLayer, ZW_SCAN_PURPOSES, palaceName,  # noqa: E402
                            ziweiDayScore, ZW_SCAN_RULES, PALACE_NAMES)
from cnengine.qimen import qimenChart, qimenSelect, PURPOSES, FACTORS  # noqa: E402
from cnengine.qimen_jia import qimenOptions  # noqa: E402
from cnengine.bazi import baziChart, BAZI_VARIANTS, BAZI_DAY_PURPOSES, dayEndUt  # noqa: E402
from cnengine.periods import DAY_RULE, checkPeriodTz, ymdOf, maxDate, minDate, localIso, dayOfYmd, prevDate  # noqa: E402
from cnengine.zeri import zeriDay, zeriSelect, ZERI_PURPOSES, TIANDE_RULES  # noqa: E402
from cnengine.ziwei_chart import renderZiweiChart  # noqa: E402
from cnengine.qimen_chart import renderQimenChart  # noqa: E402
from cnengine.wuyun import wuyunYear, wuyunBrief, wuyunStart, wyOpts, isoAt, WY_VARIANTS  # noqa: E402
from cnengine.wuyun_chart import renderWuyunChart  # noqa: E402
from cnengine.taiyi import taiyiCmd, taiyiText  # noqa: E402
from cnengine.calendar import sunAtLon, TERMS  # noqa: E402
from cnengine.fengshui import (MOUNTAINS as FS_MT, PAL_TRI as FS_PAL_TRI, PAL_DIR as FS_PAL_DIR, PAL_DIR_ZH as FS_PAL_DIR_ZH, PATH as FS_PATH,  # noqa: E402
                               STAR_NAME as FS_STAR_NAME, STAR_EL as FS_STAR_EL, PERIOD_TRI as FS_PERIOD_TRI, yuanOf as fsYuanOf, periodOfYear as fsPeriodOfYear,
                               annualStar as fsAnnualStar, monthStar as fsMonthStar, liStatus as fsLiStatus, myStatus as fsMyStatus, sangNature as fsSangNature,
                               parseBearing as fsParseBearing, bearingPosition as fsBearingPosition, chart as fsChart, formations as fsFormations,
                               mountainTable as fsMountainTable, mtPalace as fsMtPalace, fly as fsFly, bazhaiDirs as fsBazhaiDirs, kuaOf as fsKuaOf,
                               TRI_EL as FS_TRI_EL, groupOf as fsGroupOf, RANKINGS as FS_RANKINGS, sanSha as fsSanSha, FS_SOURCES)
from cnengine.liuyao import liuyaoCmd, LY_FLAGS  # noqa: E402
from cnengine.calendar import fourPillars as _lyPillars  # noqa: E402
from cnengine.meihua import (meihuaAnalysis, MH_SOURCES, TRI as MH_TRI, triOf as mhTriOf, lineOf as mhLineOf, triNumber as mhTriNumber,  # noqa: E402
                             objectTri as mhObjectTri, directionTri as mhDirectionTri, hexByQuery as mhHexByQuery)
from western.core.time import zoneOffsetAt  # noqa: E402
from cnengine.tzdst import dstAt  # noqa: E402


def _rx(pat, s):
    """JS regex .match on a string: `$` = end of input (no trailing-newline match), \\d = ASCII digits."""
    return re.match(pat.replace("$", r"\Z"), s, re.ASCII)


def _isint(x):
    """Number.isInteger."""
    return not isinstance(x, bool) and (isinstance(x, int) or (isinstance(x, float) and math.isfinite(x) and x.is_integer()))


def _now_ms():
    return int(_time.time() * 1000)  # Date.now()


def MOD60(n):
    return js_mod(js_mod(n, 60) + 60, 60)


def hhmm(h):
    t = js_mod(js_round(h * 60), 1440)
    return f"{pad_start(math.floor(t / 60), 2, '0')}:{pad_start(js_mod(t, 60), 2, '0')}"


def effTime(jdUt, off, mode, lon):
    """Effective time (hours) and local day for a UT instant under a time mode."""
    if mode == "true-solar" or mode == "mean-solar":
        hours = trueSolarHours(jdUt, lon) if mode == "true-solar" else meanSolarHours(jdUt, lon)
        approx = jdUt + lon / 360
        base = math.floor(approx + 0.5)
        frac = approx + 0.5 - base
        return {"hours": hours, "localDay": base + (1 if frac * 24 - hours > 12 else -1 if hours - frac * 24 > 12 else 0)}
    clockJd = jdUt + off / 1440
    return {"hours": js_mod(clockJd + 0.5, 1) * 24, "localDay": math.floor(clockJd + 0.5)}


_SLOTS = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]


def moment(a, std=False):
    """Resolve a birth/event moment into UT, local clock date/time and the effective time used for 時辰, plus time checks.
    std = 梅花易數: the default --time-mode standard (the zone's standard time, DST removed); other methods keep the clock."""
    lon = num(a, "lon") if "lon" in a else 120
    if "utc" not in a and "jd" not in a and "date" not in a:
        nowMs, tz = _now_ms(), str_(a, "tz", "UTC")
        fx = parseFixedOffset(tz)
        m = {"jdUt": nowMs / 86400000 + 2440587.5,
             "tzOffsetMinutes": fx if fx is not None else js_round(lon * 4) if tz.upper() == "LMT" else js_round(zoneOffsetMinutes(tz, nowMs))}
    else:
        m = momentFrom(a, "", lon)
    off = m.get("tzOffsetMinutes")
    if off is None or off is UNDEF:
        off = 0
    mode = str_(a, "time-mode", "true-solar" if a.get("true-solar") else "standard" if std else "clock")
    modes = ["standard", "clock", "mean-solar", "true-solar"] if std else ["clock", "mean-solar", "true-solar"]
    if mode not in modes:
        raise ValueError("--time-mode " + "|".join(modes))
    if mode in ("mean-solar", "true-solar") and "lon" not in a:
        raise ValueError("--lon is required for solar-time modes")
    # DST in force by the tz data (none for --utc/--jd, fixed offsets, UTC and LMT); standard time = clock - DST
    d = dstAt(m["jdUt"], "UTC" if "utc" in a or "jd" in a else str_(a, "tz", "UTC"), lon) if std else None
    e = effTime(m["jdUt"], off - d["minutes"] if mode == "standard" else off, mode, lon)
    return {"jdUt": m["jdUt"], "tzOffsetMinutes": off, "mode": mode, "hours": e["hours"], "localDay": e["localDay"], "tzNote": m.get("tzNote", UNDEF),
            "checks": timeChecks(a, m["jdUt"], off, e["hours"], mode, d)}


def timeChecks(a, jdUt, off, hours, mode="clock", d=None):
    """DST (梅花), solar-time offset and 時辰-boundary warnings (time-sensitive methods)."""
    warnings = []
    clockH = js_mod(jdUt + off / 1440 + 0.5, 1) * 24
    if d and d["estimated"] and d["minutes"] != 0:
        warnings.append(f"no tz database file for {str_(a, 'tz', 'UTC')}: the DST in force ({js_str(d['minutes'])} min) is estimated from the zone's 1 January and 1 July offsets")
    if d and d["minutes"] != 0 and mode == "standard":
        warnings.append(f"daylight-saving time ({js_str(d['minutes'])} min) was in force: the 時辰 is read from standard time {hhmm(hours)}, not the clock {hhmm(clockH)} (DST removed; --time-mode clock keeps it)")
    if d and d["minutes"] != 0 and mode == "clock":
        warnings.append(f"daylight-saving time ({js_str(d['minutes'])} min) is in force and kept in the 時辰 (--time-mode clock); standard time is {hhmm(js_mod(js_mod(clockH - d['minutes'] / 60, 24) + 24, 24))} (the default --time-mode standard)")
    solarOff, tst = UNDEF, UNDEF
    if "lon" in a:
        t = trueSolarHours(jdUt, num(a, "lon"))
        solarOff = js_round((js_mod(js_mod(t - clockH, 24) + 36, 24) - 12) * 60)
        tst = hhmm(t)
        if abs(solarOff) > 30:
            warnings.append(f"true solar time differs from the clock by {js_str(solarOff)} min: the 時辰 may change - consider --true-solar and show both charts if it does")
        tb = min(abs(js_mod(js_mod(t - x, 24) + 36, 24) - 12) * 60 for x in _SLOTS)
        if tb <= 15 and abs(t - hours) > 1e-6:
            warnings.append("true solar time is within 15 min of a 時辰 boundary")
    else:
        warnings.append("no --lon given: solar-time offset not checked")
    b = min(abs(js_mod(js_mod(hours - x, 24) + 36, 24) - 12) * 60 for x in _SLOTS)
    if b <= 15:
        warnings.append(f"effective time {hhmm(hours)} is within {js_str(js_round(b))} min of a 時辰 boundary: confirm the birth time or show both charts")
    if hours >= 23 or hours < 1:
        warnings.append("子時: the day convention matters (default 子初換日; --late-zi keeps 23:00-24:00 on the same day)")
    r = {}
    if tst:
        r["trueSolarTime"] = tst
        r["solarMinusClockMinutes"] = solarOff
    r["warnings"] = warnings
    return r


ANIMALS = ["鼠", "牛", "虎", "兔", "龍", "蛇", "馬", "羊", "猴", "雞", "狗", "豬"]
NAYIN_NAMES = ["海中金", "爐中火", "大林木", "路旁土", "劍鋒金", "山頭火", "澗下水", "城頭土", "白蠟金", "楊柳木", "泉中水", "屋上土", "霹靂火", "松柏木", "長流水", "沙中金", "山下火", "平地木", "壁上土", "金箔金", "覆燈火", "天河水", "大驛土", "釵釧金", "桑柘木", "大溪水", "沙中土", "天上火", "石榴木", "大海水"]
MONTH_ZH = ["正月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "冬月", "臘月"]


def DAY_ZH(d):
    return "初" + "一二三四五六七八九十"[d - 1] if d <= 10 else "十" + "一二三四五六七八九"[d - 11] if d < 20 else "二十" if d == 20 else "廿" + "一二三四五六七八九"[d - 21] if d < 30 else "三十"


def lunarText(m, d, leap):
    return ("閏" if leap else "") + MONTH_ZH[m - 1] + DAY_ZH(d)


def _ymd(c):
    y = c['year']
    ys = "-" + str(-y).rjust(3, "0") if y < 0 else str(y).rjust(4, "0")
    return f"{ys}-{pad_start(c['month'], 2, '0')}-{pad_start(c['day'], 2, '0')}"


def inputEcho(t):
    c = calendarFromJd(t["localDay"])
    r = {"utc": isoFromJd(t["jdUt"]), "tzOffsetMinutes": t["tzOffsetMinutes"], "localDate": _ymd(c), "timeMode": t["mode"], "effectiveTime": hhmm(t["hours"])}
    if t["tzNote"]:
        r["tzNote"] = t["tzNote"]
    r["timeChecks"] = t["checks"]
    return r


FLAGS = {
    "calendar": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi"],
    "terms": ["year"], "lunar": ["lunar", "leap"], "geo": ["q", "country", "limit"],
    "ziwei": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "gender", "lunar", "leap", "target", "school", "sihua", "leap-rule",
              "brightness", "month-basis", "plate", "twin", "daily", "target-time", "hours", "daily-rule", "days-from", "days-to", "palace", "purpose", "top", "from", "to", "period-tz"],
    "ziwei-chart": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "gender", "lunar", "leap", "target", "school", "sihua", "leap-rule",
                    "brightness", "month-basis", "plate", "twin", "out", "size", "theme", "title"],
    "qimen": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "method", "plate", "system", "ju", "dun", "center", "scope", "yuejia",
              "birth-year", "sex", "hidden-stems"],
    "qimen-chart": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "method", "plate", "system", "ju", "dun", "center", "scope", "yuejia",
                    "birth-year", "sex", "hidden-stems", "out", "size", "theme", "title"],
    "qimen-select": ["from", "to", "tz", "lon", "time-mode", "true-solar", "late-zi", "method", "plate", "system", "purpose", "top", "direction", "hours", "center", "scope", "factors",
                     "birth", "birth-time", "birth-tz", "birth-year", "sex"],
    "zeri": ["from", "to", "tz", "lon", "late-zi", "purpose", "top", "birth", "birth-time", "birth-tz", "sex", "shichen", "tiande"],
    "bazi": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "sex", "gender", "year", "luck-count", "no-hour",
             "siling", "changsheng", "guiren", "hongyan", "strength", "xiaoyun", "gongjia", "resolve", "day", "hours", "purpose", "days-from", "days-to", "top", "from", "to", "period-tz"],
    "wuyun": ["year", "date", "time", "tz", "from-year", "to-year", "year-start", "yun-steps", "keyun-taishao", "pingqi", "zhongyun-shift", "qi-steps", "yun-hour", "gande-hour", "mai-school"],
    "wuyun-chart": ["year", "date", "time", "tz", "year-start", "yun-steps", "keyun-taishao", "pingqi", "zhongyun-shift", "qi-steps", "yun-hour", "gande-hour", "mai-school", "view", "out", "size", "theme", "title"],
    "meihua": ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "ymdh", "numbers", "count", "count2", "strokes", "tones", "chars", "length", "length-chi",
               "object", "direction", "hexagram", "moving", "hour", "add", "add-hour", "count-lower", "number-system", "zi-day", "leap-month", "season-basis", "month-branch", "posture"],
    "xuankong": ["facing", "period", "date", "date-is", "tz", "year", "month", "heshi"],
    "bazhai": ["date", "time", "tz", "sex", "year-boundary", "sitting"],
    "liuyao": LY_FLAGS,
    "taiyi": ["year", "ji", "ming", "ju", "dun", "branch", "date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "sex", "epoch", "year-start",
              "month-basis", "day-anchor", "hour-count", "day-dun", "yan-rule", "yangjiu-stem", "hour-doors", "text"],
}

MALE = ("m", "male", "man", "男")
FEMALE = ("f", "female", "woman", "女")


def sexOf(a):
    """--sex m|f (shared by 年命 / 擇日 options)."""
    sx = str_(a, "sex", "").lower()
    male = sx in MALE
    if not male and sx not in FEMALE:
        raise ValueError("--sex m|f")
    return male


def birthOf(a):
    """--birth YYYY-MM-DD [--birth-time HH:MM] [--birth-tz Z] (tz defaults to --tz): the asker's birth moment."""
    if "birth" not in a:
        if "birth-time" in a or "birth-tz" in a:
            raise ValueError("--birth-time/--birth-tz need --birth")
        return None
    d = _rx(r"^(\d{4})-(\d{1,2})-(\d{1,2})$", str_(a, "birth", ""))
    if not d or int(d[2]) < 1 or int(d[2]) > 12 or int(d[3]) < 1 or int(d[3]) > 31 or int(d[1]) < 1600 or int(d[1]) > 2400:
        raise ValueError("--birth YYYY-MM-DD (1600-2400)")
    tm = _rx(r"^(\d{1,2}):(\d{2})$", str_(a, "birth-time", "")) if "birth-time" in a else None
    if "birth-time" in a and (not tm or int(tm[1]) > 23 or int(tm[2]) > 59):
        raise ValueError("--birth-time HH:MM")
    if "sex" not in a:
        raise ValueError("--birth needs --sex m|f")
    male, tz = sexOf(a), str_(a, "birth-tz", str_(a, "tz", "UTC"))
    r = localToJdUt(int(d[1]), int(d[2]), int(d[3]), int(tm[1]) if tm else 12, int(tm[2]) if tm else 0, 0, tz, 120)
    e = effTime(r["jdUt"], r["offsetMinutes"], "clock", 120)
    tlabel = f"{tm[1].rjust(2, '0')}:{tm[2]}" if tm else "(time unknown: 12:00 used)"
    return {"jdUt": r["jdUt"], "tzOffsetMinutes": r["offsetMinutes"], "localDay": e["localDay"], "hours": e["hours"], "hourKnown": bool(tm), "male": male,
            "label": f"{d[1]}-{d[2].rjust(2, '0')}-{d[3].rjust(2, '0')} {tlabel} {tz}"}


def strictDay(a, k):
    """Strict --KEY YYYY-MM-DD (1600-2400, a real calendar date) -> Julian day number of that civil date."""
    m = _rx(r"^(\d{4})-(\d{1,2})-(\d{1,2})$", str_(a, k, ""))
    dim = 0
    if m:
        y, mo = int(m[1]), int(m[2])
        dim = [31, 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mo - 1] if 1 <= mo <= 12 else UNDEF
    if not m or int(m[2]) < 1 or int(m[2]) > 12 or int(m[3]) < 1 or int(m[3]) > dim or int(m[1]) < 1600 or int(m[1]) > 2400:
        raise ValueError(f"--{k} YYYY-MM-DD (a real date, 1600-2400)")
    return int(julianDay(int(m[1]), int(m[2]), int(m[3]), 12))  # an integer day number


def periodTzOf(a, fallback):
    """--period-tz (else the chart's --tz, else UTC) shared by bazi and ziwei."""
    if "period-tz" not in a:
        return fallback
    tz = a["period-tz"] if isinstance(a["period-tz"], str) else ""
    checkPeriodTz(tz)
    return tz


def rangeOf(a, conflict, msg):
    """The --from/--to window (max 100 years) shared by bazi and ziwei."""
    if "from" not in a and "to" not in a:
        return None
    if "from" not in a or "to" not in a:
        raise ValueError("--from and --to go together")
    if any(k in a for k in conflict):
        raise ValueError(msg)
    f, t = strictDay(a, "from"), strictDay(a, "to")
    if t < f or t - f > 36525:
        raise ValueError("--from/--to: --to on or after --from, at most 100 years (36526 days)")
    return {"from": f, "to": t}


ZW_LEAP_TEXT = "a leap month's 流月: days 1-15 = the previous month, from the 16th = the next month (王亭之 split, applied to every target; --leap-rule only sets the birth month)"


def c_calendar(a):
    t, lateZi = moment(a), bool(a.get("late-zi"))
    l = lunarFromDay(t["localDay"])
    p = fourPillars(t["jdUt"], t["localDay"], t["hours"], lateZi)
    ta = termAround(t["jdUt"])
    zi = lunarFromDay(t["localDay"] + 1) if t["hours"] >= 23 and not lateZi else None
    yi = (l["year"] - 4) % 60
    out = {
        "input": inputEcho(t),
        "lunar": {"year": l["year"], "yearGanzhi": gz(yi), "zodiacAnimal": ANIMALS[(l["year"] - 4) % 12], "yearNayin": NAYIN_NAMES[math.floor(yi / 2)],
                  "month": l["month"], "leap": l["leap"], "day": l["day"], "monthDays": l["monthDays"], "text": f"{'閏' if l['leap'] else ''}{l['month']}月{l['day']}日",
                  "textZh": lunarText(l["month"], l["day"], l["leap"]), "basis": "local civil date"},
    }
    if zi:
        out["lunarForZiHour"] = {"month": zi["month"], "leap": zi["leap"], "day": zi["day"], "textZh": lunarText(zi["month"], zi["day"], zi["leap"]),
                                 "note": "23:00-24:00 under 子初換日: 紫微 and the day pillar use the NEXT day"}
    bd = math.floor(t["jdUt"] + 8 / 24 + 0.5)
    bl = lunarFromDay(bd)
    out["beijingLunarDay"] = {"textZh": lunarText(bl["month"], bl["day"], bl["leap"]), "note": "the Beijing-time date differs from the local date"} if bd != t["localDay"] else UNDEF
    out["pillars"] = {"year": p["year"], "month": p["month"], "day": p["day"], "hour": p["hour"],
                      "note": "year pillar changes at 立春, month pillar at each 節; " + ("晚子時: 23:00-24:00 keeps the day pillar" if lateZi else "子初換日: the day pillar changes at 23:00")}
    out["hourBranch"] = BRANCHES[math.floor((t["hours"] + 1) / 2) % 12]
    out["solarTerm"] = {"previous": {"name": ta["prev"]["name"], "utc": isoFromJd(ta["prev"]["jdUt"])}, "next": {"name": ta["next"]["name"], "utc": isoFromJd(ta["next"]["jdUt"])}}
    return out


def c_terms(a):
    y = num(a, "year")
    return {"year": y, "terms": [{"name": t["name"], "sunLongitude": t["k"] * 15, "utc": isoFromJd(t["jdUt"]), "beijing": isoFromJd(t["jdUt"] + 8 / 24).replace("Z", "+08:00", 1)}
                                 for t in termsBetween(julianDay(y, 1, 1), julianDay(y + 1, 1, 1))]}


def c_lunar(a):
    m = _rx(r"^(-?\d+)-(\d+)-(\d+)$", str_(a, "lunar"))
    if not m:
        raise ValueError("--lunar YYYY-M-D")
    y, mo, dd, leap = int(m[1]), int(m[2]), int(m[3]), bool(a.get("leap"))
    day = dayFromLunar(y, mo, dd, leap)
    c = calendarFromJd(day)
    return {"lunar": {"year": y, "month": mo, "day": dd, "leap": leap}, "solar": _ymd(c),
            "leapMonthsThisYear": [x["num"] for x in sui(y) + sui(y + 1) if x["leap"] and x["year"] == y]}


def c_ziwei(a):
    g0 = str_(a, "gender")
    gender = "female" if g0.lower().startswith("f") or str_(a, "gender") == "女" else "male"
    v = {}
    for k in ZIWEI_VARIANTS:
        if k not in a:
            continue
        x = a[k]
        if not isinstance(x, str) or x not in ZIWEI_VARIANTS[k]:
            raise ValueError(f"--{k} {'|'.join(ZIWEI_VARIANTS[k])}")
        v[k] = x
    if v.get("month-basis") == "jie" and "lunar" in a:
        raise ValueError("--month-basis jie needs the solar moment (--date/--time/--tz), not --lunar")
    if v.get("twin") == "younger" and v.get("plate") and v["plate"] != "tian":
        raise ValueError("--twin younger cannot be combined with --plate di|ren")
    rng = rangeOf(a, ["target", "days-from", "days-to"], "--from/--to cannot be combined with --target or --days-from/--days-to")
    periodTz = periodTzOf(a, a["tz"] if isinstance(a.get("tz"), str) else None if "lunar" in a else "UTC")
    scanOn = "days-from" in a or "days-to" in a
    wantDaily = "daily" in a or "target-time" in a or "hours" in a
    if wantDaily and "target" not in a:
        raise ValueError("--daily/--target-time/--hours need --target DATE")
    drule = str_(a, "daily-rule", "books")
    if drule not in DAILY_RULES:
        raise ValueError(f"--daily-rule {'|'.join(DAILY_RULES)}")
    if "daily-rule" in a and not wantDaily and not scanOn:
        raise ValueError("--daily-rule goes with --daily/--target-time/--hours or --days-from/--days-to")
    ttime = None
    if "target-time" in a:
        m = _rx(r"^(\d{1,2}):(\d{2})$", str_(a, "target-time", ""))
        if not m or int(m[1]) > 23 or int(m[2]) > 59:
            raise ValueError("--target-time HH:MM")
        ttime = [int(m[1]), int(m[2])]
    scan = None
    if scanOn:
        if "days-from" not in a or "days-to" not in a:
            raise ValueError("--days-from and --days-to go together")
        if "target" in a:
            raise ValueError("--days-from/--days-to cannot be combined with --target")
        f, t2 = strictDay(a, "days-from"), strictDay(a, "days-to")
        if t2 < f or t2 - f > 365:
            raise ValueError("--days-from/--days-to: window of 1-366 days")
        top = num(a, "top") if "top" in a else 10
        if not _isint(top) or top < 1 or top > 366:
            raise ValueError("--top must be an integer 1-366")
        top = int(top)
        if "palace" in a and "purpose" in a:
            raise ValueError("give either --palace or --purpose")
        pal, purpose = "", None
        if "palace" in a:
            pal = palaceName(str_(a, "palace", ""))
            if not pal:
                raise ValueError(f"--palace {'|'.join(PALACE_NAMES)}")
        else:
            purpose = str_(a, "purpose", "general")
            if not ZW_SCAN_PURPOSES.get(purpose):
                raise ValueError(f"--purpose {'|'.join(ZW_SCAN_PURPOSES.keys())}")
            pal = ZW_SCAN_PURPOSES[purpose]
        scan = {"from": f, "to": t2, "top": top, "palace": pal}
        if purpose:
            scan["purpose"] = purpose
    elif "palace" in a or "purpose" in a or "top" in a:
        raise ValueError("--palace/--purpose/--top go with --days-from/--days-to")
    jieMonth = None
    if "lunar" in a:
        m = _rx(r"^(-?\d+)-(\d+)-(\d+)$", str_(a, "lunar"))
        if not m:
            raise ValueError("--lunar YYYY-M-D")
        for f in ("date", "utc", "jd", "tz", "true-solar", "time-mode", "lon"):
            if f in a:
                raise ValueError(f"--{f} cannot be combined with --lunar (give the solar date with --date/--tz instead to use time zones or solar time)")
        ly, lm, ld, leap = int(m[1]), int(m[2]), int(m[3]), bool(a.get("leap"))
        hm = _rx(r"^(\d+):(\d+)", str_(a, "time", "12:00"))
        if not hm:
            raise ValueError("--time HH:MM")
        hours = int(hm[1]) + int(hm[2]) / 60
        hb = math.floor((hours + 1) / 2) % 12
        sd = calendarFromJd(dayFromLunar(ly, lm, ld, leap))
        info = {"input": "lunar date given", "hour": str_(a, "time", "12:00"), "solarDate": _ymd(sd), "note": "clock hour used as given (no time zone / solar-time checks with --lunar)"}
    else:
        t, lateZi = moment(a), bool(a.get("late-zi"))
        hb = math.floor((t["hours"] + 1) / 2) % 12
        day = t["localDay"] + (1 if t["hours"] >= 23 and not lateZi else 0)
        l = lunarFromDay(day)
        ly, lm, ld, leap = l["year"], l["month"], l["day"], l["leap"]
        if v.get("month-basis") == "jie":
            jieMonth = (fourPillars(t["jdUt"], t["localDay"], t["hours"], lateZi)["monthIdx"] % 12 + 10) % 12 + 1
        info = inputEcho(t)
        info["ziHourRule"] = "晚子時 (23-24h stays on the same day)" if lateZi else "子初換日 (23-24h counts as the next day)"
    chart = ziweiChart({"lunarYear": ly, "lunarMonth": lm, "lunarDay": ld, "leap": leap, "hourBranch": hb, "gender": gender, "leapRule": v.get("leap-rule") or "split15",
                        "sihua": v.get("sihua") or "default", "school": v.get("school") or "default", "brightness": v.get("brightness"), "jieMonth": jieMonth,
                        "plate": v.get("plate"), "twin": v.get("twin")})
    if scan:
        X = scan["palace"]
        k = PALACE_NAMES.index(X)
        natal = next(p for p in chart["palaces"] if p["name"] == X)["index"]
        pos = {}
        for p in chart["palaces"]:
            for s in p["stars"]:
                pos[s["name"]] = p["index"]
        all_ = []
        for D in range(scan["from"], scan["to"] + 1):
            tl = lunarFromDay(D)
            h = ziweiHoroscope(chart, tl["year"], tl["month"], hb, chart["lunar"]["monthUsed"], chart["sihuaSchool"], tl["leap"], tl["day"])
            lp = liuriPalace({"year": tl["year"], "month": tl["month"], "day": tl["day"], "leap": tl["leap"], "prevMonthDays": lunarFromDay(D - tl["day"])["day"]}, hb, chart["lunar"]["monthUsed"], drule)
            di = MOD60(D + 49)
            dec = BRANCHES.index(h["decadal"]["palaces"][X]) if h["decadal"] else -1
            targets = [{"layer": "本命", "palace": natal}] + ([{"layer": "大限", "palace": dec}] if dec >= 0 else []) + \
                [{"layer": "流年", "palace": BRANCHES.index(h["yearly"]["palaces"][X])}, {"layer": "流日", "palace": (lp - k) % 12}]
            sc = ziweiDayScore(pos, targets, X, di % 10, STEMS.index(h["monthly"]["stem"]), chart["sihuaSchool"])
            c = calendarFromJd(D)
            fl = flowLayer(chart, di, lp, chart["sihuaSchool"])
            tg = {}
            for t_ in targets:
                tg[t_["layer"]] = BRANCHES[t_["palace"]]
            all_.append({"D": D, "score": sc["score"], "obj": {"date": _ymd(c), "lunar": lunarText(tl["month"], tl["day"], tl["leap"]), "ganzhi": gz(di),
                                                               "dailyPalace": fl["palace"], "dailyNatalPalace": fl["natalPalace"], "targets": tg, "sihua": fl["sihua"],
                                                               "monthly": {"palace": h["monthly"]["palace"], "stem": h["monthly"]["stem"]}, "score": sc["score"], "rating": sc["rating"], "reasons": sc["reasons"]}})
        best = sorted(all_, key=lambda x: (-x["score"], x["D"]))
        worst = sorted(all_, key=lambda x: (x["score"], x["D"]))
        ds = {"from": _ymd(calendarFromJd(scan["from"])), "to": _ymd(calendarFromJd(scan["to"])), "palace": X}
        if scan.get("purpose"):
            ds["purpose"] = scan["purpose"]
        ds.update({"dailyRule": drule, "evaluated": len(all_), "days": [x["obj"] for x in best[0:scan["top"]]],
                   "lowest": [{"date": x["obj"]["date"], "ganzhi": x["obj"]["ganzhi"], "score": x["score"], "rating": x["obj"]["rating"], "reasons": x["obj"]["reasons"]} for x in worst[0:min(5, len(all_))]]})
        rules = dict(ZW_SCAN_RULES)
        rules["dailyRule"] = DAILY_RULE_TEXT[drule]
        return {"input": info, "chart": {"mingPalace": chart["mingPalace"], "bodyPalace": chart["bodyPalace"], "fiveElementsClass": chart["fiveElementsClass"], "school": chart["school"],
                                         "sihuaSchool": chart["sihuaSchool"], "palace": X, "natalPalace": BRANCHES[natal]},
                "dayScan": ds, "rules": rules,
                "note": "Reference only. 王亭之 uses 流日 only for practical date choice when an action cannot be avoided, after 大限 and 流年 are read (timing.md §9); 流日 四化 time what those layers already promise."}
    out = {"input": info}
    out.update(chart)
    # Gregorian dates of the 紫微 periods: the year runs from 正月初一 (Chinese New Year), the month from its 初一 (lunar months by civil date)
    by = chart["lunar"]["year"]

    def cny(y):
        return ymdOf(cnyDay(y))

    def cnyEnd(y):
        return ymdOf(cnyDay(y + 1) - 1)

    def decDates(r):
        return {"lunarYears": [by + r[0] - 1, by + r[1] - 1], "start": cny(by + r[0] - 1), "end": cnyEnd(by + r[1] - 1)}
    periodRules = {"periodTz": periodTz, "yearBoundary": "正月初一 (Chinese New Year; the books' rule — not 立春)", "monthBoundary": "lunar month (初一)", "dayRule": DAY_RULE,
                   "leapMonth": ZW_LEAP_TEXT,
                   "note": "the China lunar calendar (Beijing new moons) read by local civil date: the dates do not shift with the time zone; periodTz only labels them"}
    if rng:
        F, T = ymdOf(rng["from"]), ymdOf(rng["to"])

        def ov(s0, e0):
            return {"overlapStart": maxDate(s0, F), "overlapEnd": minDate(e0, T)}

        def lyOf(D):
            y = calendarFromJd(D)["year"]
            return y - 1 if D < cnyDay(y) else y
        decadal, yearly = [], []
        lastDec = ""
        for y in range(lyOf(rng["from"]), lyOf(rng["to"]) + 1):
            h = ziweiHoroscope(chart, y, 1, hb, chart["lunar"]["monthUsed"], chart["sihuaSchool"], False, 1)
            s0, e0 = cny(y), cnyEnd(y)
            e = dict(h["yearly"])
            e.update({"lunarYear": y, "start": s0, "end": e0, "ganzhi": h["targetYear"], "nominalAge": h["nominalAge"], "minorLimit": h["minorLimit"]})
            e.update(ov(s0, e0))
            yearly.append(e)
            if h["decadal"]:
                key = f"{h['decadal']['palace']}{h['decadal']['range'][0]}"
                if key != lastDec:
                    dd = decDates(h["decadal"]["range"])
                    e = dict(h["decadal"])
                    e.update(dd)
                    e.update(ov(dd["start"], dd["end"]))
                    decadal.append(e)
                    lastDec = key
        monthly = None
        if rng["to"] - rng["from"] <= 1096:
            monthly = []
            for m in monthSpansBetween(rng["from"], rng["to"]):
                n = m["endDay"] - m["startDay"]
                parts = [[m["startDay"], m["startDay"] + 14, 1, "1-15"], [m["startDay"] + 15, m["endDay"] - 1, 16, f"16-{n}"]] if m["leap"] else [[m["startDay"], m["endDay"] - 1, 1, ""]]
                for p0, p1, d0, lab in parts:
                    if p0 > rng["to"] or p1 < rng["from"]:
                        continue
                    h = ziweiHoroscope(chart, m["year"], m["num"], hb, chart["lunar"]["monthUsed"], chart["sihuaSchool"], m["leap"], d0)
                    s0, e0 = ymdOf(p0), ymdOf(p1)
                    e = dict(h["monthly"])
                    e.update({"lunarYear": m["year"], "lunarMonth": m["num"], "leap": m["leap"]})
                    if m["leap"]:
                        e.update({"assignedMonth": h["monthly"]["month"], "leapDays": lab})
                    e.update({"start": s0, "end": e0})
                    e.update(ov(s0, e0))
                    monthly.append(e)
        per = {"from": F, "to": T, "periodTz": periodTz, "decadal": decadal, "yearly": yearly, "monthly": monthly}
        if monthly is None:
            per["monthsNote"] = "流月 are listed only for windows up to 3 years (1097 days); give a shorter --from/--to for the months"
        out["periods"] = per
        out["periodRules"] = periodRules
        return out
    if "target" in a:
        if a["target"] == "now":
            tm = _now_ms() / 86400000 + 2440587.5
        else:
            m = _rx(r"^(\d+)-(\d+)-(\d+)$", str_(a, "target"))
            if not m:
                raise ValueError("--target YYYY-MM-DD")
            tm = julianDay(int(m[1]), int(m[2]), int(m[3]), 12)
        tl = lunarFromDay(math.floor(tm + 0.5))
        hz = {"target": isoFromJd(tm)[0:10], "targetLunar": f"{tl['year']}年{'閏' if tl['leap'] else ''}{tl['month']}月{tl['day']}日"}
        hz.update(ziweiHoroscope(chart, tl["year"], tl["month"], hb, chart["lunar"]["monthUsed"], chart["sihuaSchool"], tl["leap"], tl["day"]))
        T0 = math.floor(tm + 0.5)
        ys, ye, ms = cny(tl["year"]), cnyEnd(tl["year"]), T0 - tl["day"] + 1
        if hz["decadal"]:
            hz["decadal"] = dict(hz["decadal"], **decDates(hz["decadal"]["range"]))
        if hz["minorLimit"]:
            hz["minorLimit"] = dict(hz["minorLimit"], lunarYear=tl["year"], start=ys, end=ye)
        hz["yearly"] = dict(hz["yearly"], lunarYear=tl["year"], start=ys, end=ye)
        mo = dict(hz["monthly"])
        half = tl["day"] <= 15
        mo.update({"lunarYear": tl["year"], "lunarMonth": tl["month"], "leap": tl["leap"], "start": ymdOf(ms), "end": ymdOf(ms + tl["monthDays"] - 1)})
        if tl["leap"]:
            mo.update({"assignedMonth": hz["monthly"]["month"], "leapDays": "1-15" if half else f"16-{tl['monthDays']}",
                       "assignedStart": ymdOf(ms if half else ms + 15), "assignedEnd": ymdOf(ms + 14 if half else ms + tl["monthDays"] - 1)})
        hz["monthly"] = mo
        if wantDaily:
            lateZi = bool(a.get("late-zi"))
            D0 = math.floor(tm + 0.5)
            D = D0 + (1 if ttime and ttime[0] >= 23 and not lateZi else 0)
            fd = lunarFromDay(D)
            lp = liuriPalace({"year": fd["year"], "month": fd["month"], "day": fd["day"], "leap": fd["leap"], "prevMonthDays": lunarFromDay(D - fd["day"])["day"]}, hb, chart["lunar"]["monthUsed"], drule)
            di = MOD60(D + 49)
            c = calendarFromJd(D)
            daily = {"rule": DAILY_RULE_TEXT[drule], "date": _ymd(c), "lunar": f"{fd['year']}年{lunarText(fd['month'], fd['day'], fd['leap'])}"}
            daily.update(flowLayer(chart, di, lp, chart["sihuaSchool"]))
            hz["daily"] = daily

            def hourOf(hbx, late):
                sd = (di + 1) % 10 if late else di % 10
                hi = gzIndex(((sd % 5) * 2 + hbx) % 10, hbx)
                pal = (lp + hbx) % 12 if drule == "iztro" else hbx
                r = {"hour": BRANCHES[hbx] + "時"}
                r.update(flowLayer(chart, hi, pal, chart["sihuaSchool"]))
                return r
            if ttime:
                hbx = math.floor((ttime[0] + ttime[1] / 60 + 1) / 2) % 12
                hr = {"time": f"{pad_start(ttime[0], 2, '0')}:{pad_start(ttime[1], 2, '0')}"}
                hr.update(hourOf(hbx, ttime[0] >= 23 and lateZi))
                hz["hourly"] = hr
            if "hours" in a:
                hz["hours"] = [hourOf(h, False) for h in range(12)]
        out["horoscope"] = hz
        out["periodRules"] = periodRules
    return out


def _chart_size(a, default):
    size = num(a, "size", default)
    if not _isint(size) or size < 100 or size > 4000:
        raise ValueError("--size must be an integer 100..4000")
    return int(size)


def _write(file, svg):
    with open(file, "w", encoding="utf-8", newline="") as fh:
        fh.write(svg)


def c_ziwei_chart(a):
    size = _chart_size(a, 960)
    theme = str_(a, "theme", "light")
    if theme != "light" and theme != "dark":
        raise ValueError("--theme light|dark")
    if a.get("out") is True or a.get("out") == "":
        raise ValueError("--out FILE.svg")
    d = c_ziwei(a)
    school = str_(a, "school", "default")
    opts = [f"派 {school}", f"四化 {js_str(d['sihuaSchool'])}", f"亮度 {str_(a, 'brightness', 'zhongzhou' if school == 'zhongzhou' else 'default')}", f"閏月 {str_(a, 'leap-rule', 'split15')}"]
    if a.get("month-basis") == "jie":
        opts.append("月 jie")
    if "plate" in a and a["plate"] != "tian":
        opts.append(f"盤 {str_(a, 'plate')}")
    if a.get("twin") == "younger":
        opts.append("twin younger")
    title = str_(a, "title") if "title" in a and a["title"] is not True else "紫微斗數命盤"
    svg = renderZiweiChart(d, {"size": size, "dark": theme == "dark", "title": title, "options": opts})
    if "out" not in a:
        return svg
    file = str_(a, "out")
    _write(file, svg)
    hz = d.get("horoscope")
    return {"file": file, "bytes": len(svg.encode("utf-8")), "size": size, "theme": theme, "title": title, "target": hz["target"] if hz else None,
            "mingPalace": d["mingPalace"], "bodyPalace": d["bodyPalace"]}


def c_qimen(a):
    o = qimenOptions(a)
    birthYear, male = UNDEF, UNDEF
    if "birth-year" in a or "sex" in a:
        if "birth-year" not in a or "sex" not in a:
            raise ValueError("--birth-year and --sex go together (年命: 本命 + 行年)")
        birthYear = num(a, "birth-year")
        if not _isint(birthYear) or birthYear < 1600 or birthYear > 2400:
            raise ValueError("--birth-year must be an integer 1600-2400")
        birthYear = int(birthYear)
        sx = str_(a, "sex", "").lower()
        male = sx in MALE
        if not male and sx not in FEMALE:
            raise ValueError("--sex m|f")
    t = moment(a)
    oo = dict(o)
    oo.update({"ju": num(a, "ju") if "ju" in a else UNDEF, "dun": str_(a, "dun") if "dun" in a else UNDEF, "birthYear": birthYear, "male": male, "hiddenStems": bool(a.get("hidden-stems"))})
    info = inputEcho(t)
    return qimenChart(t["jdUt"], t["localDay"], t["hours"], oo, info)


def c_qimen_chart(a):
    size = _chart_size(a, 900)
    theme = str_(a, "theme", "light")
    if theme != "light" and theme != "dark":
        raise ValueError("--theme light|dark")
    if a.get("out") is True or a.get("out") == "":
        raise ValueError("--out FILE.svg")
    d = c_qimen(a)
    title = str_(a, "title") if "title" in a and a["title"] is not True else "奇門遁甲盤"
    svg = renderQimenChart(d, {"size": size, "dark": theme == "dark", "title": title})
    if "out" not in a:
        return svg
    file = str_(a, "out")
    _write(file, svg)
    return {"file": file, "bytes": len(svg.encode("utf-8")), "size": size, "theme": theme, "title": title, "ju": f"{d['ju']['dun']}{js_str(d['ju']['number'])}局", "xunShou": d["xunShou"],
            "zhiFu": {"star": d["zhiFu"]["star"], "palace": d["zhiFu"]["palace"]}, "zhiShi": {"gate": d["zhiShi"]["gate"], "palace": d["zhiShi"]["palace"]}}


DIRS = {"N": 1, "NE": 8, "E": 3, "SE": 4, "S": 9, "SW": 2, "W": 7, "NW": 6, "北": 1, "東北": 8, "東": 3, "東南": 4, "南": 9, "西南": 2, "西": 7, "西北": 6}


def c_qimen_select(a):
    """scan 時辰 by 時辰 at the 時辰 midpoints (even hours of the effective time) between two local dates"""
    lon = num(a, "lon") if "lon" in a else 120
    mode = str_(a, "time-mode", "true-solar" if a.get("true-solar") else "clock")
    if mode != "clock" and "lon" not in a:
        raise ValueError("--lon is required for solar-time modes")
    o = qimenOptions(a, True)
    dayScope = o["scope"] == "day"
    purpose = str_(a, "purpose", "general")
    if purpose not in PURPOSES:
        raise ValueError(f"--purpose {'|'.join(PURPOSES)}")
    factors = []
    if "factors" in a:
        want = [x.strip() for x in str_(a, "factors", "").split(",")]
        want = [x for x in want if x]
        if not want or any(x != "all" and x not in FACTORS for x in want):
            raise ValueError(f"--factors all or a comma list of {','.join(FACTORS)}")
        factors = [x for x in FACTORS if "all" in want or x in want]
    person = None
    bm = birthOf(a)
    if bm and "birth-year" in a:
        raise ValueError("give either --birth or --birth-year, not both")
    if bm:
        bp = fourPillars(bm["jdUt"], bm["localDay"], bm["hours"], bool(a.get("late-zi")))
        cy = calendarFromJd(bm["jdUt"])["year"]
        person = {"basis": "--birth", "birth": bm["label"], "male": bm["male"], "day": bp["dayIdx"], "year": bp["yearIdx"],
                  "birthYear": cy if (cy - 4) % 60 == bp["yearIdx"] else cy - 1, "hourKnown": bm["hourKnown"]}
    elif "birth-year" in a or "sex" in a:
        if "birth-year" not in a or "sex" not in a:
            raise ValueError("--sex goes with --birth DATE or --birth-year Y (年命)")
        by = num(a, "birth-year")
        if not _isint(by) or by < 1600 or by > 2400:
            raise ValueError("--birth-year must be an integer 1600-2400")
        by = int(by)
        person = {"basis": "--birth-year", "male": sexOf(a), "year": (by - 4) % 60, "birthYear": by}
    af = dict(a)
    af["date"], af["time"] = str_(a, "from"), "00:00"
    frm = momentFrom(af, "", lon)
    at = dict(a)
    at["date"], at["time"] = str_(a, "to"), "23:59"
    to = momentFrom(at, "", lon)
    if to["jdUt"] - frm["jdUt"] > (367 if dayScope else 31):
        raise ValueError("window max 366 days" if dayScope else "window max 31 days")
    if dayScope and "hours" in a:
        raise ValueError("--hours does not apply to --scope day")
    fo = frm.get("tzOffsetMinutes")
    fo = 0 if fo is None or fo is UNDEF else fo
    off = fo / 1440
    hw = None
    if "hours" in a:
        m = _rx(r"^(\d{1,2})-(\d{1,2})$", str_(a, "hours"))
        if not m or int(m[1]) > 24 or int(m[2]) > 24:
            raise ValueError("--hours HH-HH, e.g. 07-21")
        hw = [int(m[1]), int(m[2])]

    def inWindow(h):
        return not hw or ((hw[0] <= h < hw[1]) if hw[0] <= hw[1] else (h >= hw[0] or h < hw[1]))
    dir_ = None
    if "direction" in a:
        v = str_(a, "direction").upper()
        dir_ = int(v) if re.match(r"^[1-9]\Z", v, re.ASCII) and v != "5" else DIRS.get(v, DIRS.get(str_(a, "direction")))
        if not dir_:
            raise ValueError("--direction N|NE|E|SE|S|SW|W|NW or palace 1-9 (not 5)")
    charts = []

    def fmt(jd):
        c = calendarFromJd(jd)
        hm = hhmm(js_mod(jd + 0.5, 1) * 24)
        return f"{_ymd(c)} {hm}"
    if dayScope:  # 日家: one chart per local civil date, cast at 12:00 local clock
        d0, d1 = math.floor(frm["jdUt"] + off + 0.5), math.floor(to["jdUt"] + off + 0.5)
        for d in range(d0, d1 + 1):
            jdUt = d - off
            ch = qimenChart(jdUt, d, 12, o, {})
            charts.append({"chart": ch, "jdUt": jdUt, "clock": f"{fmt(jdUt + off)[0:10]} (日家, day {ch['pillars']['day']})"})
    else:
        clock = math.ceil((frm["jdUt"] + off + 0.5) * 12) / 12 - 0.5
        lim = to["jdUt"] + off
        while clock <= lim:
            cur = clock
            clock += 1 / 12
            if js_mod(js_round(js_mod(cur + 0.5, 1) * 24), 2) != 0:
                continue
            jdUt = cur - off
            if mode != "clock":  # shift so the EFFECTIVE (solar) time sits on the 時辰 midpoint
                e = effTime(jdUt, 0, mode, lon)
                target = js_round(e["hours"] / 2) * 2
                jdUt -= (js_mod(js_mod(e["hours"] - target, 24) + 36, 24) - 12) / 24
            e = effTime(jdUt, fo, mode, lon)
            hours = js_mod(js_round(e["hours"]), 24)
            br = BRANCHES[math.floor((hours + 1) / 2) % 12]
            startClock, endClock = jdUt + off - 1 / 24, jdUt + off + 1 / 24
            if not inWindow(js_mod(jdUt + off + 0.5, 1) * 24):
                continue
            label = f"{br}時 {fmt(startClock)} – {fmt(endClock)[11:]} (local clock)" + (f" [{mode} {pad_start(hours, 2, '0')}:00 ±1h]" if mode != "clock" else "")
            charts.append({"chart": qimenChart(jdUt, e["localDay"], hours, o, {}), "jdUt": jdUt, "clock": label})
    res = {"from": str_(a, "from"), "to": str_(a, "to"), "tz": str_(a, "tz", "UTC"), "timeMode": mode}
    if hw:
        res["hours"] = str_(a, "hours")
    if dir_:
        res["direction"] = dir_
    if dayScope:
        res["scope"] = "日家 (day selection; pick the hour within the chosen day with --scope hour)"
    res.update(qimenSelect(charts, purpose, num(a, "top", 8), dir_, dayScope, factors, person))
    return res


def c_zeri(a):
    """擇日: one almanac day per local civil date between --from and --to (inclusive, at most 366 days)"""
    purpose = "" if a.get("purpose") is True else str_(a, "purpose", "general")
    if purpose not in ZERI_PURPOSES:
        raise ValueError(f"--purpose {'|'.join(ZERI_PURPOSES)}")
    tiande = "" if a.get("tiande") is True else str_(a, "tiande", "almanac")
    if tiande not in TIANDE_RULES:
        raise ValueError(f"--tiande {'|'.join(TIANDE_RULES)}")
    top = num(a, "top") if "top" in a else 10
    if not _isint(top) or top < 1 or top > 400:
        raise ValueError("--top must be an integer 1-400")
    top = int(top)
    lon = num(a, "lon") if "lon" in a else 120
    tz = str_(a, "tz", "UTC")

    def day(k):
        m = _rx(r"^(\d{4})-(\d{1,2})-(\d{1,2})$", str_(a, k, ""))
        if not m or int(m[2]) < 1 or int(m[2]) > 12 or int(m[3]) < 1 or int(m[3]) > 31 or int(m[1]) < 1600 or int(m[1]) > 2400:
            raise ValueError(f"--{k} YYYY-MM-DD")
        return js_round(julianDay(int(m[1]), int(m[2]), int(m[3]), 12))
    d0, d1 = day("from"), day("to")
    if d1 < d0 or d1 - d0 > 365:
        raise ValueError("--from/--to: window of 1-366 days")
    bm = birthOf(a)
    if not bm and "sex" in a:
        raise ValueError("--sex goes with --birth")
    person = None
    if bm:
        bp = fourPillars(bm["jdUt"], bm["localDay"], bm["hours"], bool(a.get("late-zi")))
        bz = baziChart(bm, {"male": bm["male"], "lateZi": bool(a.get("late-zi")), "noHour": not bm["hourKnown"], "year": calendarFromJd(d0)["year"], "luckCount": 1}, {})
        fy = bz["usefulGodCandidates"]["fuyi"]
        pl = {"year": bp["yearIdx"], "month": bp["monthIdx"], "day": bp["dayIdx"]}
        if bm["hourKnown"]:
            pl["hour"] = bp["hourIdx"]
        person = {"pillars": pl, "male": bm["male"], "birth": bm["label"], "favourable": [x["element"] for x in fy["favourable"]],
                  "unfavourable": [x["element"] for x in fy["unfavourable"]], "fuyiVerdict": fy["verdict"]}
    days = []
    for d in range(d0, d1 + 1):
        c = calendarFromJd(d)
        days.append(zeriDay(c["year"], c["month"], c["day"], tz, lon, lunarText))
    res = {"from": str_(a, "from"), "to": str_(a, "to"), "tz": tz}
    res.update(zeriSelect(days, purpose, top, person, bool(a.get("shichen")), tiande))
    return res


def c_bazi(a):
    sx = str_(a, "sex" if "sex" in a else "gender", "").lower()
    male, female = sx in MALE, sx in FEMALE
    if not male and not female:
        raise ValueError("--sex m|f is required (it sets the 大運 direction)")
    day = strictDay(a, "day") if "day" in a else None
    scan = None
    if "days-from" in a or "days-to" in a:
        if "days-from" not in a or "days-to" not in a:
            raise ValueError("--days-from and --days-to go together")
        if day is not None:
            raise ValueError("give either --day or --days-from/--days-to, not both")
        f, t2 = strictDay(a, "days-from"), strictDay(a, "days-to")
        if t2 < f or t2 - f > 365:
            raise ValueError("--days-from/--days-to: window of 1-366 days")
        top = num(a, "top") if "top" in a else 10
        if not _isint(top) or top < 1 or top > 366:
            raise ValueError("--top must be an integer 1-366")
        scan = {"from": f, "to": t2, "top": int(top)}
    elif "top" in a:
        raise ValueError("--top goes with --days-from/--days-to")
    if day is None and not scan and ("hours" in a or "purpose" in a):
        raise ValueError("--hours/--purpose go with --day or --days-from/--days-to")
    purpose = str_(a, "purpose", "general")
    if purpose not in BAZI_DAY_PURPOSES:
        raise ValueError(f"--purpose {'|'.join(BAZI_DAY_PURPOSES)}")
    rng = rangeOf(a, ["year", "day", "days-from", "days-to"], "--from/--to cannot be combined with --year, --day or --days-from/--days-to")
    t = moment(a)
    pz = {"tz": periodTzOf(a, a["tz"] if isinstance(a.get("tz"), str) else "UTC"), "lon": num(a, "lon") if "lon" in a else 120}
    dayYear = None
    if day is not None:
        cy = calendarFromJd(day)["year"]
        yi = fourPillars(dayEndUt(day, pz), day, 12)["yearIdx"]
        dayYear = cy if MOD60(cy - 4) == yi else cy - 1
    if "year" in a:
        year = num(a, "year")
    elif dayYear is not None:
        year = dayYear
    else:
        year = _time.gmtime().tm_year  # new Date().getUTCFullYear()
    lc = num(a, "luck-count") if "luck-count" in a else 10
    if not _isint(year) or year < 1600 or year > 2400:
        raise ValueError("--year must be an integer 1600-2400")
    if not _isint(lc) or lc < 1 or lc > 15:
        raise ValueError("--luck-count must be an integer 1-15")
    year, lc = int(year), int(lc)
    v = {}
    for k in BAZI_VARIANTS:
        x = str_(a, k, BAZI_VARIANTS[k][0])
        if x not in BAZI_VARIANTS[k]:
            raise ValueError(f"--{k} {'|'.join(BAZI_VARIANTS[k])}")
        v[k] = x
    if v["guiren"] == "split" and a.get("no-hour"):
        raise ValueError("--guiren split needs the birth hour (not with --no-hour)")
    o = {"male": male, "lateZi": bool(a.get("late-zi")), "noHour": bool(a.get("no-hour")), "year": year, "luckCount": lc}
    o.update(v)
    o.update({"gongjia": bool(a.get("gongjia")), "resolve": bool(a.get("resolve"))})
    if day is not None:
        o["day"] = day
    if scan:
        o["scan"] = scan
    o.update({"dayHours": bool(a.get("hours")), "purpose": purpose, "pz": pz})
    if rng:
        o["range"] = rng
    return baziChart(t, o, inputEcho(t))


def c_wuyun(a):
    """五運六氣 of a 運氣 year (--year), of the year containing a moment (--date), or a per-year list (--from-year/--to-year)"""
    rng = "from-year" in a or "to-year" in a
    modes = (1 if "year" in a else 0) + (1 if "date" in a else 0) + (1 if rng else 0)
    if modes == 0:
        raise ValueError("give --year Y, --date YYYY-MM-DD --tz Z, or --from-year A --to-year B")
    if modes > 1:
        raise ValueError("give only one of --year, --date, --from-year/--to-year")
    if "time" in a and "date" not in a:
        raise ValueError("--time goes with --date")
    v = {}
    for k in WY_VARIANTS:
        x = "" if a.get(k) is True else str_(a, k, WY_VARIANTS[k][0])
        if x not in WY_VARIANTS[k]:
            raise ValueError(f"--{k} {'|'.join(WY_VARIANTS[k])}")
        v[k] = x
    if rng:
        if "from-year" not in a or "to-year" not in a:
            raise ValueError("--from-year and --to-year go together")
        if any(k in a for k in ("year-start", "yun-steps", "keyun-taishao", "zhongyun-shift", "qi-steps", "yun-hour", "gande-hour", "mai-school", "tz")):
            raise ValueError("--year-start/--yun-steps/--keyun-taishao/--zhongyun-shift/--qi-steps/--yun-hour/--gande-hour/--mai-school/--tz do not apply to --from-year/--to-year")
        A, B = num(a, "from-year"), num(a, "to-year")
        if not _isint(A) or not _isint(B) or A < 1600 or B > 2399 or B < A or B - A > 199:
            raise ValueError("--from-year/--to-year: integers 1600-2399, from <= to, at most 200 years")
        A, B = int(A), int(B)
        return {"input": {"fromYear": A, "toYear": B}, "conventions": {"pingqi": v["pingqi"]}, "years": [wuyunBrief(y, v["pingqi"]) for y in range(A, B + 1)]}
    o = wyOpts(v)
    if "year" in a:
        Y = num(a, "year")
        if not _isint(Y) or Y < 1600 or Y > 2399:
            raise ValueError("--year must be an integer 1600-2399")
        Y = int(Y)
        tz = str_(a, "tz", "+08:00")
        if tz.upper() == "LMT":
            raise ValueError("--tz: give an IANA zone or ±HH:MM (LMT needs a longitude)")
        return wuyunYear(Y, o, tz, {"year": Y, "tz": tz})
    if "tz" not in a or a["tz"] is True:
        raise ValueError("--date needs --tz <IANA zone|±HH:MM>")
    tz = str_(a, "tz")
    if tz.upper() == "LMT":
        raise ValueError("--tz: give an IANA zone or ±HH:MM (LMT needs a longitude)")
    dm = _rx(r"^(\d{4})-(\d{1,2})-(\d{1,2})$", str_(a, "date", ""))
    dim = [31, 29 if (int(dm[1]) % 4 == 0 and (int(dm[1]) % 100 != 0 or int(dm[1]) % 400 == 0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][int(dm[2]) - 1] if dm and 1 <= int(dm[2]) <= 12 else 0
    if not dm or int(dm[2]) < 1 or int(dm[2]) > 12 or int(dm[3]) < 1 or int(dm[3]) > dim or int(dm[1]) < 1601 or int(dm[1]) > 2399:
        raise ValueError("--date YYYY-MM-DD (a real date, 1601-2399)")
    tm = _rx(r"^(\d{1,2}):(\d{2})$", str_(a, "time", "12:00"))
    if not tm or int(tm[1]) > 23 or int(tm[2]) > 59:
        raise ValueError("--time HH:MM")
    y = int(dm[1])
    jd = localToJdUt(y, int(dm[2]), int(dm[3]), int(tm[1]), int(tm[2]), 0, tz, 0)["jdUt"]
    Y = y - 1 if jd < wuyunStart(y, o) else y
    inp = {"date": f"{dm[1]}-{dm[2].rjust(2, '0')}-{dm[3].rjust(2, '0')}", "time": f"{tm[1].rjust(2, '0')}:{tm[2]}", "tz": tz, "utc": isoFromJd(jd), "local": isoAt(jd, tz)}
    return wuyunYear(Y, o, tz, inp, jd)


def c_wuyun_chart(a):
    size = _chart_size(a, 960)
    theme = str_(a, "theme", "light")
    if theme != "light" and theme != "dark":
        raise ValueError("--theme light|dark")
    view = "" if a.get("view") is True else str_(a, "view", "combined")
    if view not in ("combined", "wuyun", "liuqi"):
        raise ValueError("--view combined|wuyun|liuqi")
    if a.get("out") is True or a.get("out") == "":
        raise ValueError("--out FILE.svg")
    d = c_wuyun(a)
    title = str_(a, "title") if "title" in a and a["title"] is not True else "五運六氣圖"
    svg = renderWuyunChart(d, {"size": size, "dark": theme == "dark", "title": title, "view": view})
    if "out" not in a:
        return svg
    file = str_(a, "out")
    _write(file, svg)
    return {"file": file, "bytes": len(svg.encode("utf-8")), "size": size, "theme": theme, "title": title, "view": view, "year": d["yunqiYear"]["year"], "ganzhi": d["yunqiYear"]["ganzhi"],
            "suiYun": d["suiYun"]["label"], "siTian": d["siTian"]["qi"], "zaiQuan": d["zaiQuan"]["qi"]}


def c_taiyi(a):
    if "text" in a and a["text"] is not True:
        raise ValueError("--text takes no value")
    r = taiyiCmd(a, {"moment": moment, "inputEcho": inputEcho, "sexOf": sexOf})
    return taiyiText(r) if a.get("text") else r


def zwOpt(a, k, vals):
    v = "" if a.get(k) is True else str_(a, k, vals[0])
    if v not in vals:
        raise ValueError(f"--{k} {'|'.join(vals)}")
    return v


# ------------------------------------------------------------------ 梅花易數 (meihua)
MH_CASTS = ["ymdh", "numbers", "count", "strokes", "tones", "length", "length-chi", "object", "hexagram"]
MH_ECHO = ["ymdh", "numbers", "count", "count2", "strokes", "tones", "chars", "length", "length-chi", "object", "direction", "hexagram", "moving", "hour", "add", "month-branch"]
MH_PUNCT = " \t，。、？！：；「」『』（）《》〈〉…—·,.;:!?'\"()[]-"


def mhVal(a, k):
    if k not in a:
        return None
    v = a[k]
    if v is True or v == "":
        raise ValueError(f"--{k} needs a value")
    return str(v)


def mhInts(s):
    p = s.split(",")
    if any(not re.fullmatch(r"[0-9]{1,7}", x) for x in p):
        return None
    n = [int(x) for x in p]
    return None if any(v < 1 or v > 1000000 for v in n) else n


def mhBranch(s):
    if re.fullmatch(r"[0-9]{1,2}", s):
        n = int(s)
        return n - 1 if 1 <= n <= 12 else -1
    b = s[:-1] if s.endswith("時") else s
    return BRANCHES.index(b) if b in BRANCHES else -1


def _mh_find(terms, k):
    return next(t for t in terms if t["key"] == k)["value"]


def mhSum(terms, keys):
    return sum(_mh_find(terms, k) for k in keys)


def mhExpr(terms, keys):
    return "+".join(js_str(_mh_find(terms, k)) for k in keys)


def c_meihua(a):
    given = [k for k in MH_CASTS if k in a]
    charsOnly = "chars" in a and "strokes" not in a and "tones" not in a
    if len(given) + (1 if charsOnly else 0) > 1:
        raise ValueError("give one cast: the moment (default), --ymdh, --numbers, --count, --strokes, --tones, --chars, --length, --length-chi, --object/--direction or --hexagram")
    method = given[0] if given else "chars" if charsOnly else "time"
    if ("direction" in a) != (method == "object"):
        raise ValueError("--object and --direction go together")
    if "count2" in a and method != "count":
        raise ValueError("--count2 goes with --count")
    if ("moving" in a) != (method == "hexagram"):
        raise ValueError("--hexagram and --moving go together")
    ziDay, leapM, seasonBasis = zwOpt(a, "zi-day", ["same", "next"]), zwOpt(a, "leap-month", ["same", "next"]), zwOpt(a, "season-basis", ["jie", "lunar"])
    countLower, numSys = zwOpt(a, "count-lower", ["sum", "hour"]), zwOpt(a, "number-system", ["xiantian", "luoshu"])
    posture = "" if "posture" not in a else zwOpt(a, "posture", ["walking", "sitting", "standing"])
    if "add-hour" in a and a["add-hour"] is not True:
        raise ValueError("--add-hour takes no value")
    addHour = a.get("add-hour") is True
    mbS = mhVal(a, "month-branch")
    mb = -1 if mbS is None else (BRANCHES.index(mbS) if mbS in BRANCHES else -1)
    if mbS is not None and mb < 0:
        raise ValueError("--month-branch 子|丑|寅|卯|辰|巳|午|未|申|酉|戌|亥 (the month branch for the season)")
    if mbS is not None and "season-basis" in a:
        raise ValueError("give either --month-branch or --season-basis")
    hS = mhVal(a, "hour")
    hourIdx = -1 if hS is None else mhBranch(hS)
    if hS is not None and hourIdx < 0:
        raise ValueError("--hour 子|丑|寅|卯|辰|巳|午|未|申|酉|戌|亥 (or the 時辰 number 1-12)")
    if hS is not None and "time" in a:
        raise ValueError("give either --hour or --time")
    charCast = method in ("strokes", "tones", "chars")
    addS = mhVal(a, "add")
    add = [] if addS is None else mhInts(addS)
    if add is None:
        raise ValueError("--add: whole numbers >= 1, comma-separated (one surname's strokes, or both for a marriage)")
    if addS is not None and method != "time" and method != "ymdh":
        raise ValueError("--add goes with a time cast (起卦加數例: the surname strokes are added to the date sum)")
    if addHour and not charCast and method != "length":
        raise ValueError("--add-hour goes with a character cast (--strokes/--tones/--chars) or --length")
    if "count-lower" in a and method != "numbers" and method != "count":
        raise ValueError("--count-lower goes with one count (--count N or --numbers N)")
    if "number-system" in a and method != "object":
        raise ValueError("--number-system goes with --object/--direction (luoshu = the 後天 numbers the book rejects)")
    if posture and method == "hexagram":
        raise ValueError("--posture needs a cast number (not with --hexagram)")
    needsHour = method in ("time", "numbers", "count", "length-chi", "object") or (addHour and (charCast or method == "length"))
    if hS is not None and (not needsHour or method == "ymdh"):
        raise ValueError("--hour is not used by this cast")
    terms = []
    kind, rule, source = "先天", "", ""
    upF, loF, liF = [], [], []
    fixedUp, fixedLo, fixedLine, upLabel, loLabel = -1, -1, 0, "", ""
    notes = []
    ymdhM, ymdhVals = 0, []

    def T(key, label, value):
        terms.append({"key": key, "label": label, "value": value})
    if method == "ymdh":
        p = mhVal(a, "ymdh").split(",")
        y = mhBranch(p[0]) if len(p) == 4 else -1
        h = mhBranch(p[3]) if len(p) == 4 else -1
        md = mhInts(p[1] + "," + p[2]) if len(p) == 4 else None
        if y < 0 or h < 0 or md is None or md[0] > 12 or md[1] > 30:
            raise ValueError("--ymdh Y,M,D,H: year branch (子…亥 or 1-12), lunar month 1-12, lunar day 1-30, 時辰 (子…亥 or 1-12), e.g. 辰,12,17,申")
        ymdhVals = [y + 1, md[0], md[1], h + 1]
        ymdhM = md[0]
    elif method in ("numbers", "count"):
        v = mhInts(mhVal(a, "numbers")) if method == "numbers" else mhInts(mhVal(a, "count"))
        if method == "numbers" and (v is None or len(v) > 2):
            raise ValueError("--numbers: one or two whole numbers >= 1, comma-separated (e.g. 3,8)")
        if method == "count" and (v is None or len(v) != 1):
            raise ValueError("--count: one whole number >= 1 (knocks, calls, things counted)")
        if method == "count" and "count2" in a:
            v2 = mhInts(mhVal(a, "count2"))
            if v2 is None or len(v2) != 1:
                raise ValueError("--count2: one whole number >= 1 (the second count)")
            v.append(v2[0])
        if "count-lower" in a and len(v) != 1:
            raise ValueError("--count-lower goes with one count (--count N or --numbers N)")
        if len(v) == 1:
            T("N", "the number given" if method == "numbers" else "the count", v[0])
            upF, loF, liF = ["N"], (["H"] if countLower == "hour" else ["N", "H"]), ["N", "H"]
            rule = "one count (VARIANT): upper = N, lower = H alone, line = N+H" if countLower == "hour" else "one count: upper = N, lower = N+H, line = N+H"
            source = "梅 卷一〈物數占例〉 「以時數配作下卦」; 附錄" if countLower == "hour" else "梅 卷一〈聲音占例〉 「數得幾數，起作上卦，加時數配作下卦」"
            if countLower == "hour":
                notes.append("VARIANT --count-lower hour: the lower trigram is the hour alone (〈物數占例〉; 附錄); the default is count + hour (〈聲音占例〉)")
        else:
            T("A", "the first number" if method == "numbers" else "the first count", v[0])
            T("B", "the second number" if method == "numbers" else "the second count", v[1])
            upF, loF, liF = ["A"], ["B"], ["A", "B", "H"]
            rule = "two counts: upper = A, lower = B, line = A+B+H"
            source = "梅 卷一〈鄰夜扣門借物占〉 (two counts), applied to two numbers the person gives" if method == "numbers" else "梅 卷一〈鄰夜扣門借物占〉 (1 knock, then 5)"
    elif method in ("strokes", "tones", "chars"):
        cS = mhVal(a, "chars")
        nChars, text = -1, ""
        if cS is not None:
            if re.fullmatch(r"[0-9]{1,3}", cS):
                nChars = int(cS)
            else:
                text = cS
                nChars = len([ch for ch in cS if ch not in MH_PUNCT])
        if method == "strokes":
            v = mhInts(mhVal(a, "strokes"))
            n = nChars if nChars >= 0 else 0 if v is None else len(v)
            if v is None or not ((n == 1 and len(v) == 2) or ((n == 2 or n == 3) and len(v) == n)):
                raise ValueError("--strokes: one count per character for 2 or 3 characters (e.g. 7,8), or left,right for one character with --chars 1 (or --chars <the character>)")
            if n == 1:
                T("L", f"left strokes (陽畫){' of ' + text if text else ''}", v[0])
                T("R", "right strokes (陰畫)", v[1])
                upF, loF, liF = ["L"], ["R"], ["L", "R"]
                rule = "一字占 (太極): upper = the left strokes, lower = the right strokes, line = all strokes"
                notes.append("one character: left / right stroke counts as given (the book's left / right rule is ambiguous; 楷書 only)")
            else:
                ch = [c for c in text if c not in MH_PUNCT]
                for i, k in enumerate(["A", "B", "C"][:n]):
                    T(k, f"strokes of character {i + 1}{' ' + ch[i] if ch else ''}", v[i])
                upF = ["A"]
                loF = ["B"] if n == 2 else ["B", "C"]
                liF = ["A", "B"] if n == 2 else ["A", "B", "C"]
                rule = ("二字占 (兩儀): upper = strokes of the first, lower = of the second, line = both" if n == 2
                        else "三字占 (三才): upper = strokes of the first, lower = of the second and third, line = all")
            source = "梅 卷一〈字占〉〈一字占至十一字占〉; 西林寺牌額占 (no hour)"
            notes.append("stroke counts as given: the book's counts differ from modern ones (西 7, 田 6, 韓 21 against 6, 5, 17); say which basis was used")
        elif method == "tones":
            p = mhVal(a, "tones").split(",")
            v = [int(x) if x in ("1", "2", "3", "4") else (["平", "上", "去", "入"].index(x) + 1 if x in ("平", "上", "去", "入") else 0) for x in p]
            if any(x < 1 for x in v) or len(v) < 4 or len(v) > 10:
                raise ValueError("--tones: 4-10 tones, one per character: 1|平 2|上 3|去 4|入 (e.g. 1,4,3,3,1,1)")
            if nChars >= 0 and nChars != len(v):
                raise ValueError(f"--tones: one tone per character of --chars ({js_str(nChars)} characters, {js_str(len(v))} tones)")
            k = len(v) // 2
            s1, s2 = sum(v[:k]), sum(v[k:])
            ch = [c for c in text if c not in MH_PUNCT]
            T("U", f"tone sum of characters 1-{k}{' (' + ''.join(ch[:k]) + ')' if ch else ''}", s1)
            T("L", f"tone sum of characters {k + 1}-{len(v)}{' (' + ''.join(ch[k:]) + ')' if ch else ''}", s2)
            upF, loF, liF = ["U"], ["L"], ["U", "L"]
            rule = "四字以上 by tones (平1 上2 去3 入4): upper = the first half's sum, lower = the second half's (odd: the fewer characters above), line = both"
            source = "梅 卷一〈字占〉〈一字占至十一字占〉; 附錄; 今日動靜如何 (no hour)"
            notes.append("tones as given: the book's tones are classical (平上去入, 全濁上 read 去); Mandarin tones are not the book's")
        else:
            if nChars < 11 or nChars > 100:
                raise ValueError("--chars: 11-100 characters (or their number) for a count cast; 1-3 characters need --strokes, 4-10 --tones")
            k = nChars // 2
            T("U", f"characters in the first half (1-{k})", k)
            T("L", f"characters in the second half ({k + 1}-{nChars})", nChars - k)
            upF, loF, liF = ["U"], ["L"], ["U", "L"]
            rule = "十一字以上: upper = the characters in the first half, lower = in the second half (odd: the fewer above), line = all characters"
            source = "梅 卷一〈一字占至十一字占〉 「止用字數」"
    elif method in ("length", "length-chi"):
        v = mhInts(mhVal(a, method))
        if v is None or len(v) != 2:
            raise ValueError("--length 丈,尺: two whole numbers >= 1 (寸 are ignored)" if method == "length" else "--length-chi 尺,寸: two whole numbers >= 1 (分 are ignored)")
        if method == "length":
            T("丈", "丈", v[0])
            T("尺", "尺", v[1])
            upF, loF, liF = ["丈"], ["尺"], ["丈", "尺"]
            rule, source = "丈尺占: upper = 丈, lower = 尺, line = 丈+尺 (寸 ignored, no hour)", "梅 卷一〈丈尺占〉"
        else:
            T("尺", "尺", v[0])
            T("寸", "寸", v[1])
            upF, loF, liF = ["尺"], ["寸"], ["尺", "寸", "H"]
            rule, source = "尺寸占: upper = 尺, lower = 寸, line = 尺+寸+H (分 ignored)", "梅 卷一〈尺寸占〉 「合尺寸之數加時取爻」"
    elif method == "object":
        oS, dS = mhVal(a, "object"), mhVal(a, "direction")
        o, d = mhObjectTri(oS), mhDirectionTri(dS)
        if o < 0:
            raise ValueError("--object: a trigram (乾 兌 離 震 巽 坎 艮 坤), its image (天 澤 火 雷 風 水 山 地), or a word of the core table (老人, 少女, 牛, 黑 … ; cn help)")
        if d < 0:
            raise ValueError("--direction: 北|東北|東|東南|南|西南|西|西北 (or N|NE|E|SE|S|SW|W|NW, or a trigram)")
        ls = numSys == "luoshu"
        kind, fixedUp, fixedLo = "後天", o, d
        upLabel, loLabel = f"the thing: {oS} → {MH_TRI[o]}", f"the direction: {dS} → {MH_TRI[d]} (後天 layout)"
        T("U", f"{'洛書' if ls else '先天'} number of the thing's trigram {MH_TRI[o]}", mhTriNumber(o, ls))
        T("L", f"{'洛書' if ls else '先天'} number of the direction's trigram {MH_TRI[d]}", mhTriNumber(d, ls))
        liF = ["U", "L", "H"]
        rule = "後天 端法: upper = the thing's trigram, lower = the direction's trigram, line = their numbers + H"
        source = "梅 卷一〈物卦起例〉〈為人占〉〈占動物〉; 卷二〈先天後天論〉 「後天起卦定爻必加時」"
        if ls:
            notes.append("NON-BOOK --number-system luoshu: the 洛書 numbers (坎1 坤2 震3 巽4 乾6 兌7 艮8 離9) that 梅 卷二〈先天後天論〉 rejects")
    elif method == "hexagram":
        q = mhVal(a, "hexagram")
        hx = mhHexByQuery(q)
        mS = mhVal(a, "moving")
        if not hx:
            raise ValueError("--hexagram: a King Wen number 1-64, a name (革) or a long name (澤火革)")
        if not re.fullmatch(r"[1-6]", mS):
            raise ValueError("--moving 1-6 (the moving line, counted from the bottom)")
        kind, fixedUp, fixedLo, fixedLine, upLabel, loLabel = "given", hx[0], hx[1], int(mS), "given", "given"
        rule, source = "a given hexagram and moving line (no casting arithmetic)", "—"
    if addHour:
        liF.append("H")
        rule += " (+H: --add-hour)"
        notes.append("VARIANT --add-hour: the hour is added to the line (「取爻當以時加之」); 〈丈尺占〉 names no hour" if method == "length"
                     else "VARIANT --add-hour: the hour is added to the line (「取爻當以時加之」, 卷一〈爻以六除〉); the book's 字占 examples add none")
    useMoment = method == "time" or (needsHour and hourIdx < 0) or any(k in a for k in ("date", "utc", "jd", "time", "tz"))
    if not useMoment and ("zi-day" in a or "leap-month" in a):
        raise ValueError("--zi-day/--leap-month need a moment (--date/--time/--tz)")
    if seasonBasis == "lunar" and not useMoment and method != "ymdh":
        raise ValueError("--season-basis lunar needs a lunar month (a time cast, --ymdh or --date)")
    t, D, hb, mUsed, dayIdx, jieB, cal = None, -1, -1, 0, -1, -1, None
    if useMoment:
        t = moment(a, True)
        D = t["localDay"] + (1 if t["hours"] >= 23 and ziDay == "next" else 0)
        hb = math.floor((t["hours"] + 1) / 2) % 12
        l = lunarFromDay(D)
        p = fourPillars(t["jdUt"], t["localDay"], t["hours"], ziDay == "same")
        mUsed = l["month"] % 12 + 1 if l["leap"] and leapM == "next" else l["month"]
        dayIdx, jieB = p["dayIdx"], p["monthIdx"] % 12
        yi = (l["year"] - 4) % 60
        cal = {"date": ymdOf(D), "lunar": {"year": l["year"], "yearGanzhi": gz(yi), "yearBranch": BRANCHES[yi % 12], "month": l["month"], "leap": l["leap"], "day": l["day"],
                                         "textZh": lunarText(l["month"], l["day"], l["leap"])},
               "pillars": {"year": p["year"], "month": p["month"], "day": p["day"], "hour": p["hour"]}, "shichen": BRANCHES[hb] + "時", "monthBranchByJie": BRANCHES[jieB]}
        if method == "time":
            T("Y", f"year branch {BRANCHES[yi % 12]} (lunar year {gz(yi)}, from 正月初一)", yi % 12 + 1)
            T("M", f"lunar month {'閏' if l['leap'] else ''}{js_str(l['month'])}{(' (counted as the next month)' if leapM == 'next' else ' (its own number)') if l['leap'] else ''}", mUsed)
            T("D", f"lunar day {js_str(l['day'])}", l["day"])
            if l["leap"]:
                notes.append(f"leap month 閏{js_str(l['month'])}: M = {js_str(mUsed)} (--leap-month {leapM}; 梅 is silent, the default is the month's own number)")
            if yi % 12 != p["yearIdx"] % 12:
                notes.append(f"between 立春 and 春節: the year number is the lunar year's branch {BRANCHES[yi % 12]} (觀梅 「辰年十二月」); the 八字 year pillar is {p['year']}")
            if t["hours"] >= 23:
                notes.append("子時 23:00-24:00: H = 1 (子) with the next day's lunar day (--zi-day next)" if ziDay == "next"
                             else "子時 23:00-24:00: H = 1 (子) with the civil date's lunar day (default; 梅 is silent; --zi-day next takes the next day's)")
    if method == "ymdh":
        T("Y", f"year branch {BRANCHES[ymdhVals[0] - 1]}", ymdhVals[0])
        T("M", f"lunar month {js_str(ymdhVals[1])}", ymdhVals[1])
        T("D", f"lunar day {js_str(ymdhVals[2])}", ymdhVals[2])
    if method in ("time", "ymdh"):
        sk = ["S"] if len(add) == 1 else [f"S{i + 1}" for i in range(len(add))]
        for i, v in enumerate(add):
            T(sk[i], "surname strokes" if len(add) == 1 else f"surname strokes {i + 1}", v)
        upF = ["Y", "M", "D"] + sk
        loF = upF + ["H"]
        liF = upF + ["H"]
        rule = "年月日時起卦: upper = Y+M+D, lower = Y+M+D+H, line = Y+M+D+H" + (" (+ the surname strokes S: 起卦加數例)" if add else "")
        source = "梅 卷一〈年月日時起例〉; 附錄" + ("; 卷二〈起卦加數例〉" if add else "")
    H, hour = 0, None
    if "H" in liF or "H" in loF:
        hi = ymdhVals[3] - 1 if method == "ymdh" else hourIdx if hourIdx >= 0 else hb
        H = hi + 1
        hour = {"branch": BRANCHES[hi], "number": H, "from": "--ymdh" if method == "ymdh" else "--hour" if hourIdx >= 0 else "the moment"}
        T("H", f"時辰 {BRANCHES[hi]}", H)

    def modObj(f):
        s = mhSum(terms, f)
        return {"formula": "+".join(f), "expr": mhExpr(terms, f), "sum": s, "remainder": mhTriOf(s) + 1, "trigram": MH_TRI[mhTriOf(s)]}

    def fixObj(lab, i):
        return {"formula": lab, "trigram": MH_TRI[i], "number": i + 1}
    upper = fixObj(upLabel, fixedUp) if fixedUp >= 0 else modObj(upF)
    lower = fixObj(loLabel, fixedLo) if fixedLo >= 0 else modObj(loF)
    lineSum = 0 if method == "hexagram" else mhSum(terms, liF)
    line = {"formula": "given", "line": fixedLine} if method == "hexagram" else {"formula": "+".join(liF), "expr": mhExpr(terms, liF), "sum": lineSum, "line": mhLineOf(lineSum)}
    up = fixedUp if fixedUp >= 0 else mhTriOf(mhSum(terms, upF))
    lo = fixedLo if fixedLo >= 0 else mhTriOf(mhSum(terms, loF))
    mv = fixedLine if method == "hexagram" else mhLineOf(lineSum)
    monthBranch, basis = -1, ""
    if mb >= 0:
        monthBranch, basis = mb, "given (--month-branch)"
    elif seasonBasis == "lunar":
        m = ymdhM if method == "ymdh" else mUsed
        monthBranch, basis = (m + 1) % 12, "lunar month (--season-basis lunar: 正月 = 寅)"
    elif t:
        monthBranch, basis = jieB, "month branch by 節 (the month pillar)"
    if monthBranch < 0:
        notes.append("no season (卦氣 旺 / 衰 not given): add --date (month by 節), --season-basis lunar with --ymdh, or --month-branch")
    an = meihuaAnalysis(up, lo, mv, {"kind": kind, "castNumber": -1 if method == "hexagram" else lineSum, "monthBranch": monthBranch, "day": D, "dayIdx": dayIdx, "posture": posture})
    if "season" in an:
        an["season"] = {"basis": basis, **an["season"]}
    echo = {k: a[k] for k in MH_ECHO if k in a}
    opts = {"ziDay": ziDay, "leapMonth": leapM, "seasonBasis": seasonBasis, "countLower": countLower, "numberSystem": numSys, "addHour": addHour}
    if posture:
        opts["posture"] = posture
    inp = {"method": method, "given": echo, "options": opts}
    if t:
        inp["moment"] = inputEcho(t)
    cast = {"method": method, "kind": kind, "rule": rule, "source": source}
    if hour:
        cast["hour"] = hour
    cast["terms"] = terms
    cast["upper"] = upper
    cast["lower"] = lower
    cast["line"] = line
    out = {"input": inp}
    if cal:
        out["calendar"] = cal
    out["cast"] = cast
    out.update(an)
    out["notes"] = notes
    out["sources"] = {"cast": source, **MH_SOURCES}
    return out


# ------------------------------------------------------------------ 風水 (xuankong, bazhai); tables and rules in cnengine/fengshui.py
def fsTz(a):
    """--tz for building dates, 節 and 立春 instants and births (default +08:00; IANA zone, ±HH:MM or UTC; not LMT)."""
    if "tz" not in a:
        return "+08:00"
    tz = mhVal(a, "tz")
    if tz.upper() == "LMT":
        raise ValueError("--tz <IANA zone|±HH:MM|UTC> (LMT is not accepted)")
    if parseFixedOffset(tz) is not None:
        return tz
    try:
        zoneOffsetMinutes(tz, 0)
    except Exception:  # noqa: BLE001
        raise ValueError(f"--tz: unknown time zone '{tz}' (use an IANA name like Europe/London, or ±HH:MM, UTC)")
    return tz


FS_ROWS = [[4, 9, 2], [3, 5, 7], [8, 1, 6]]


def fsPal(h):
    return f"{FS_PAL_TRI[h]} ({FS_PAL_DIR[h]})"


def fsWhere(arr, v):
    return fsPal(next(h for h in FS_PATH if arr[h] == v))


def fsLichun(y):
    return sunAtLon(315, julianDay(y, 2, 4))


def fsMonth(y, m):
    def st(k):
        return fsLichun(y + 1) if k == 12 else sunAtLon((315 + 30 * k) % 360, julianDay(y, 2, 4) + 30.44 * k)
    return st(m), st(m + 1)


def fsYearMonth(a):
    yS, mS = mhVal(a, "year"), mhVal(a, "month")
    if yS is not None and mS is not None:
        raise ValueError("give either --year or --month (--month YYYY-MM also gives that year's star)")
    if yS is not None and (not _rx(r"^\d{4}$", yS) or int(yS) < 1600 or int(yS) > 2400):
        raise ValueError("--year YYYY (1600-2400): the 立春 year of the annual stars")
    mm = None if mS is None else _rx(r"^(\d{4})-(\d{2})$", mS)
    if mS is not None and (not mm or int(mm[2]) < 1 or int(mm[2]) > 12 or int(mm[1]) < 1600 or int(mm[1]) > 2400):
        raise ValueError("--month YYYY-MM (1600-2400): the solar month whose 節 falls in that calendar month")
    return yS, mS, mm


def fsOverlays(yS, mS, mm, z):
    """The year's (and month's) 紫白 board: --year Y or --month YYYY-MM (the solar month whose 節 falls in it)."""
    annual = monthly = ann = mon = None
    YY = 0
    if yS is not None or mm:
        YY = int(yS) if yS is not None else (int(mm[1]) - 1 if int(mm[2]) == 1 else int(mm[1]))
        st = fsAnnualStar(YY)
        a0, a1 = fsLichun(YY), fsLichun(YY + 1)
        yb = (YY - 4) % 12
        tsMt = 2 * yb + 1
        poMt = (tsMt + 12) % 24
        ann = fsFly(st, True)
        ss = fsSanSha(yb)
        annual = {"year": YY, "ganzhi": gz(YY - 4), "star": st, "name": FS_STAR_NAME[st], "start": localIso(a0, z), "startUtc": isoFromJd(a0), "end": localIso(a1, z), "endUtc": isoFromJd(a1),
                  "period": fsPeriodOfYear(YY)["period"], "fiveYellow": fsWhere(ann, 5), "twoBlack": fsWhere(ann, 2),
                  "taiSui": {"branch": BRANCHES[yb], "mountain": FS_MT[tsMt], "direction": FS_PAL_DIR[fsMtPalace(tsMt)]}, "suiPo": {"branch": BRANCHES[(yb + 6) % 12], "mountain": FS_MT[poMt], "direction": FS_PAL_DIR[fsMtPalace(poMt)]},
                  "sanSha": {"direction": ss["direction"], "branches": ss["branches"]},
                  "rule": "年紫白: the year star falls by one each 立春 year (2017 = 1) and is flown forward from the centre; the year starts at the 立春 instant (engine ephemeris). 太歲 = the year branch's mountain, 歲破 = the opposite mountain, 三煞 = 申子辰 S, 寅午戌 N, 亥卯未 W, 巳酉丑 E",
                  "source": "Sang pp.171-175 (table 1940-2019; the Institute's 5 Feb cut-off); Erl pp.427-429 (立春 to the minute); Wiki pp.42-43; VIP c87-88 (太歲 / 歲破 as 15° mountains; Yu p.27 uses 30° branch sectors); Yu p.28 (三煞)"}
    if mm:
        m = (int(mm[2]) + 10) % 12
        st = fsMonthStar(YY, m)
        m0, m1 = fsMonth(YY, m)
        mon = fsFly(st, True)
        monthly = {"month": mS, "solarYear": YY, "branch": BRANCHES[(m + 2) % 12], "ganzhi": gz(gzIndex(((((YY - 4) % 10) % 5) * 2 + 2 + m) % 10, (m + 2) % 12)), "jie": TERMS[((315 + 30 * m) % 360) // 15],
                   "star": st, "name": FS_STAR_NAME[st], "start": localIso(m0, z), "startUtc": isoFromJd(m0), "end": localIso(m1, z), "endUtc": isoFromJd(m1), "fiveYellow": fsWhere(mon, 5), "twoBlack": fsWhere(mon, 2),
                   "rule": "月紫白: the 寅 month's star is 8 in 子午卯酉 years, 5 in 辰戌丑未 years, 2 in 寅申巳亥 years and falls by one each solar month (from each 節, engine ephemeris); flown forward",
                   "source": "Erl p.432 (by the annual star 1-4-7 / 2-5-8 / 3-6-9); Wiki p.43 (by the year branch); 李 pp.119-120 (from the almanac)"}
    return annual, monthly, ann, mon, YY


def xuankongBoard(a):
    """Without --facing: the year's or month's board alone, the same for every building (feng-shui/GUIDE.md §4.1)."""
    for k in ("period", "date", "date-is", "heshi"):
        if k in a:
            raise ValueError(f"--{k} needs --facing (a building's chart); without --facing give only --year or --month")
    yS, mS, mm = fsYearMonth(a)
    tz = fsTz(a)
    z = {"tz": tz, "lon": 120}
    annual, monthly, ann, mon, YY = fsOverlays(yS, mS, mm, z)
    po = fsPeriodOfYear(YY)
    p = po["period"]
    y0 = po["cycleStart"] + 20 * (p - 1)
    yun = fsFly(p, True)
    period = {"number": p, "yuan": fsYuanOf(p), "trigram": FS_PERIOD_TRI[p], "years": f"{y0}–{y0 + 19}", "start": localIso(fsLichun(y0), z)[0:10], "end": prevDate(localIso(fsLichun(y0 + 20), z)[0:10]),
              "fiveYellow": fsWhere(yun, 5), "basis": "the period of the 立春 year of --year / --month"}
    palaces = []
    for h in range(1, 10):
        g = -1 if h == 5 else [1, 8, 3, 4, 9, 2, 7, 6].index(h)
        o = {"number": h, "palace": FS_PAL_TRI[h], "direction": FS_PAL_DIR[h], "directionZh": FS_PAL_DIR_ZH[h], "mountains": "" if g < 0 else "".join(FS_MT[g * 3:g * 3 + 3]), "yun": yun[h], "year": ann[h]}
        if mon:
            o["month"] = mon[h]
        palaces.append(o)
    grid = [" | ".join(f"{FS_PAL_DIR[h]} y{ann[h]}" + (f" m{mon[h]}" if mon else "") + f" ({yun[h]})" for h in r) for r in FS_ROWS]
    stars = [{"star": s, "name": FS_STAR_NAME[s], "element": FS_STAR_EL[s], "liJuming": fsLiStatus(p, s), "moranYu": fsMyStatus(p, s), "sang": fsSangNature(s)} for s in range(1, 10)]
    inp = {}
    if "tz" in a or mS is not None:
        inp["tz"] = tz
    if yS is not None:
        inp["year"] = int(yS)
    if mS is not None:
        inp["month"] = mS
    out = {"input": inp, "period": period, "palaces": palaces,
           "grid": {"rows": grid, "key": "south at the top; each palace: direction, y = year star" + (", m = month star" if mon else "") + " (period star)"}, "annual": annual}
    if monthly:
        out["monthly"] = monthly
    out["stars"] = {"rule": "李 pp.29, 98: the period star 當令, the next two 未來 (吉), the rest 失令 (退運); MY pp.151-152: ruling, retiring (period − 1), future, apprentice (period + 2), dead; Sang pp.176-177: fixed values, 1 4 6 8 favourable, 2 3 5 7 unfavourable, 9 enhances", "list": stars}
    out["notes"] = ["no --facing: the year's" + (" and month's" if mon else "") + " board alone, the same for every building. The books use it for where not to dig, demolish or start major building work (五黃, 太歲, 歲破, 三煞) and which sectors to keep quiet (五黃, 二黑); they make no world forecasts from it (`feng-shui/references/flying-stars.md` §9-11). A building's chart needs --facing with --period or --date"]
    out["sources"] = FS_SOURCES
    return out


def c_xuankong(a):
    fS = mhVal(a, "facing")
    if fS is None and "year" not in a and "month" not in a:
        raise ValueError("--facing <degrees 0-360 | mountain 壬…亥 | 子山午向 | N1…NW3> (the building's facing, 向), or --year / --month alone for the year's or month's board")
    if fS is None:
        return xuankongBoard(a)
    b = fsParseBearing(fS, "facing")
    if not b:
        raise ValueError(f"--facing: '{fS}' is not degrees 0-360, a mountain (壬 子 癸 丑 艮 寅 甲 卯 乙 辰 巽 巳 丙 午 丁 未 坤 申 庚 酉 辛 戌 乾 亥), a pair such as 子山午向 / 坐子向午, or a code N1 … NW3")
    if ("period" not in a) == ("date" not in a):
        raise ValueError("give --period 1-9 or --date YYYY-MM-DD (the building's date; --date-is completion|move-in says which)")
    pS = mhVal(a, "period")
    if pS is not None and not _rx(r"^[1-9]$", pS):
        raise ValueError("--period 1-9 (the 三元九運 period of the building)")
    D = strictDay(a, "date") if "date" in a else -1
    if "date-is" in a and "date" not in a:
        raise ValueError("--date-is goes with --date")
    dateIs = "" if "date-is" not in a else zwOpt(a, "date-is", ["completion", "move-in"])
    heShi = zwOpt(a, "heshi", ["yun", "pair"])
    yS, mS, mm = fsYearMonth(a)
    if "tz" in a and "date" not in a and mS is None:
        raise ValueError("--tz goes with --date or --month")
    tz = fsTz(a)
    z = {"tz": tz, "lon": 120}
    period = {}
    notes = []
    if pS is not None:
        p, cs = int(pS), 1864
        period["number"] = p; period["yuan"] = fsYuanOf(p); period["trigram"] = FS_PERIOD_TRI[p]; period["years"] = f"{cs + 20 * (p - 1)}–{cs + 20 * p - 1}"; period["basis"] = "--period"
    else:
        ds = ymdOf(D)
        y = int(ds[0:4])
        lc = localIso(fsLichun(y), z)[0:10]
        ly = y - 1 if ds < lc else y
        po = fsPeriodOfYear(ly)
        p, cs = po["period"], po["cycleStart"]
        y0 = cs + 20 * (p - 1)
        period["number"] = p; period["yuan"] = fsYuanOf(p); period["trigram"] = FS_PERIOD_TRI[p]; period["years"] = f"{y0}–{y0 + 19}"; period["basis"] = "--date"
        period["date"] = ds; period["dateIs"] = dateIs or None; period["lichunYear"] = ly
        period["start"] = localIso(fsLichun(y0), z)[0:10]; period["end"] = prevDate(localIso(fsLichun(y0 + 20), z)[0:10])
        period["rule"] = "the period of the 立春 year of the date: a date before that year's 立春 (local date in --tz) belongs to the previous year; 20-year periods from 立春 1864 (Han1 p.228; MY pp.145-146, periods start on 立春; Diamond p.73)"
        period["dateNote"] = ("the date given is the completion of the building: 李 pp.161-162 (foundation/building completed; renovation does not change it, rebuilding does) and MY p.147 (construction completed)" if dateIs == "completion"
                              else "the date given is the move-in date: Han1 p.235 (the move-in date, not construction) and Wiki p.22 (first occupation; a major renovation changes it)" if dateIs == "move-in"
                              else "the books disagree on the date: completion of the building (李 pp.161-162; MY p.147) or moving in (Han1 p.235; Wiki p.22); say which with --date-is completion|move-in")
    if p == 5:
        notes.append("period 5 has no trigram; the books split it for 零神/正神 and similar uses (Diamond p.73: 1944-53 follow 4, 1954-63 follow 6; other schools 2/8). The chart itself does not depend on the split")
    periodTable = [{"period": k, "yuan": fsYuanOf(k), "trigram": FS_PERIOD_TRI[k], "from": cs + 20 * (k - 1), "to": cs + 20 * k - 1} for k in range(1, 10)]
    c = fsChart(p, b["mt"])
    pos = fsBearingPosition(b)
    facing = {"input": b["input"], "given": b["by"], "degrees": b["deg"], "mountain": FS_MT[b["mt"]], "n": b["mt"] + 1, "palace": FS_PAL_TRI[c["fp"]], "direction": FS_PAL_DIR[c["fp"]], "offset": b["offset"],
              "position": pos["position"], "towards": pos["towards"], "note": pos["note"]}
    notes.append(pos["note"])
    sitting = {"mountain": FS_MT[c["sitMt"]], "n": c["sitMt"] + 1, "palace": FS_PAL_TRI[c["sp"]], "direction": FS_PAL_DIR[c["sp"]]}
    YL = ["地元", "天元", "人元"]

    def fInfo(st, mt, pal, role, name):
        pol = "陽" if st["sign"] > 0 else "陰"
        dr = "順 (forward)" if st["fwd"] else "逆 (backward)"
        if st["centre"] == 5:
            why = f"5 has no home trigram: the {role} mountain {FS_MT[mt]} itself is {pol} → {dr} (李 p.77; the same as Han1 p.235 \"5 follows the period star\" and MY p.160)"
        else:
            why = f"{st['centre']}'s home palace is {FS_PAL_TRI[st['home']]}; its {YL[mt % 3]} mountain {FS_MT[st['homeMt']]} (the 元龍 of the {role} mountain {FS_MT[mt]}) is {pol} → {dr} (李 pp.75-77; Han1 p.235)"
        return {"centre": st["centre"], "from": f"the 運盤 star of the {role} palace {FS_PAL_TRI[pal]}", "homePalace": None if st["centre"] == 5 else FS_PAL_TRI[st["home"]], "mountain": FS_MT[st["homeMt"]],
                "yuanLong": YL[mt % 3], "yinYang": pol, "direction": "順" if st["fwd"] else "逆", "why": f"{name} {why}"}

    flight = {"path": "中 → 乾 → 兌 → 艮 → 離 → 坎 → 坤 → 震 → 巽", "yun": {"centre": p, "direction": "順", "why": f"運盤: the period star {p} in the centre, flown forward (李 p.73; Han1 p.235)"},
              "shan": fInfo(c["s"], c["sitMt"], c["sp"], "sitting", "山星"), "xiang": fInfo(c["f"], c["faceMt"], c["fp"], "facing", "向星")}
    annual, monthly, ann, mon, YY = fsOverlays(yS, mS, mm, z)
    palaces = []
    for h in range(1, 10):
        g = -1 if h == 5 else [1, 8, 3, 4, 9, 2, 7, 6].index(h)
        o = {"number": h, "palace": FS_PAL_TRI[h], "direction": FS_PAL_DIR[h], "directionZh": FS_PAL_DIR_ZH[h], "mountains": "" if g < 0 else "".join(FS_MT[g * 3:g * 3 + 3]),
             "role": "sitting" if h == c["sp"] else "facing" if h == c["fp"] else "centre" if h == 5 else None, "yun": c["yun"][h], "shan": c["shan"][h], "xiang": c["xiang"][h],
             "shanStatus": fsLiStatus(p, c["shan"][h]), "xiangStatus": fsLiStatus(p, c["xiang"][h])}
        if ann:
            o["year"] = ann[h]
        if mon:
            o["month"] = mon[h]
        palaces.append(o)
    grid = [" | ".join(f"{FS_PAL_DIR[h]} {c['shan'][h]}/{c['xiang'][h]} ({c['yun'][h]})" + (f" y{ann[h]}" if ann else "") + (f" m{mon[h]}" if mon else "") for h in r) for r in FS_ROWS]
    locks = []
    for l in ({"star": "山星", "centre": c["s"]["centre"], "name": "People Lock (山星入囚)", "inPeriod": c["s"]["centre"]}, {"star": "向星", "centre": c["f"]["centre"], "name": "Money Lock (向星入囚)", "inPeriod": c["f"]["centre"]}):
        o = dict(l)
        if YY:
            o["activeIn"] = YY
            o["active"] = fsPeriodOfYear(YY)["period"] == l["inPeriod"]
        locks.append(o)
    centre = {"yun": p, "shan": c["s"]["centre"], "xiang": c["f"]["centre"], "locks": locks, "rule": "a centre 山星 or 向星 equal to the ruling period locks it for those 20 years (入囚; cure: visible, audible water and an open plan)", "source": "Diamond pp.140, 151"}
    stars = [{"star": s, "name": FS_STAR_NAME[s], "element": FS_STAR_EL[s], "liJuming": fsLiStatus(p, s), "moranYu": fsMyStatus(p, s), "sang": fsSangNature(s)} for s in range(1, 10)]
    notes.append("the facing (向) is the building's yang side (road, light, openness, the side it was built to face), not necessarily the door; a flat with its own clear facing uses it (Yu pp.9-15; VIP c8-12; Han1 pp.246-252). Measure standing outside with the back to the building")
    inp = {"facing": fS}
    if pS is not None:
        inp["period"] = p
    else:
        inp["date"] = ymdOf(D)
    if dateIs:
        inp["dateIs"] = dateIs
    if "date" in a or mS is not None:
        inp["tz"] = tz
    if yS is not None:
        inp["year"] = int(yS)
    if mS is not None:
        inp["month"] = mS
    inp["heShi"] = heShi
    out = {"input": inp, "period": period, "periodTable": periodTable, "facing": facing, "sitting": sitting, "flight": flight, "palaces": palaces,
           "grid": {"rows": grid, "key": "south at the top; each palace: direction 山星/向星 (運星)" + (", y = year star" if ann else "") + (", m = month star" if mon else "")},
           "formations": fsFormations(c, heShi), "centre": centre,
           "stars": {"rule": "李 pp.29, 98: the period star 當令, the next two 未來 (吉), the rest 失令 (退運); MY pp.151-152: ruling, retiring (period − 1), future, apprentice (period + 2), dead; Sang pp.176-177: fixed values, 1 4 6 8 favourable, 2 3 5 7 unfavourable, 9 enhances", "list": stars}}
    if annual:
        out["annual"] = annual
    if monthly:
        out["monthly"] = monthly
    out["mountains"] = fsMountainTable()
    out["notResolved"] = ["替卦 (兼向 charts): the library has no rule (李 pp.86-87 'another method'; MY p.138 'special treatment beyond this book')", "daily and hourly stars (Wiki pp.43-48 only)", "城門訣 and water formulas (Han4 pp.201-206, 38-139): text guidance"]
    out["notes"] = notes
    out["sources"] = FS_SOURCES
    return out


def c_bazhai(a):
    D = strictDay(a, "date")
    tS = mhVal(a, "time")
    tm = None if tS is None else _rx(r"^(\d{1,2}):(\d{2})$", tS)
    if tS is not None and (not tm or int(tm[1]) > 23 or int(tm[2]) > 59):
        raise ValueError("--time HH:MM (the birth time; it matters only on the 立春 day)")
    tz = fsTz(a)
    z = {"tz": tz, "lon": 120}
    male = sexOf(a)
    rule = zwOpt(a, "year-boundary", ["lichun", "feb4", "feb5"])
    sS = mhVal(a, "sitting")
    house = None
    hh = 0
    if sS is not None:
        bb = fsParseBearing(sS, "sitting")
        note, mt, deg = None, -1, None
        if bb:
            mt, deg = bb["mt"], bb["deg"]
            hh = fsMtPalace(mt)
            if bb["offset"] == 15 and mt % 3 == 2:
                note = f"exactly on the {FS_MT[mt]}/{FS_MT[(mt + 1) % 24]} line between two trigrams (出卦, 李 p.83): the house trigram is ambiguous; {FS_PAL_TRI[hh]} is used"
        else:
            T = ["坎", "坤", "震", "巽", "乾", "兌", "艮", "離"]
            DZ = ["北", "西南", "東", "東南", "西北", "西", "東北", "南"]
            DE = ["N", "SW", "E", "SE", "NW", "W", "NE", "S"]
            k = T.index(sS) if sS in T else DZ.index(sS) if sS in DZ else DE.index(sS.upper()) if sS.upper() in DE else -1
            if k < 0:
                raise ValueError(f"--sitting: '{sS}' is not degrees 0-360, a mountain (壬 … 亥), a trigram (坎 坤 震 巽 乾 兌 艮 離), a direction (N … NW, 北 … 西北) or a pair such as 子山午向")
            hh = [1, 2, 3, 4, 6, 7, 8, 9][k]
        house = {"input": sS, "mountain": FS_MT[mt] if mt >= 0 else None, "degrees": deg, "trigram": FS_PAL_TRI[hh], "number": hh, "sitting": FS_PAL_DIR[hh], "facing": FS_PAL_DIR[10 - hh], "group": fsGroupOf(hh), "note": note}
    ds = ymdOf(D)
    y, mo, d = int(ds[0:4]), int(ds[5:7]), int(ds[8:10])
    jd = localToJdUt(y, mo, d, int(tm[1]) if tm else 12, int(tm[2]) if tm else 0, 0, tz, 120)["jdUt"]
    lc = fsLichun(y)
    lcLocal = localIso(lc, z)
    yL = y if jd >= lc else y - 1
    y4 = y - 1 if mo < 2 or (mo == 2 and d < 4) else y
    y5 = y - 1 if mo < 2 or (mo == 2 and d < 5) else y
    Y = yL if rule == "lichun" else y4 if rule == "feb4" else y5
    warnings = []
    if yL != y4 or yL != y5:
        warnings.append(f"the year rules disagree for this date: 立春 instant → {yL}, 4 February → {y4}, 5 February → {y5} (--year-boundary); the 命卦 differs")
    if not tm and ds == lcLocal[0:10]:
        warnings.append(f"born on the 立春 date (立春 at {lcLocal[11:16]} local) and no --time: 12:00 was used")
    if "tz" not in a and abs(D - dayOfYmd(lcLocal[0:10])) <= 1:
        warnings.append("no --tz: +08:00 was used, and the birth is within a day of 立春 - give the birth time zone")
    k = fsKuaOf(Y, male)
    h = k["number"]
    dirs = fsBazhaiDirs(h)
    ruleText = ("the 立春 instant of the birth year (engine ephemeris): born before it → the previous year (Sang p.65; MY p.85; Bose pp.17-19 date each year from its 立春)" if rule == "lichun"
                else "4 February fixed: born before 4 Feb → the previous year (Han1 p.205; Diamond p.25)" if rule == "feb4" else "5 February fixed: born before 5 Feb → the previous year (Sang pp.65, 70: the Institute's cut-off)")
    inp = {"date": ds, "time": f"{tm[1].rjust(2, '0')}:{tm[2]}" if tm else None, "tz": tz, "sex": "m" if male else "f", "yearBoundary": rule}
    if sS is not None:
        inp["sitting"] = sS
    out = {"input": inp,
           "year": {"year": Y, "ganzhi": gz(Y - 4), "rule": ruleText, "lichun": {"local": lcLocal, "utc": isoFromJd(lc)}, "byRule": {"lichun": yL, "feb4": y4, "feb5": y5}, "warnings": warnings},
           "kua": {"number": h, "trigram": FS_PAL_TRI[h], "element": FS_TRI_EL[h], "group": fsGroupOf(h), "raw": k["raw"], "formula": k["formula"],
                   "rule": "man (11 − digit sum) and woman (digit sum + 4), reduced to 1-9; 5 → 坤 2 for men, 艮 8 for women; the full-year digit sum needs no post-2000 correction (the two-digit shortcuts do: VIP c31, 李 pp.146-150)",
                   "source": "Han1 pp.205-206; Sang pp.66-68; MY pp.85-86"},
           "directions": dirs}
    if house:
        hd = fsBazhaiDirs(hh)

        def at(dd):
            return next(x for x in dirs if x["direction"] == dd)["star"]
        house["directions"] = hd
        house["bestDoor"] = f"{hd[0]['direction']} (the house's 生氣; Sang p.125)"
        out["house"] = house
        out["match"] = {"sameGroup": fsGroupOf(h) == fsGroupOf(hh), "person": fsGroupOf(h), "house": fsGroupOf(hh), "sittingIs": at(FS_PAL_DIR[hh]), "facingIs": at(FS_PAL_DIR[10 - hh]),
                        "rule": "person and house of the same group (東四命 in a 東四宅, 西四命 in a 西四宅); if not, set the doors, bedrooms and bed directions by the person's good directions (八宅明鏡 p.15 via Lu PDF 147-148; Sang pp.115-128: the sitting matters more than the door)",
                        "source": "Lu PDF 136-148; Sang pp.71-128"}
    out["rankings"] = {"note": "the books order the good and bad stars differently; none is the engine's", "list": FS_RANKINGS}
    out["rules"] = {"youXing": "遊星 by the lines that change from the person's (or house's) trigram: top → 生氣, middle + bottom → 天醫, all → 延年, none → 伏位, bottom → 禍害, top + bottom → 六煞, top + middle → 五鬼, middle → 絕命 (Lu PDF 142-143 after 八宅明鏡; Sang pp.86-93; MY pp.94-96)",
                    "group": "東四 = 坎 震 巽 離, 西四 = 乾 坤 艮 兌 (Han1 p.202; Lu PDF 136-137)", "house": "宅卦 = the trigram of the sitting direction, opposite the facing (Sang p.71; Lu PDF 140; Erl)"}
    out["sources"] = FS_SOURCES
    return out


def c_geo(a):
    from western.core.geo import geoSearch
    q = str_(a, "q")
    return {"query": q, "results": geoSearch(str_(a, "q"), str_(a, "country") if a.get("country") else None, num(a, "limit", 5)), "attribution": "GeoNames (CC BY 4.0)"}


COMMANDS = {"calendar": c_calendar, "terms": c_terms, "lunar": c_lunar, "ziwei": c_ziwei, "ziwei-chart": c_ziwei_chart, "qimen": c_qimen, "qimen-chart": c_qimen_chart,
            "qimen-select": c_qimen_select, "zeri": c_zeri, "wuyun": c_wuyun, "wuyun-chart": c_wuyun_chart, "bazi": c_bazi, "geo": c_geo,
            "taiyi": c_taiyi, "meihua": c_meihua, "xuankong": c_xuankong, "bazhai": c_bazhai}
COMMANDS["liuyao"] = lambda a: liuyaoCmd(a, {"moment": moment, "inputEcho": inputEcho, "pillars": _lyPillars, "now": _now_ms})

HELP = """Chinese metaphysics engine (Python). Usage: python3 cn.py <command> [flags]  -> JSON (ziwei-chart, qimen-chart, wuyun-chart: SVG)
Moment: --date YYYY-MM-DD --time HH:MM --tz <IANA|+08:00|UTC|LMT>  (or --utc / --jd), --lon <deg E+> for solar time
  --time-mode clock|mean-solar|true-solar   (default clock; --true-solar = true-solar; meihua also takes standard = DST removed, its default)   --late-zi (晚子時 convention)
Commands:
  geo --q <city> [--country ..]           coordinates + IANA time zone (offline GeoNames)
  calendar                                 lunar date, four pillars (立春/節 boundaries), 時辰, surrounding 節氣
  terms --year Y                           the 24 solar terms of a year (UTC and Beijing time)
  lunar --lunar Y-M-D [--leap]             lunar -> solar date
  ziwei --gender male|female [moment flags | --lunar Y-M-D [--leap] --time HH:MM] [--target DATE]
        [--school default|zhongzhou] [--sihua default|zhongzhou|quanshu] [--leap-rule split15|same|next]      紫微斗數 chart (+ 大限/流年/流月 for --target)
        [--brightness default|zhongzhou|quanshu] [--month-basis lunar|jie] [--plate tian|di|ren] [--twin elder|younger]
        [--daily] [--target-time HH:MM] [--hours] [--daily-rule books|iztro]   with --target: 流日, one 流時, all 12 流時
        [--days-from YYYY-MM-DD --days-to YYYY-MM-DD (max 366) --palace 財帛|官祿|夫妻|… | --purpose general|money|career|study|
        marriage|travel|property|health|children|friends] [--top 10]     rank days by the 流日/流月 四化 on that palace
        [--from YYYY-MM-DD --to YYYY-MM-DD (max 100 years)]   periods: every 大限/流年 (and 流月 for windows up to 3 years)
        [--period-tz <IANA|±HH:MM|UTC>]                   overlapping the window, with Gregorian start/end dates (year = 正月初一)
  ziwei-chart --gender male|female [moment flags | --lunar Y-M-D [--leap] --time HH:MM] [--target DATE] [--school ..] [--sihua ..]
        [--leap-rule ..] [--brightness ..] [--month-basis ..] [--plate ..] [--twin ..]   (the ziwei chart flags)
        [--out FILE.svg] [--size 960] [--theme light|dark] [--title "…"]
                                            SVG 命盤: the square 12-palace grid (寅 bottom-left) with stars, brightness, 生年四化,
                                            大限/小限, 長生/博士/歲前/將前 and the birth data in the centre; --target marks the 大限 and
                                            流年 命宮, the 大X/年X palace names and the 大限/流年 四化. Without --out the SVG goes to
                                            stdout; with --out it is written there and a small JSON (file, bytes, …) is printed
  qimen [moment flags] [--scope hour|day|month|year] [--method chaibu|zhirun|maoshan] [--plate zhuan|fei|fajiao]
        [--center kun2|gen-kun|siwei] [--system yang|yin] [--yuejia fajiao|quanshu|tangyi] [--ju N --dun yang|yin]
        [--birth-year Y --sex m|f] [--hidden-stems]
                                            奇門遁甲 chart: 時家 (default) or 日家/月家/年家; fajiao = 法竅 真飛盤;
                                            --system yin adds the 陰盤 隱干 (palaces[].yinGan/extraYinGan + yinGanNote)
  qimen-chart [the qimen flags] [--out FILE.svg] [--size 900] [--theme light|dark] [--title "…"]
                                            SVG 奇門 board: 洛書 3x3 with south at the top (巽4 離9 坤2 / 震3 中5 兌7 / 艮8 坎1 乾6);
                                            each palace: 八神, 九星 + 天盤干, 八門 + 地盤干 (+ 寄宮 stems, 暗干 with --hidden-stems, 隱X = 陰盤 隱干) and
                                            marker pills (值符/值使, 空亡, 驛馬, 擊刑, 入墓, 門迫, 伏吟/反吟, 本命/行年); header: pillars,
                                            遁局, 旬首, 值符/值使, moment; footer: 格局, 年命, 起局 rule, notes, legend. Without --out the
                                            SVG goes to stdout; with --out it is written there and a small JSON (file, bytes, …) is printed
  qimen-select --from YYYY-MM-DD --to YYYY-MM-DD --tz <zone> [--purpose travel|business|job|request|romance|money|move|exam|
        publicity|contract|hide|debt|competition|legal|general] [--top 8] [--direction N|NE|..|1-9] [--hours 07-21]
        [--scope hour|day] [--plate ..] [--center ..] [--true-solar --lon ..]   rank 時辰 (or 日家 days) + directions (擇時擇方)
        [--factors all|hourstem,qigong,guxu,shike,jigong]
        [--birth YYYY-MM-DD [--birth-time HH:MM] [--birth-tz Z] --sex m|f | --birth-year Y --sex m|f]   Stage D: 日干/年命/行年 palaces
  zeri --from YYYY-MM-DD --to YYYY-MM-DD --tz <zone> [--purpose general|marriage|move|travel|opening|contract|medical|construction|
        bed|engagement|school|worship|consecration|beam|offspring]
        [--top 10] [--shichen] [--birth YYYY-MM-DD [--birth-time HH:MM] [--birth-tz Z] --sex m|f] [--late-zi]
        [--tiande almanac|yuanhai|kaoyuan]  天德 in 子卯午酉 months (a 卦): none (almanac, default), 淵海 申亥巳寅, 考原 未戌辰丑
                                            擇日: 建除, 黃道/黑道, 二十八宿, 沖煞, 歲破/月破, 四離/四絕, 楊公忌日, 天德/月德/天赦 …;
                                            ranks days for a purpose (max 366); --birth adds 八字 checks; --shichen lists good 時辰
  bazi --sex m|f [moment flags] [--year Y] [--luck-count 10] [--no-hour] [--siling yuanhai|rhyme|sanming]
        [--changsheng default|tongsheng] [--guiren default|rhyme|split] [--hongyan default|sanming] [--strength default|hanchen]
        [--xiaoyun hour|fixed] [--gongjia] [--resolve]
        [--day YYYY-MM-DD [--hours] [--purpose general|marriage|travel|move|money|career|exam]]   流日 (+ 12 流時) for the person
        [--days-from YYYY-MM-DD --days-to YYYY-MM-DD (max 366) [--purpose ..] [--top 10] [--hours]]   rank the days instead
        [--from YYYY-MM-DD --to YYYY-MM-DD (max 100 years)]   periods: every 大運/流年 (and 流月 for windows up to 3 years)
                                            overlapping the window, with start/end dates (not with --year/--day/--days-from)
        [--period-tz <IANA|±HH:MM|UTC>]      time zone of the period dates (default --tz): a 立春/節 day starts the new period
                                            八字: ten gods, 藏干, 長生, strength, 格局/用神 candidates, 神煞, 大運, 流年/流月, 小運
  wuyun --year Y [--tz Z (default +08:00)] | --date YYYY-MM-DD [--time HH:MM] --tz Z | --from-year A --to-year B (max 200) [--pingqi ..]
        [--year-start dahan|lichun|zhengyue] [--yun-steps jieqi|equal|lunao] [--yun-hour jieqi|group] [--qi-steps jieqi|ke|ke-day]
        [--keyun-taishao alternate|zhuyun] [--pingqi books|sitian|extended|jinjian|xuanzhu] [--gande-hour group|dahan]
        [--zhongyun-shift none|xuanzhu|xuanzhu-strict] [--mai-school lunao|jinjian]
                                            (zhengyue: 陸懋修 lunar-month steps; lunao: 論奧 運 anchors; group: 圖翼 交運 hours;
                                            ke/ke-day: the 刻 instants of the six steps; xuanzhu: 太過 運 from 13 days before 大寒,
                                            不及 13 days after; xuanzhu-strict: by 玄珠's own classes; both add the 玄珠 layers)
                                            五運六氣: 歲運 (太過/不及, 平氣, 化數, 同正), 司天/在泉/間氣, 主運/客運 (五音 太少),
                                            主氣/客氣 + 客主加臨, 年型 (天符 歲會 同天符 同歲會 太乙天符 順化 天刑 小逆 不和 同氣),
                                            南政/北政 + 脈不應, 災宮, 升不前/降不下, 勝復, 剛柔失守, 化源, 三因司天方 (+ 各步加減
                                            with --date); the 運氣 year runs
                                            大寒 to 大寒 and --year Y is the year named by Y's 干支; --date adds the current steps;
                                            --from-year/--to-year lists 歲運, 司天, 在泉, 年型, 平氣 per year
  wuyun-chart [the wuyun --year/--date flags] [--view combined|wuyun|liuqi] [--out FILE.svg] [--size 960] [--theme light|dark] [--title "…"]
                                            SVG 五運六氣圖: rings 主運/客運 (五音 太少, 交運 dates) and 主氣/客氣 (節氣 boundaries,
                                            客主加臨), 司天 at the top, 在泉 at the bottom, 左右間氣; centre: 干支, 歲運, 年型;
                                            --date draws a pointer at the moment. Without --out the SVG goes to stdout
  meihua [moment flags] [--add N[,N2]] [--zi-day same|next] [--leap-month same|next]     梅花易數 年月日時 time cast (default):
                                            lunar year branch (from 正月初一) + lunar month + day, + 時辰 (standard time); --add = surname
                                            strokes (起卦加數例; both surnames for a marriage)
        | --ymdh Y,M,D,H [--add N]          the same from given numbers (Y, H: branch 子…亥 or 1-12), e.g. 辰,12,17,申
        | --numbers A[,B] | --count N [--count2 N2]   numbers given / counts (+ 時辰): one: N | N+H (--count-lower hour: H) | N+H;
                                            two (扣門): A | B | A+B+H
        | --strokes A,B[,C] [--chars TEXT|N] | --strokes L,R --chars 1   字占 by strokes (2-3 characters; one: left/right), no hour
        | --tones 1,4,3,3,1,1 [--chars TEXT] (平1 上2 去3 入4, 4-10 characters) | --chars TEXT|N (11-100: counted)   [--add-hour]
        | --length 丈,尺 [--add-hour] | --length-chi 尺,寸           丈尺占 (no hour) / 尺寸占 (+ 時辰)
        | --object 乾|天|老人|牛|黑… --direction 南|SE|巽… [--number-system xiantian|luoshu]   後天 端法: thing above, direction below
        | --hexagram 革|澤火革|49 --moving 1-6                 analyse a given hexagram and moving line
        [--hour 子…亥|1-12] (else the moment's 時辰) [--posture walking|sitting|standing] [--season-basis jie|lunar | --month-branch 寅]
                                            本卦 / 互 (體之互, 用之互; 乾坤無互 -> from the 變卦) / 變卦 with King Wen number, lines, 八宮;
                                            體 / 用 and the 生克 of 用, 互, 變 to the 體 (counts, 體黨/用黨), 卦氣 旺/衰 by the month branch
                                            (節), 日應, 應期 (cast number, ×½ walking / ×2 sitting, 生體/克體 trigrams' numbers, stems,
                                            branches, next days), the 卦辭 and the moving line's 爻辭 (周易)
  xuankong --year Y | --month YYYY-MM [--tz Z]   the year's (or month's) 紫白 board alone, for every building (no --facing): 五黃, 二黑, 太歲, 歲破, 三煞, period star
  xuankong --facing <degrees 0-360 | mountain 午 | 子山午向 | 坐子向午 | N1…NW3> (--period 1-9 | --date YYYY-MM-DD
        [--date-is completion|move-in]) [--year Y | --month YYYY-MM] [--tz Z (default +08:00)] [--heshi yun|pair]
                                            玄空飛星 下卦 chart: the period (from the building's 立春 year; 三元九運 table), facing and
                                            sitting mountains (正向 / 兼向 within 3° of a boundary: 替卦 not in the library / 出卦 / 出線),
                                            運星, 山星, 向星 per palace with the flight (順/逆) and why, formations (旺山旺向, 上山下水,
                                            雙星到向/到坐, 伏吟, 反吟, 合十 (yun = 運星+山/向, 李; pair = 山+向, not in the library),
                                            父母三般卦, 連珠三般卦), centre locks (入囚), timeliness of each star (李 當令/未來/失令, Moran/Yu,
                                            Sang), the 24 mountains (degrees, 元龍, 陰陽); --year adds the annual stars (from 立春; 五黃,
                                            二黑, 太歲, 歲破, 三煞), --month the month stars too (the solar month whose 節 is in that month)
  bazhai --date YYYY-MM-DD [--time HH:MM] [--tz Z (default +08:00)] --sex m|f [--year-boundary lichun|feb4|feb5]
        [--sitting <degrees | mountain | trigram 坎… | N…NW / 北… | 子山午向>]
                                            八宅: 命卦 (year from the 立春 instant, or a fixed 4 / 5 Feb; 5 → 坤 men / 艮 women), 東四/西四,
                                            the eight 遊星 directions (生氣 天醫 延年 伏位 禍害 六煞 五鬼 絕命: trigram, mountains, degrees,
                                            star, element, scores); --sitting adds the 宅卦 with its directions and the person-house match;
                                            the books' rankings of the stars differ (listed)
  liuyao (--lines 789678 | --coins [--seed N] | --yarrow [--seed N] | --hexagram 革|澤火革|49 [--moving 1,4] | --numbers A,B[,C]
        | --time-cast) [moment flags (default now) | --month-branch 申 --day-pillar 癸卯 [--year-pillar 庚寅] [--hour 子]]
        [--topic KEY | --yongshen 父母|兄弟|子孫|妻財|官鬼|世|應] [--text]
                                            六爻 納甲筮法: --lines = six values bottom first (6 老陰, 7 少陽, 8 少陰, 9 老陽); --coins = three
                                            coins x6 (plain sides 0-3 -> 6-9), --yarrow = 大衍 49 stalks, both repeatable with --seed;
                                            --numbers A,B,C = 李鵬 (upper A, lower B, line A+B+C), A,B = 梅花 two counts (line A+B+時辰);
                                            --time-cast = the 梅花 年月日時 cast. Chart: 本卦/變卦 (宮, 世應, 卦身, 六沖/六合, 游魂/歸魂),
                                            per line 納甲 干支, 五行, 六親, 六神, 納音, 旺相休囚死 by the 月建, 日辰 relation, 十二長生 (日/月),
                                            the classics' two grades 旺/相/休囚 and 余氣, 月破, 日破, 暗動, 合起/絆住, 旬空 kinds and 增刪's
                                            空 reading; the changed line (回頭生/克, 化進/退 with 增刪's timing, 易冒's 大進/不進/實退… labelled
                                            as rejected by 增刪, 伏吟, 反吟, 化合, 化空/破/墓/絕/長生/旺); 伏神 with 飛伏 生克 and why it comes
                                            out or not; patterns (六沖/六合 transitions, 合冲, 反吟/伏吟 per trigram, 卦反吟 後天/先天, 卦化克/
                                            卦化生, 三合 incl. 半合, 三刑 flags, 獨發/獨靜, 尽靜/尽發, 間爻); 隨鬼入墓 (增刪's 三墓, 休囚 and 克
                                            only); 用神 by --topic with 兩現 choice, 日/月, a changed line or 伏神 when missing, 避空 note,
                                            原神/忌神/仇神 with 王's can/cannot tests; 應期 candidate branches (+ next days with a
                                            moment); the 周易 texts (高島's rule for several moving lines). --text = a printed layout.
                                            Pillars: the 月建 by 節, the 日辰 子初換日 (--late-zi keeps 23:00-24:00); given pillars for book cases
        --topic self|health|travel|contest|other|opponent|partner|proxy-illness|parents|elders|teacher|house|vehicle|documents|
        school|rain|exam|career|lawsuit|husband|illness|thief|head-wind|siblings|brother-in-law|friends|wife|money|lost-item|
        employees|children|pets|medicine|fine-weather|tail-wind|injury   (世 / 應 / the 六親 of the spec §11.1; injury = the line
                                            that 克 the 世; head-wind 官鬼, tail-wind 子孫; brother-in-law 兄弟, 增刪: the 世)
        [--guashen month|none] [--fushen missing|all] [--ripo on|off] [--chongsan no|yes] [--kong-rule zengshan|old|wang]
        [--liangxian wang|liu|zengshan] [--yongshen-rule liuqin|li] [--jintui eight|sizheng] [--sanhe static|moving]
                                            the books' disagreements (defaults first):
                                            卦身 月卦身 (正宗, 劉, 易谷) or none (增刪, 王, 李); 伏神 for missing 六親 only or under every line
                                            (劉's later cases); 日破 for a 休囚 static line clashed by the day (增刪, 劉, 王) or not; a moving
                                            line clashed by the day not 散 (增刪, 劉, 王) or 沖散 (older books); 旬空 stays 空 except 動/沖
                                            (增刪) | 月建/旺相 cancels it (older books) | 正宗 旬空論 = 王's 「破而又衰，無氣不動，伏而被克」;
                                            用神兩現 by 王 p.16, 正宗 第17問 / 劉 p.63-65, or 增刪 (the 空 one, the 破 one); 用神 of another
                                            person by its 六親 or the 世 (李); 三合 with a static member forms and acts on its day (增刪,
                                            正宗, 劉) or not (王); 化進/退 eight pairs (正宗, 劉, 王)
                                            or the 四正 four (易谷)
  taiyi [--year Y | moment flags (default now)] [--ji year|month|day|hour] [--epoch tongzong|qianyan|taojin]
        [--year-start daxue|dongzhi|lichun|cny] [--month-basis jie|lunar] [--day-anchor zhengde|shangyuan] [--day-dun yang|solstice]
        [--hour-count jiazi|solstice] [--hour-doors tongzong|jinjing] [--late-zi] [--yan-rule shiji|wenchang] [--text]
                                            (--text = a printed layout instead of JSON)
                                            太乙神數 (統宗, checked against 金鏡): 年計 (積年 = Y + 10153917, which 金鏡's figures share;
                                            qianyan = the 前言's 10157917, alias jinjing; a moment's year from 大雪), 月計 (積月; months by
                                            節 from the 子 month), 日計 (積日 from 正德五年正月初七 甲子; shangyuan = +240 days), 時計 (積時
                                            = continuous 甲子 hours, 張良's rule; solstice = the 統宗's restart at the solstice day; 陰遁
                                            after 夏至; its 八門 by the 統宗, or jinjing = 陽 開生驚休 / 陰 杜死傷景): 紀/元/局 and 遁,
                                            太乙 palace (分野, 考治, 內 1 8 3 4 / 外 9 2 7 6), 文昌, 計神, 始擊, 定目, 主/客/定 算 with
                                            大將/參將 and their qualities (和/不和, 長短, 三才, 單孤, 五音, 杜, the 統宗 (金鏡), 金鏡 (四庫)
                                            and 命法 labels), 掩 迫 擊 關 囚 格 對 挾 四郭固/四郭杜 二目相關 將發 (wenchang: 文昌 in 太乙's
                                            palace is also 掩); 年計 adds the moving 神 (三基 五福 天乙 地乙 值符 四神 大游 小游 大游天目
                                            太陰 八門 九星 文昌九宮 陽九 百六 with their 邦), 八門 on the palaces, 運卦, 流年太歲值卦 and
                                            the 小游/大游卦; 時計 adds its 八門
        | --ju 1-72 [--dun yang|yin] [--branch 子…亥]   one 局 of the 立成 tables (定目 from --branch, default the 局's year branch)
        | --ming --sex m|f [birth moment flags] [--year Y] [--yangjiu-stem month|shouqi]
                                            命法: 命宮/身宮 and the 12 palaces, 生成數, 百六 受氣 with 大限/小限, 陽九限 (from the birth
                                            month's stem, or the 受氣 stem), 卦限 (出身卦 and 變卦 periods); --year adds the age, the current
                                            限, 流年卦 and 月卦; plus the birth's 年/日/時計 plates
"""


def run(argv):
    """Run one CLI command in-process: (exit code, stdout text, stderr text), exactly what `python3 cn.py ...` prints."""
    cmd, args = parseArgs(argv)
    try:
        if cmd == "help" or args.get("help") or cmd not in COMMANDS:
            return (0 if cmd == "help" or args.get("help") else 1), HELP + "\n", ""
        if cmd in FLAGS:
            checkFlags(args, FLAGS[cmd])
        r = COMMANDS[cmd](args)
        return 0, (r if isinstance(r, str) else js_dumps(r, 0 if args.get("compact") else 1) + "\n"), ""
    except Exception as e:  # noqa: BLE001 - the TS CLI prints any error the same way
        return 2, "", f"error: {e.args[0] if isinstance(e, ValueError) and e.args else e}\n"


def main(argv=None):
    code, out, err = run(sys.argv[1:] if argv is None else argv)
    if out:
        sys.stdout.buffer.write(out.encode("utf-8"))
        sys.stdout.flush()
    if err:
        sys.stderr.write(err)
    return code


if __name__ == "__main__":
    sys.exit(main())
