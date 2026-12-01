#!/usr/bin/env python3
# best-time (Python port of ../ts/best-time.ts): "when is the best day / hour for me to do X" across the methods.
# Runs the method engines in-process (Python ports: western `astro elect`; cn `qimen-select`, `zeri`, `bazi`, `ziwei`
# day scans) with the same arguments the TS version passes to its subprocesses, parses their JSON output the same way,
# merges it per day (and 時辰 slot), normalises each method's score to a window percentile, counts agreement and ranks.
# It adds no divination rule of its own. Usage: python3 best_time.py [flags] -> JSON (see `help`).
# The TS version is the reference: the output must be byte-identical (tests/compare_ts_py.py).
import json
import math
import os
import re
import sys
from functools import cmp_to_key

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(_HERE, "..", "..", "..", "western-astrology", "engine", "py"), os.path.join(_HERE, "..", "..", "cn-engine", "py")):
    _p = os.path.normpath(_p)
    if _p not in sys.path:
        sys.path.insert(0, _p)

from western.jscompat import js_dumps, js_number, js_str, pad_start  # noqa: E402
import astro as _astro  # noqa: E402  (western-astrology/engine/py/astro.py: run(argv) -> (code, stdout, stderr))
import cn as _cn  # noqa: E402  (shared/cn-engine/py/cn.py: run(argv) -> (code, stdout, stderr))

HELP = """best-time (Python; python3 best_time.py): rank days (and 時辰) for a purpose across Western elections, 奇門, 擇日, 八字 and 紫微.
  best-time --from YYYY-MM-DD --to YYYY-MM-DD --tz <zone> [--purpose P] [--granularity day|hour]
            [--lat L --lon L] [--hours HH-HH] [--methods western,qimen,zeri,bazi,ziwei] [--top N] [--top-hours N]
            [--birth-date YYYY-MM-DD [--birth-time HH:MM] [--birth-tz Z] [--birth-lat L --birth-lon L] --sex m|f]
            [--compact]
  --purpose     general (default) | marriage | romance | move | travel | business | contract | money | job | exam |
                legal | property | medical | construction  (mapped onto every engine; nearest purpose where none fits)
  --granularity day (default; window up to 62 days) | hour (adds the best 時辰 of each day; window up to 31 days)
  --lat/--lon   place of the act (needed by the Western election; --lon is also passed to 奇門/擇日)
  --hours       local clock window, start inclusive, end exclusive, may wrap midnight (e.g. 09-18, 22-02)
  --top         days listed (1-62, default 10); --top-hours: 時辰 per day with --granularity hour (1-12, default 3)
  birth flags   personalise every method that can use them (八字 and 紫微 need them; 紫微 also needs --birth-time)
Days run from 23:00 the evening before (子初換日), so the 子時 slot opens the day. Output: JSON.
Reading guide: fortune-telling/shared/best-time.md"""

METHODS = ["western", "qimen", "zeri", "bazi", "ziwei"]
PURPOSES = ["general", "marriage", "romance", "move", "travel", "business", "contract", "money", "job", "exam", "legal", "property", "medical", "construction"]
# shared purpose -> [western, qimen, zeri, bazi, ziwei]; every method is used for every purpose (nearest engine purpose when none fits, with a note in FALLBACK_NOTE);
# western "" = no --purpose (generic factors only), "house:N" = --for-house N (electional.md §8.0)
MAP = {
    "general": ["", "general", "general", "general", "general"],
    "marriage": ["marriage", "romance", "marriage", "marriage", "marriage"],
    "romance": ["relationship", "romance", "general", "marriage", "marriage"],
    "move": ["move", "move", "move", "move", "property"],
    "travel": ["travel", "travel", "travel", "travel", "travel"],
    "business": ["business", "business", "opening", "money", "career"],
    "contract": ["contract", "contract", "contract", "general", "career"],
    "money": ["money", "money", "contract", "money", "money"],
    "job": ["job", "job", "general", "career", "career"],
    "exam": ["study", "exam", "general", "exam", "study"],
    "legal": ["legal", "legal", "general", "general", "career"],
    "property": ["property", "move", "contract", "money", "property"],
    "medical": ["house:8", "general", "medical", "general", "health"],
    "construction": ["house:4", "general", "construction", "general", "property"],
}
FALLBACK_NOTE = {
    "zeri:romance": "zeri has no dating/relationship purpose (嫁娶 is the wedding itself): general day quality used",
    "ziwei:contract": "the 紫微 day scan has no contract purpose: career (官祿/事業) used as the nearest palace",
    "zeri:money": "zeri has no money purpose: contract (立券/交易) used as the nearest",
    "zeri:job": "zeri has no job purpose: general day quality used",
    "zeri:exam": "zeri has no exam purpose: general day quality used",
    "zeri:legal": "zeri has no legal purpose: general day quality used",
    "bazi:legal": "the 八字 day scan has no legal purpose: the general personal day score used",
    "ziwei:legal": "the 紫微 day scan has no legal purpose: career (官祿, where 官非 is read) used as the nearest palace",
    "qimen:property": "qimen-select has no property purpose: move (生門, the gate timing-selection.md §9.5 gives for property) used",
    "bazi:property": "the 八字 day scan has no property purpose: money (財) used as the nearest",
    "qimen:medical": "qimen-select has no medical purpose: general used; timing-selection.md §9.5 lists 生門 for seeing a doctor (check by hand)",
    "bazi:medical": "the 八字 day scan has no medical purpose: the general personal day score used",
    "qimen:construction": "qimen-select has no construction purpose: general used",
    "bazi:construction": "the 八字 day scan has no construction purpose: the general personal day score used",
    "ziwei:construction": "the 紫微 day scan has no construction purpose: property (田宅) used as the nearest palace",
}
BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
VALUE_FLAGS = ["from", "to", "tz", "purpose", "granularity", "lat", "lon", "hours", "methods", "top", "top-hours", "birth-date", "birth-time", "birth-tz", "birth-lat", "birth-lon", "sex"]
BOOL_FLAGS = ["compact"]


class UsageError(ValueError):
    pass


def fail(m):
    raise UsageError(m)


def _rx(pat, s):
    """JS regex .match: `$` = end of input (Python's `$` also matches before a final newline), \\d = ASCII digits."""
    return re.match(pat.replace("$", r"\Z"), s, re.ASCII)


def _n(s):
    """Unary + on a string."""
    return js_number(s)


def _truthy(x):
    """JavaScript truthiness of a parsed JSON value (objects and arrays are always truthy)."""
    if isinstance(x, (dict, list)):
        return True
    return bool(x) and x == x


def _js_index(lst, x):
    """Array.prototype.indexOf (strict equality on strings)."""
    try:
        return lst.index(x)
    except ValueError:
        return -1


# ---------------------------------------------------------------- dates (proleptic Gregorian day numbers)
def dayNum(y, m, d):
    a = math.floor((14 - m) / 12); yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + math.floor((153 * mm + 2) / 5) + 365 * yy + math.floor(yy / 4) - math.floor(yy / 100) + math.floor(yy / 400) - 32045


def ymd(n):
    a = n + 32044; b = math.floor((4 * a + 3) / 146097); c = a - math.floor(146097 * b / 4); d = math.floor((4 * c + 3) / 1461)
    e = c - math.floor(1461 * d / 4); m = math.floor((5 * e + 2) / 153)
    day = e - math.floor((153 * m + 2) / 5) + 1; mon = m + 3 - 12 * math.floor(m / 10); year = 100 * b + d - 4800 + math.floor(m / 10)
    return f"{pad_start(year, 4, '0')}-{pad_start(mon, 2, '0')}-{pad_start(day, 2, '0')}"


MDAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def parseDate(v, k):
    m = _rx(r"^(\d{4})-(\d{1,2})-(\d{1,2})$", v)
    if not m:
        return fail(f"--{k} YYYY-MM-DD")
    y, mo, d = int(m[1]), int(m[2]), int(m[3])
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    if y < 1600 or y > 2400 or mo < 1 or mo > 12 or d < 1 or d > (29 if mo == 2 and leap else MDAYS[mo - 1]):
        return fail(f"--{k} YYYY-MM-DD (a real date, 1600-2400)")
    return dayNum(y, mo, d)


def _dayOf(ds):
    return dayNum(_n(ds[0:4]), _n(ds[5:7]), _n(ds[8:10]))


def slotOf(dateStr, hhmm):
    """"YYYY-MM-DD HH:MM" local clock + 1 hour -> [day number, slot 0-11] (slot k = 時辰 whose midpoint is 2k:00)."""
    n = _dayOf(dateStr); h = _n(hhmm[0:2]) + 1
    if h >= 24:
        h -= 24; n += 1
    return n, math.floor(h / 2)


def slotClock(k):
    return f"{pad_start((2 * k + 23) % 24, 2, '0')}:00–{pad_start(2 * k + 1, 2, '0')}:00"


# ---------------------------------------------------------------- arguments
def parse(argv):
    a = {}
    i = 0
    while i < len(argv):
        t = argv[i]
        if not t.startswith("--"):
            fail(f"unexpected argument {t}")
        key = t[2:]; val = None
        eq = key.find("=")
        if eq >= 0:
            val = key[eq + 1:]; key = key[:eq]
        if key in BOOL_FLAGS:
            if val is not None:
                fail(f"--{key} takes no value")
            a[key] = True
            i += 1
            continue
        if key not in VALUE_FLAGS:
            fail(f"unknown flag --{key}")
        if val is None:
            nx = argv[i + 1] if i + 1 < len(argv) else None
            if nx is None or (nx.startswith("--") and not _rx(r"^--?\d", nx)):
                fail(f"missing value for --{key}")
            val = nx; i += 1
        a[key] = val
        i += 1
    return a


NUM_RE = r"^-?\d+(\.\d+)?$"


def coord(a, k, lim):
    v = a.get(k)
    if not _rx(NUM_RE, v) or abs(float(v)) > lim:
        fail(f"--{k} must be a number in [-{lim}, {lim}]")
    return v


def intFlag(a, k, d, lo, hi):
    if a.get(k) is None:
        return d
    v = a[k]
    if not _rx(r"^\d+$", v) or int(v) < lo or int(v) > hi:
        fail(f"--{k} must be an integer {lo}-{hi}")
    return int(v)


def options(argv):
    a = parse(argv)
    for k in ["from", "to", "tz"]:
        if a.get(k) is None:
            fail(f"missing --{k}")
    frm = parseDate(a["from"], "from"); to = parseDate(a["to"], "to")
    tz = a["tz"]
    purpose = a.get("purpose", "general")
    if purpose not in PURPOSES:
        fail(f"--purpose {'|'.join(PURPOSES)}")
    gran = a.get("granularity", "day")
    if gran != "day" and gran != "hour":
        fail("--granularity day|hour")
    hourMode = gran == "hour"
    if to < frm:
        fail("--to is before --from")
    if to - frm + 1 > (31 if hourMode else 62):
        fail("window max 31 days with --granularity hour" if hourMode else "window max 62 days")
    if ("lat" not in a) != ("lon" not in a):
        fail("--lat and --lon go together")
    lat = coord(a, "lat", 90) if "lat" in a else None
    lon = coord(a, "lon", 180) if "lon" in a else None
    hw = None
    if "hours" in a:
        m = _rx(r"^(\d{1,2})-(\d{1,2})$", a["hours"])
        if not m or int(m[1]) > 24 or int(m[2]) > 24:
            fail("--hours HH-HH (local clock, e.g. 09-18)")
        hw = (int(m[1]), int(m[2]))
        h0, h1 = hw
        if not any((h >= h0 and h < h1) if h0 <= h1 else (h >= h0 or h < h1) for h in range(24)):
            fail("--hours: empty window")
    methods = METHODS[:]
    if "methods" in a:
        want = a["methods"].split(",")
        if not want or any(x not in METHODS for x in want):
            fail(f"--methods comma list of {','.join(METHODS)}")
        methods = [x for x in METHODS if x in want]
    top = intFlag(a, "top", 10, 1, 62)
    if "top-hours" in a and not hourMode:
        fail("--top-hours goes with --granularity hour")
    topHours = intFlag(a, "top-hours", 3, 1, 12)
    birth = None
    if "birth-date" in a:
        bd = parseDate(a["birth-date"], "birth-date")
        time = None
        if "birth-time" in a:
            m = _rx(r"^(\d{1,2}):(\d{2})$", a["birth-time"])
            if not m or int(m[1]) > 23 or int(m[2]) > 59:
                fail("--birth-time HH:MM")
            time = f"{pad_start(m[1], 2, '0')}:{m[2]}"
        if ("birth-lat" not in a) != ("birth-lon" not in a):
            fail("--birth-lat and --birth-lon go together")
        sx = a.get("sex")
        if sx is None:
            fail("--birth-date needs --sex m|f")
        if sx not in ["m", "f", "male", "female"]:
            fail("--sex m|f")
        birth = {"date": ymd(bd)}
        if time:
            birth["time"] = time
        birth["tz"] = a.get("birth-tz", tz)
        if "birth-lat" in a:
            birth["lat"] = coord(a, "birth-lat", 90)
            birth["lon"] = coord(a, "birth-lon", 180)
        birth["sex"] = sx[0]
    else:
        for k in ["birth-time", "birth-tz", "birth-lat", "birth-lon", "sex"]:
            if k in a:
                fail(f"--{k} needs --birth-date")
    return {"from": frm, "to": to, "tz": tz, "purpose": purpose, "hourMode": hourMode, "lat": lat, "lon": lon, "hours": a.get("hours"), "hw": hw,
            "methods": methods, "top": top, "topHours": topHours, "birth": birth, "compact": bool(a.get("compact"))}


# ---------------------------------------------------------------- engines
# The TS version runs the engine launchers as subprocesses (`execFileSync(exe, [...args, "--compact"])`, stderr
# inherited) and JSON.parses their stdout. Here the Python engines run in-process through their CLI entry points
# (`run(argv) -> (exit code, stdout, stderr)`), with the same argv: same text, same parsed object.
ENGINES = {"cn": _cn.run, "astro": _astro.run}


def _no_const(s):
    raise ValueError(s)  # JSON.parse rejects NaN / Infinity


def run(label, exe, args):
    try:
        code, out, err = ENGINES[exe](args)
    except Exception:  # noqa: BLE001 - a crash is a failed subprocess
        code, out, err = 1, "", ""
    if err:
        sys.stderr.write(err)  # stdio "inherit": the engine's own messages reach our stderr
        sys.stderr.flush()
    if code != 0:
        return fail(f"{label} engine failed ({args[0]})")
    try:
        r = json.loads(out, parse_constant=_no_const)
    except Exception:  # noqa: BLE001
        return fail(f"{label} engine returned invalid JSON")
    return r


def cmdline(exe, args):
    return " ".join([exe, *args])


# ---------------------------------------------------------------- units, normalisation, ranking
class Cell:
    __slots__ = ("raw", "rejected", "verdict", "relative", "norm", "body")

    def __init__(self, raw, rejected, verdict, relative, body):
        self.raw = raw; self.rejected = rejected; self.verdict = verdict; self.relative = relative; self.norm = 0; self.body = body


class Unit:
    __slots__ = ("day", "slot", "cells")

    def __init__(self, day, slot):
        self.day = day; self.slot = slot; self.cells = {}


cell = Cell


def normalise(units):
    """Percentile (0-100) of each method's raw score among its non-rejected units; rejected = 0; relative verdicts from it."""
    for m in METHODS:
        pop = [c for c in (u.cells.get(m) for u in units) if c is not None and not c.rejected]
        n = len(pop)
        for c in pop:
            less = 0; eq = 0
            for o in pop:
                if o.raw < c.raw:
                    less += 1
                elif o.raw == c.raw:
                    eq += 1
            if n == 1:
                c.norm = 50
            else:
                num = 200 * less + 100 * (eq - 1); den = 2 * (n - 1)
                c.norm = math.floor((2 * num + den) / (2 * den))
            if c.relative:
                c.verdict = "good" if c.norm >= 75 else "bad" if c.norm <= 25 else "neutral"


class Scored:
    __slots__ = ("u", "combined", "good", "neutral", "bad", "rejected")

    def __init__(self, u):
        self.u = u; self.combined = None; self.good = []; self.neutral = []; self.bad = []; self.rejected = []


def score(u):
    s = Scored(u)
    sum_ = 0; cnt = 0
    for m in METHODS:
        c = u.cells.get(m)
        if c is None:
            continue
        sum_ += c.norm; cnt += 1
        if c.verdict == "good":
            s.good.append(m)
        elif c.verdict == "neutral":
            s.neutral.append(m)
        else:
            s.bad.append(m)
        if c.rejected:
            s.rejected.append(m)
    if cnt:
        s.combined = math.floor((2 * sum_ + cnt) / (2 * cnt))
    return s


def rankCmp(a, b):
    if len(a.rejected) != len(b.rejected):
        return len(a.rejected) - len(b.rejected)
    ca = -1 if a.combined is None else a.combined
    cb = -1 if b.combined is None else b.combined
    if ca != cb:
        return cb - ca
    na = len(a.good) - len(a.bad); nb = len(b.good) - len(b.bad)
    if na != nb:
        return nb - na
    return a.u.day - b.u.day if a.u.day != b.u.day else a.u.slot - b.u.slot


def agreement(s):
    return {"good": len(s.good), "neutral": len(s.neutral), "bad": len(s.bad), "of": len(s.good) + len(s.neutral) + len(s.bad),
            "goodBy": s.good, "badBy": s.bad, "rejectedBy": s.rejected}


def methodCells(u, full):
    o = {}
    for m in METHODS:
        c = u.cells.get(m)
        if c is None:
            continue
        head = {"raw": c.raw, "norm": c.norm, "verdict": "rejected" if c.rejected else c.verdict}
        if full:
            head.update(c.body)  # Object.assign
        elif isinstance(c.body.get("rating"), str):
            head["rating"] = c.body["rating"]
        o[m] = head
    return o


# ---------------------------------------------------------------- main
def arr(x):
    return x if isinstance(x, list) else []


def obj(x):
    return x if isinstance(x, dict) else {}


def numOf(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else 0


def strOf(x):
    return x if isinstance(x, str) else ""


def pick(src, keys):
    """Copy the named keys that exist (values are strings, integers, booleans or nested arrays/objects of those)."""
    o = {}
    for k in keys:
        if k in src:
            o[k] = src[k]
    return o


def bestTime(argv):
    o = options(argv)
    hw = o["hw"]

    def inWin(mid):
        return not hw or ((mid >= hw[0] and mid < hw[1]) if hw[0] <= hw[1] else (mid >= hw[0] or mid < hw[1]))

    frm, to = o["from"], o["to"]
    fromS = ymd(frm); toS = ymd(to); nDays = to - frm + 1
    days = {}; slots = {}
    for d in range(frm, to + 1):
        days[d] = Unit(d, -1)

    def slotUnit(d, k):
        if d < frm or d > to or not o["hourMode"] or k < 0 or k > 11 or not inWin(2 * k):
            return None
        key = f"{d}:{k}"
        u = slots.get(key)
        if u is None:
            u = Unit(d, k); slots[key] = u
        return u

    b = o["birth"]; methodsOut = {}; P = MAP[o["purpose"]]
    lat, lon = o["lat"], o["lon"]
    for i, m in enumerate(METHODS):
        ep = P[i]
        skip = ""
        if m not in o["methods"]:
            methodsOut[m] = {"status": "not requested"}
            continue
        if m == "western" and lat is None:
            skip = "needs --lat/--lon (the place where the act happens)"
        elif (m == "bazi" or m == "ziwei") and not b:
            skip = "needs the birth data (--birth-date … --sex)"
        elif m == "ziwei" and not b.get("time"):
            skip = "紫微 needs the birth hour (時辰): give --birth-time"
        if skip:
            methodsOut[m] = {"status": "skipped", "reason": skip}
            continue
        notes = []
        fb = FALLBACK_NOTE.get(f"{m}:{o['purpose']}")
        if fb:
            notes.append(f"{fb} (best-time.md §3)")
        info = {"status": "used"}
        nd = 0; nh = 0
        if m == "western":
            args = ["elect", "--from", f"{ymd(frm - 1)}T23:00", "--to", f"{toS}T22:59", "--tz", o["tz"], "--lat", lat, "--lon", lon]
            if ep.startswith("house:"):
                args += ["--for-house", ep[6:]]
            elif ep:
                args += ["--purpose", ep]
            if o["hours"]:
                args += ["--hours", o["hours"]]
            args += ["--top", "100000"]
            if b and "lat" in b:
                args += ["--natal", "--birth-date", b["date"], *(["--birth-time", b["time"]] if b.get("time") else ["--birth-time-unknown"]),
                         "--birth-tz", b["tz"], "--birth-lat", b["lat"], "--birth-lon", b["lon"]]
            elif b:
                notes.append("not personalised: the radical election needs --birth-lat/--birth-lon")
            r = run("western", "astro", [*args, "--compact"])
            info["purpose"] = f"--for-house {ep[6:]}" if ep.startswith("house:") else ep or "(none: generic factors only)"
            info["personal"] = bool(b and "lat" in b)
            info["command"] = cmdline("western-astrology/engine/astro", args)
            if _truthy(r.get("natal")):
                info["natal"] = pick(obj(r.get("natal")), ["utc", "timeKnown", "ascSign", "ascRuler", "matterRuler"])
            info["verdictBasis"] = "relative: norm >= 75 good, <= 25 bad (the engine gives scores, not ratings)"
            notes.append("day = the best elect moment (20-minute steps) of the day; hour = the best moment of the 時辰")
            if not ep:
                notes.append("no engine purpose for 'general': generic factors only (electional.md §8.0)")
            if ep.startswith("house:"):
                notes.append(f"electional.md §8.0 has no engine purpose for '{o['purpose']}': --for-house {ep[6:]} is its stated stand-in; check the purpose rules (§8) by hand")
            bestDay = {}; bestSlot = {}  # bestSlot keyed by id(unit) -> (unit, candidate), insertion-ordered like the TS Map
            for c in map(obj, arr(r.get("candidates"))):
                loc = strOf(c.get("local")); d, k = slotOf(loc[0:10], loc[11:16])

                def better(prev, c=c, loc=loc):
                    return prev is None or numOf(c.get("score")) > numOf(prev.get("score")) or (numOf(c.get("score")) == numOf(prev.get("score")) and loc < strOf(prev.get("local")))
                if d >= frm and d <= to and better(bestDay.get(d)):
                    bestDay[d] = c
                su = slotUnit(d, k)
                if su is not None:
                    prev = bestSlot.get(id(su))
                    if better(prev[1] if prev else None):
                        bestSlot[id(su)] = (su, c)

            def wbody(c):
                bd = {"at": strOf(c.get("local"))}
                if "natalScore" in c:
                    bd["natalScore"] = c["natalScore"]
                bd["reasons"] = arr(c.get("reasons"))
                bd["moonNext"] = strOf(c.get("moonNext"))
                return bd
            for d, c in bestDay.items():
                days[d].cells[m] = cell(numOf(c.get("score")), False, "", True, wbody(c)); nd += 1
            for u, c in bestSlot.values():
                u.cells[m] = cell(numOf(c.get("score")), False, "", True, wbody(c)); nh += 1
        elif m == "qimen":
            person = ["--birth", b["date"], *(["--birth-time", b["time"]] if b.get("time") else []), "--birth-tz", b["tz"], "--sex", b["sex"]] if b else []
            base = ["--from", fromS, "--to", toS, "--tz", o["tz"], *(["--lon", lon] if lon is not None else []), "--purpose", ep]
            dArgs = ["qimen-select", "--scope", "day", *base, "--top", "100000", *person]
            r = run("qimen", "cn", [*dArgs, "--compact"])
            info["purpose"] = ep; info["personal"] = bool(b); info["command"] = cmdline("shared/cn-engine/cn", dArgs)
            if _truthy(r.get("person")):
                info["person"] = pick(obj(r.get("person")), ["dayPillar", "yearPillar", "birthYear"])
            info["verdictBasis"] = "good = the engine recommends the best direction (吉門 or purpose gate, >= 6) and the total is >= 6 (timing-selection.md §5); rejected = not among the engine's candidates; else neutral"
            notes.append("day = the 日家 board (qimen-select --scope day; --hours does not apply to it); directions are bearings from the starting point")

            def qbody(c, flagsKey, pillarKey):
                b0 = obj((arr(c.get("best")) or [None])[0])
                bd = {"board": strOf(c.get("ju")), "pillar": strOf(c.get(pillarKey)), "flags": arr(c.get(flagsKey))}
                if "personFlags" in c:
                    bd["personFlags"] = c["personFlags"]
                bd.update({"direction": strOf(b0.get("direction")), "palace": numOf(b0.get("palace")), "gate": strOf(b0.get("gate")), "star": strOf(b0.get("star")),
                           "deity": strOf(b0.get("deity")), "recommended": b0.get("recommended") is True, "mark": strOf(b0.get("mark")), "reasons": arr(b0.get("reasons"))})
                return bd

            def verdict(c):
                return "good" if obj((arr(c.get("best")) or [None])[0]).get("recommended") is True and numOf(c.get("score")) >= 6 else "neutral"

            def REJ(what):
                return {"reasons": [f"not among the engine's candidates: {what}"]}
            seen = set()
            for c in map(obj, arr(r.get("candidates"))):
                d = _dayOf(strOf(c.get("date")))
                if d not in days:
                    continue
                seen.add(d); days[d].cells[m] = cell(numOf(c.get("score")), False, verdict(c), False, qbody(c, "dayFlags", "day")); nd += 1
            for d in range(frm, to + 1):
                if d not in seen:
                    days[d].cells[m] = cell(0, True, "rejected", False, REJ("no usable direction on the 日家 board")); nd += 1
            if o["hourMode"]:
                hArgs = ["qimen-select", *base, *(["--hours", o["hours"]] if o["hours"] else []), "--top", "100000", *person]
                h = run("qimen", "cn", [*hArgs, "--compact"])
                info["hourCommand"] = cmdline("shared/cn-engine/cn", hArgs)
                notes.append("hour = the 時家 board of the 時辰 (qimen-select); a 時辰 missing from the candidates was rejected (五不遇時, 天網四張) or had no usable direction")
                got = set()
                for c in map(obj, arr(h.get("candidates"))):
                    t = strOf(c.get("time")); sp = t.find(" ")
                    d, k = slotOf(t[sp + 1:sp + 11], t[sp + 12:sp + 17])
                    su = slotUnit(d, k)
                    if su is None:
                        continue
                    got.add(id(su)); su.cells[m] = cell(numOf(c.get("score")), False, verdict(c), False, qbody(c, "hourFlags", "hour")); nh += 1
                for d in range(frm, to + 1):
                    for k in range(12):
                        su = slotUnit(d, k)
                        if su is None or id(su) in got:
                            continue
                        su.cells[m] = cell(0, True, "rejected", False, REJ("五不遇時 / 天網四張, or no usable direction")); nh += 1
        elif m == "zeri":
            args = ["zeri", "--from", fromS, "--to", toS, "--tz", o["tz"], *(["--lon", lon] if lon is not None else []), "--purpose", ep, "--top", "400",
                    *(["--shichen"] if o["hourMode"] else []), *(["--birth", b["date"], *(["--birth-time", b["time"]] if b.get("time") else []), "--birth-tz", b["tz"], "--sex", b["sex"]] if b else [])]
            r = run("zeri", "cn", [*args, "--compact"])
            info["purpose"] = ep; info["personal"] = bool(b); info["command"] = cmdline("shared/cn-engine/cn", args)
            if _truthy(r.get("person")):
                info["person"] = pick(obj(r.get("person")), ["pillars", "usefulElements", "taiSui"])
            info["verdictBasis"] = "engine rating: 吉 good, 平 neutral, 凶 bad, 忌 rejected (zeri.md §3); hours: in goodHours = good, otherwise bad (zeri.md §5)"
            for c in map(obj, arr(r.get("days"))):
                d = _dayOf(strOf(c.get("date"))); u = days.get(d)
                if u is None:
                    continue
                rej = c.get("rejected") is True; rt = strOf(c.get("rating"))
                bd = {"rating": rt, **pick(c, ["jianchu", "huangdao", "xiu", "chong"]), "reasons": arr(c.get("reasons"))}
                if "personFlags" in c:
                    bd["personFlags"] = c["personFlags"]
                u.cells[m] = cell(numOf(c.get("score")), rej, "rejected" if rej else "good" if rt == "吉" else "bad" if rt == "凶" else "neutral", False, bd)
                nd += 1
                if not o["hourMode"]:
                    continue
                good = {}
                for g in map(obj, arr(c.get("goodHours"))):
                    good[_js_index(BRANCHES, strOf(g.get("branch"))[0:1])] = g
                for k in range(12):
                    su = slotUnit(d, k)
                    if su is None:
                        continue
                    g = good.get(k)
                    su.cells[m] = cell(1 if g is not None else 0, False, "good" if g is not None else "bad", False,
                                       {"ganzhi": strOf(g.get("ganzhi")), "god": strOf(g.get("god")), "reasons": ["黃道 hour in goodHours"]} if g is not None
                                       else {"reasons": ["not in goodHours (黑道, 日破時, 五不遇時, or clashes the person)"]})
                    nh += 1
        elif m == "bazi":
            args = ["bazi", "--date", b["date"], "--time", b.get("time") or "12:00", *([] if b.get("time") else ["--no-hour"]), "--tz", b["tz"], *(["--lon", b["lon"]] if "lon" in b else []), "--sex", b["sex"],
                    "--days-from", fromS, "--days-to", toS, "--purpose", ep, "--top", js_str(nDays), *(["--hours"] if o["hourMode"] else [])]
            r = run("bazi", "cn", [*args, "--compact"])
            info["purpose"] = ep; info["personal"] = True; info["command"] = cmdline("shared/cn-engine/cn", args)
            info["natal"] = pick(obj(r.get("natal")), ["pillars", "dayMaster", "strength", "usefulElements"])
            info["verdictBasis"] = "engine rating (吉 >= 3, 凶 <= -2; luck-cycles.md §4.1); hours have no engine rating: relative (norm >= 75 good, <= 25 bad)"
            notes.append("流日/流時 only trigger what the 大運 and 流年 promise (luck-cycles.md §4.1, §5)")
            if not b.get("time"):
                notes.append("birth time unknown: three pillars (--no-hour)")
            for c in map(obj, arr(obj(r.get("dayScan")).get("days"))):
                d = _dayOf(strOf(c.get("date"))); u = days.get(d)
                if u is None:
                    continue
                rt = strOf(c.get("rating"))
                u.cells[m] = cell(numOf(c.get("score")), False, "good" if rt == "吉" else "bad" if rt == "凶" else "neutral", False,
                                  {"rating": rt, **pick(c, ["ganzhi", "stemTenGod", "branchTenGod", "flags"]), "reasons": arr(c.get("reasons"))})
                nd += 1
                for hh in map(obj, arr(c.get("hours"))):
                    su = slotUnit(d, _js_index(BRANCHES, strOf(hh.get("branch"))[0:1]))
                    if su is None:
                        continue
                    su.cells[m] = cell(numOf(hh.get("score")), False, "", True, {**pick(hh, ["ganzhi", "stemTenGod", "branchTenGod"]), "reasons": arr(hh.get("reasons"))}); nh += 1
        else:
            args = ["ziwei", "--date", b["date"], "--time", b["time"], "--tz", b["tz"], *(["--lon", b["lon"]] if "lon" in b else []), "--gender", "male" if b["sex"] == "m" else "female",
                    "--days-from", fromS, "--days-to", toS, "--purpose", ep, "--top", js_str(nDays)]
            r = run("ziwei", "cn", [*args, "--compact"])
            info["purpose"] = ep; info["personal"] = True; info["command"] = cmdline("shared/cn-engine/cn", args)
            info["chart"] = pick(obj(r.get("chart")), ["mingPalace", "bodyPalace", "fiveElementsClass", "palace", "natalPalace"])
            info["verdictBasis"] = "engine rating (吉 >= 3, 凶 <= -2; ziwei-doushu/references/timing.md §5.1)"
            notes.append("流日 四化 only time what the 大限 and 流年 already promise (timing.md §3, §9); no hour scores")
            for c in map(obj, arr(obj(r.get("dayScan")).get("days"))):
                d = _dayOf(strOf(c.get("date"))); u = days.get(d)
                if u is None:
                    continue
                rt = strOf(c.get("rating"))
                u.cells[m] = cell(numOf(c.get("score")), False, "good" if rt == "吉" else "bad" if rt == "凶" else "neutral", False,
                                  {"rating": rt, **pick(c, ["ganzhi", "dailyNatalPalace", "sihua"]), "reasons": arr(c.get("reasons"))})
                nd += 1
        info["evaluated"] = {"days": nd, "hours": nh} if o["hourMode"] and m != "ziwei" else {"days": nd}
        info["notes"] = notes
        methodsOut[m] = info
    dayUnits = list(days.values()); slotUnits = list(slots.values())
    normalise(dayUnits); normalise(slotUnits)
    rank_key = cmp_to_key(rankCmp)
    ranked = sorted(map(score, dayUnits), key=rank_key)

    def hoursOf(d):
        hs = sorted((score(u) for u in slotUnits if u.day == d and u.cells), key=rank_key)[:o["topHours"]]
        return [{"slot": f"{BRANCHES[s.u.slot]}時", "clock": slotClock(s.u.slot), "combined": s.combined, "agreement": agreement(s), "methods": methodCells(s.u, True)} for s in hs]
    used = [m for m in METHODS if obj(methodsOut.get(m)).get("status") == "used"]
    inp = {"from": fromS, "to": toS, "tz": o["tz"], "purpose": o["purpose"], "granularity": "hour" if o["hourMode"] else "day"}
    if o["hours"]:
        inp["hours"] = o["hours"]
    if lat is not None:
        inp["lat"] = lat; inp["lon"] = lon
    inp["methods"] = o["methods"]
    if b:
        bi = {"date": b["date"]}
        if b.get("time"):
            bi["time"] = b["time"]
        bi["tz"] = b["tz"]
        if "lat" in b:
            bi["lat"] = b["lat"]; bi["lon"] = b["lon"]
        bi["sex"] = "male" if b["sex"] == "m" else "female"
        inp["birth"] = bi
    inp["dayBoundary"] = "each day runs from 23:00 the evening before (子初換日); the 子時 slot (23:00-01:00) opens it"
    policy = ["Reference only: these are traditional timing methods; practical constraints come first (fortune-telling/SKILL.md, Reading policy)."]
    if o["purpose"] == "medical":
        policy.append("Medical and surgical dates are set by the doctor: use these scores only to choose among dates the medical team already considers safe, never to delay, refuse or change treatment (western-astrology/references/electional.md §1, medical.md §0; shared/zeri.md). Consult a doctor or another qualified medical professional.")
    else:
        policy.append("If the matter touches health, consult a doctor or another qualified medical professional.")
    if o["purpose"] in ["contract", "money", "legal", "property", "business"]:
        policy.append("For legal or financial decisions, also consult a lawyer or financial adviser.")
    out = {
        "command": "best-time", "input": inp, "methods": methodsOut,
        "scale": {
            "norm": "percentile (0-100) of the method's raw score among all units (days, or 時辰 slots) it scored in this window; ties share the average rank; rejected units get 0 and are left out of the population; a population of one gives 50. It compares units within this window only.",
            "verdict": "good / neutral / bad from the method's own rating or flags where the engine gives one, else relative (norm >= 75 good, <= 25 bad); rejected = the engine's hard rejection. Each method's verdictBasis says which.",
            "combined": "rounded mean of the norms of the methods that scored the unit (equal weights)",
            "agreement": "how many methods call the unit good / neutral / bad (rejected counts as bad)",
            "rank": "units rejected by fewer methods first, then higher combined, then more good minus bad, then earlier",
        },
        "evaluated": nDays,
    }
    if not used:
        out["note"] = "no method could score this request: see methods for the reasons"
    dl = []
    if used:
        for i, s in enumerate(ranked[:o["top"]]):
            e = {"rank": i + 1, "date": ymd(s.u.day), "combined": s.combined, "agreement": agreement(s), "methods": methodCells(s.u, True)}
            if o["hourMode"]:
                e["hours"] = hoursOf(s.u.day)
            dl.append(e)
    out["days"] = dl
    lw = []
    if used:
        start = max(0, len(ranked) - 3)
        for j in range(len(ranked) - 1, start - 1, -1):
            s = ranked[j]
            lw.append({"rank": j + 1, "date": ymd(s.u.day), "combined": s.combined, "agreement": agreement(s), "methods": methodCells(s.u, False)})
    out["lowest"] = lw
    out["policy"] = policy
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("help", "--help", "-h"):
        sys.stdout.buffer.write((HELP + "\n").encode("utf-8"))
        sys.stdout.flush()
        return 0
    try:
        out = bestTime(argv)
        sys.stdout.buffer.write((js_dumps(out, 0 if "--compact" in argv else 1) + "\n").encode("utf-8"))
        sys.stdout.flush()
        return 0
    except Exception as e:  # noqa: BLE001 - the TS CLI prints any error the same way
        sys.stderr.write(f"error: {e.args[0] if isinstance(e, ValueError) and e.args else e}\n")
        return 2


if __name__ == "__main__":
    sys.exit(main())
