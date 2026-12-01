# CLI commands. Every command prints JSON. Flags are identical in the TypeScript and C engines.
# Port of ts/src/cli/commands.ts.
import math as _m
import re
import time as _time
from ..jscompat import UNDEF, js_number, js_str, pad_start
from .args import num, str_, momentFrom
from ..core.time import julianDay, isoFromJd, ttFromUt, utFromTt, calendarFromJd, zoneOffsetAt
from ..core.ephem import lonAt, position, BODIES
from ..core.math import round, norm360, midpoint, separation
from ..core.rise import riseSet
from ..astro.chart import computeChart, describeLon, planetaryHour, DEFAULT_OPTIONS
from ..astro.predict import transits, stations, ingresses, nextReturn, progressedJd, progressedAngles, solarArc, solarArcHits, primaryDirections, YEAR_TROPICAL
from ..astro.timelords import profections, firdaria, zodiacalReleasing, decennials
from ..astro.eclipses import lunations, eclipses
from ..astro.relationship import synastry, composite, davison
from ..astro.acg import acgLines, linesNearPlace, parans, localSpace, ACG_BODIES, geodeticLines, localSpaceLines
from ..astro.horary import horary, moonVoid, electionScan, ELECT_PURPOSES, NATAL_ORB
from ..astro.aspects import aspectsBetween
from ..astro.constants import signOf, CHALDEAN, DAY_RULERS, MODERN_PLANETS, RULER
from ..astro.more import synastryContact, skyAspects, milestones, forecast, midpointsReport, ephemerisTable, planetPairEvents, criticalDays, rectify, retrogradeShadows, synastryTallies
from ..astro.wheel import renderWheel


def _undef(x): return x is None or x is UNDEF
def _has(a, k): return a.get(k) is not None  # a[k] !== undefined


def _find(lst, name):
    for p in lst:
        if p["name"] == name:
            return p
    raise ValueError("Cannot read properties of undefined (reading 'lon')")


_NUMLIKE = re.compile(r"^\d+(\.\d+)?\Z", re.ASCII)
_DATEFLAG = re.compile(r"^(-?\d+)-(\d+)-(\d+)(?:[T ](\d+):(\d+)(?::(\d+))?)?Z?\Z", re.ASCII)


def _now_jd():
    return (_time.time_ns() // 1000000) / 86400000 + 2440587.5  # Date.now(): whole milliseconds


def dateFlag(a, k, d=None):
    """Parse a date flag: "now", ISO date "YYYY-MM-DD[THH:MM[:SS]]" (UTC) or a JD number."""
    v = str_(a, k, d)
    if v == "now":
        return _now_jd()
    if _NUMLIKE.match(v) and js_number(v) > 100000:
        return js_number(v)
    m = _DATEFLAG.match(v)
    if not m:
        raise ValueError(f"bad --{k}: use YYYY-MM-DD[THH:MM] (UTC), a JD, or now")
    g = [0 if x is None else js_number(x) for x in m.groups()]
    return julianDay(g[0], g[1], g[2], g[3] + g[4] / 60 + g[5] / 3600)


def list_(a, k, d):
    v = a.get(k)
    if v is None or v is True:
        return d
    return [s.strip() for s in str_(a, k).split(",") if s.strip()]


def chartOptions(a, p=""):
    o = {}
    if _has(a, p + "house"):
        o["houseSystem"] = str_(a, p + "house")
    if _has(a, "terms"):
        o["terms"] = str_(a, "terms")
    if _has(a, "triplicity"):
        o["triplicity"] = str_(a, "triplicity")
    if _has(a, "node"):
        o["node"] = str_(a, "node")
    if _has(a, "lilith"):
        o["lilith"] = str_(a, "lilith")
    if a.get("asteroids"):
        o["asteroids"] = True
    if _has(a, "extra"):
        o["extra"] = list_(a, "extra", [])
    if _has(a, "orbs"):
        o["set"] = str_(a, "orbs")
    if a.get("minor"):
        o["minor"] = True
    if a.get("no-reverse-fortune"):
        o["reverseFortune"] = False
    if _has(a, "eros"):
        o["erosVersion"] = str_(a, "eros")
    if a.get(p + "time-unknown"):
        o["timeKnown"] = False
    if _has(a, "star-orb"):
        o["starOrb"] = num(a, "star-orb")
    if _has(a, "dodek"):
        d = num(a, "dodek")
        if d != 12 and d != 13:
            raise ValueError("--dodek must be 12 or 13")
        o["dodek"] = d
    return o


def natalFrom(a, p=""):
    """Natal chart from flags (prefix "" or "b-")."""
    lat, lon = num(a, p + "lat"), num(a, p + "lon")
    m = momentFrom(a, p, lon)
    opts = chartOptions(a, p)
    c = computeChart(m["jdUt"], lat, lon, opts)
    return {**c, "input": {**c["input"], "tzOffsetMinutes": m.get("tzOffsetMinutes", UNDEF), "tzNote": m.get("tzNote", UNDEF)}}


def natalPoints(c, withAngles=True):
    pts = [{"name": p["name"], "lon": p["lon"]} for p in c["points"] if p["name"] in [*MODERN_PLANETS, "chiron", "northNode"]]
    if withAngles and c["input"]["options"]["timeKnown"]:
        pts.append({"name": "asc", "lon": c["angles"]["asc"]["lon"]})
        pts.append({"name": "mc", "lon": c["angles"]["mc"]["lon"]})
    return pts


TU_BODIES = ["moon", "sun", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]


def timeUnknownBlock(jdUt, offMin):
    """What an unknown birth time leaves uncertain: the Moon's range over the local day and any sign changes that day."""
    start = _m.floor(jdUt + offMin / 1440 + 0.5) - 0.5 - offMin / 1440
    end = start + 1
    s, e = ttFromUt(start), ttFromUt(end)
    ms, me = lonAt("moon", s), lonAt("moon", e)
    signChanges = []
    for b in TU_BODIES:
        l0, l1 = lonAt(b, s), lonAt(b, e)
        if _m.floor(l0 / 30) == _m.floor(l1 / 30):
            continue
        lo, hi = s, e
        sg0 = _m.floor(l0 / 30)
        for _ in range(40):
            mid = (lo + hi) / 2
            if _m.floor(lonAt(b, mid) / 30) == sg0:
                lo = mid
            else:
                hi = mid
        signChanges.append({"body": b, "at": isoFromJd(utFromTt(hi)), "from": describeLon(l0)["pos"], "to": describeLon(l1)["pos"]})
    return {
        "note": "Birth time unknown: computed for the given/assumed clock time (12:00 by convention). Read signs, sign-based aspects between planets and dignities; treat everything below as unreliable.",
        "unreliable": ["angles (asc, mc, dsc, ic, vertex, eastPoint) and aspects to them", "houses, house placements and house rulerships", "lots (Fortune, Spirit …)", "Moon degree and Moon aspects (see moonRange)", "sect (day/night chart) and the planetary hour when the Sun is near the horizon", "time lords that need the Ascendant or sect (profections, firdaria, zodiacal releasing)", "primary directions, solar arcs to angles, progressed angles"],
        "dayStartUtc": isoFromJd(start), "dayEndUtc": isoFromJd(end),
        "moonRange": {"start": describeLon(ms)["pos"], "end": describeLon(me)["pos"], "startLon": ms, "endLon": me, "degreesTravelled": round(norm360(me - ms), 4)},
        "signChanges": signChanges,
    }


SIGN_LIST = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces"]
DEFAULT_TRANSITERS = ["jupiter", "saturn", "uranus", "neptune", "pluto", "chiron", "northNode"]
MAJOR = ["conjunction", "opposition", "square", "trine", "sextile"]


def _chart(a):
    c = natalFrom(a)
    if c["input"]["options"]["timeKnown"]:
        return c
    off = c["input"]["tzOffsetMinutes"]
    return {**c, "timeUnknown": timeUnknownBlock(c["input"]["jdUt"], 0 if _undef(off) else off)}


def _is_integer(x):
    if isinstance(x, bool):
        return False
    if isinstance(x, int):
        return True
    return isinstance(x, float) and _m.isfinite(x) and x.is_integer()


def _wheel(a):
    # SVG chart wheel: natal (inner) + optional outer ring (--transits DATE, or a second chart from the b- flags)
    size = num(a, "size", 720)
    if not _is_integer(size) or size < 100 or size > 4000:
        raise ValueError("--size must be an integer 100..4000")
    theme = str_(a, "theme", "light")
    if theme != "light" and theme != "dark":
        raise ValueError("--theme light|dark")
    bi = _has(a, "b-date") or _has(a, "b-utc") or _has(a, "b-jd")
    tr = _has(a, "transits")
    if bi and tr:
        raise ValueError("--transits and the b- flags are exclusive (one outer ring)")
    if a.get("cross-aspects") and not bi and not tr:
        raise ValueError("--cross-aspects needs --transits or the b- flags")
    c = natalFrom(a)
    tk, opt = c["input"]["options"]["timeKnown"], c["input"]["options"]

    def bodiesOf(x): return [{"name": p["name"], "lon": p["lon"], "retro": bool(p.get("retrograde"))} for p in x["points"] if p["name"] != "southNode"]
    inner = bodiesOf(c)
    outer = None; B = None; tJd = 0
    if bi:
        B = natalFrom(a, "b-")
        outer = bodiesOf(B)
        if B["input"]["options"]["timeKnown"]:
            outer.append({"name": "asc", "lon": B["angles"]["asc"]["lon"], "retro": False})
            outer.append({"name": "mc", "lon": B["angles"]["mc"]["lon"], "retro": False})
    if tr:
        tJd = dateFlag(a, "transits")
        t = computeChart(tJd, c["input"]["lat"], c["input"]["lon"], {**opt, "timeKnown": True})
        outer = bodiesOf(t)

    # aspects: the chart's own (majors unless --minor), or inner-outer contacts with --cross-aspects; conjunctions are not drawn
    def ranked(lst, withAngles): return [*lst, {"name": "asc", "lon": c["angles"]["asc"]["lon"]}, {"name": "mc", "lon": c["angles"]["mc"]["lon"]}] if withAngles else lst
    def keep(t): return t != "conjunction" and (opt["minor"] or t in MAJOR)
    asp = []
    crossOrb = num(a, "cross-orb", 3)

    def findIndex(lst, name):
        for i, p in enumerate(lst):
            if p["name"] == name:
                return i
        return -1
    if a.get("cross-aspects") and outer:
        A = ranked(inner, tk); Bl = outer
        pa = [{"name": p["name"], "lon": p["lon"], "speed": 0, "isAngle": p["name"] == "asc" or p["name"] == "mc"} for p in A]
        pb = [{"name": p["name"], "lon": p["lon"], "speed": 0, "isAngle": p["name"] == "asc" or p["name"] == "mc"} for p in Bl]
        for x in aspectsBetween(pa, pb, {"set": opt["set"], "minor": opt["minor"]}, "A", "B"):
            if not keep(x["type"]) or x["orb"] > crossOrb:
                continue
            i, j = findIndex(A, x["p1"][2:]), findIndex(Bl, x["p2"][2:])
            asp.append({"k": i * 1000 + j, "x": {"a": A[i]["lon"], "b": Bl[j]["lon"], "type": x["type"], "orb": x["orb"]}})
    else:
        A = ranked(inner, tk)
        for x in c["aspects"]:
            if not keep(x["type"]):
                continue
            i, j = findIndex(A, x["p1"]), findIndex(A, x["p2"])
            if i < 0 or j < 0:
                continue
            asp.append({"k": i * 1000 + j, "x": {"a": A[i]["lon"], "b": A[j]["lon"], "type": x["type"], "orb": x["orb"]}})
    srt = []
    for e in asp:
        j = len(srt)
        while j > 0 and srt[j - 1]["k"] > e["k"]:
            j -= 1
        srt.insert(j, e)

    # header
    def dm(v, pos, neg):
        m = _m.floor(abs(v) * 60 + 0.5)
        return f"{js_str(_m.floor(m / 60))}°{pad_start(js_str(m % 60), 2, '0')}'{neg if v < 0 else pos}"

    def place(p): return f"{dm(num(a, p + 'lat'), 'N', 'S')} {dm(num(a, p + 'lon'), 'E', 'W')}"

    def moment(p):
        if _has(a, p + "jd"):
            return f"JD {str_(a, p + 'jd')}"
        if _has(a, p + "utc"):
            return f"{str_(a, p + 'utc')} UT"
        return f"{str_(a, p + 'date')} {'time unknown' if a.get(p + 'time-unknown') else str_(a, p + 'time', '12:00')} {str_(a, p + 'tz', 'UTC')}"
    title = str_(a, "title") if _has(a, "title") and a["title"] is not True else "Synastry biwheel" if bi else "Natal chart with transits" if tr else "Natal chart"
    houseName = c["meta"]["houseSystem"]
    hw = c["meta"]["houseWarning"]
    header = [{"text": title, "cls": "h1"}]
    header.append({"text": f"{'Inner: ' if outer else ''}{moment('')} · {place('')} · {houseName if tk else 'no houses'}", "cls": "h2"})
    if bi:
        bt = str_(a, "b-title") + " · " if _has(a, "b-title") and a["b-title"] is not True else ""
        header.append({"text": f"Outer: {bt}{moment('b-')} · {place('b-')}{'' if B['input']['options']['timeKnown'] else ' (time unknown)'}", "cls": "h2 o"})
    if tr:
        header.append({"text": f"Outer: transits {isoFromJd(tJd)[:16].replace('T', ' ', 1) + ' UT' if str_(a, 'transits') == 'now' else str_(a, 'transits')}", "cls": "h2 o"})
    if not tk:
        header.append({"text": "Birth time unknown: houses and angles omitted; 0° Aries at 9 o'clock", "cls": "h3"})
    if tk and hw:
        header.append({"text": hw, "cls": "h3"})
    asp_set = (("inner-outer (synastry)" if bi else "transit-to-natal") + f" within {js_str(crossOrb)}°") if a.get("cross-aspects") else "natal"
    header.append({"text": f"Aspects: {asp_set}, {'major + minor' if opt['minor'] else 'major'} · tropical, geocentric", "cls": "h3"})
    svg = renderWheel({
        "size": size, "dark": theme == "dark", "title": title, "header": header, "base": c["angles"]["asc"]["lon"] if tk else 0, "houses": tk,
        "cusps": [x["lon"] for x in c["houses"]["cusps"]], "angles": [c["angles"]["asc"]["lon"], c["angles"]["mc"]["lon"], c["angles"]["dsc"]["lon"], c["angles"]["ic"]["lon"]],
        "inner": inner, "outer": outer, "aspects": [e["x"] for e in srt],
    })
    if a.get("out") is None or a.get("out") is True:
        return svg
    file = str_(a, "out")
    with open(file, "w", encoding="utf-8", newline="") as fh:
        fh.write(svg)
    res = {
        "file": file, "bytes": len(svg.encode("utf-8")), "size": size, "theme": theme, "house": houseName if tk else None,
        "orientation": "Ascendant at 9 o'clock" if tk else "0° Aries at 9 o'clock (birth time unknown: no houses or angles)",
        "bodies": [p["name"] for p in inner],
    }
    if outer:
        res["outer"] = {"kind": "biwheel" if bi else "transits", "bodies": [p["name"] for p in outer]}
    res["aspects"] = {"set": "cross" if a.get("cross-aspects") else "natal", "count": len(srt)}
    if tk and hw:
        res["houseWarning"] = hw
    return res


def _positions(a):
    jd = momentFrom(a, "", 0)["jdUt"] if _has(a, "jd") or _has(a, "utc") or _has(a, "date") else dateFlag(a, "at", "now")
    bodies = list_(a, "bodies", [*BODIES])
    out = []
    for b in bodies:
        p = position(b, jd)
        r = {"body": b, **describeLon(p["lon"]), "lon": round(p["lon"], 6), "lat": round(p["lat"], 5), "speed": round(p["speed"], 5), "retrograde": p["retrograde"], "ra": round(p["ra"], 5), "dec": round(p["dec"], 5), "distAU": round(p["dist"], 7)}
        if p.get("approx"):
            r["approx"] = True
        out.append(r)
    return {"utc": isoFromJd(jd), "jdUt": round(jd, 8), "positions": out}


def _orb(a): return 1 if not _has(a, "orb") else num(a, "orb")


def _transits(a):
    c = natalFrom(a)
    if a.get("composite"):
        # transits to the composite chart (midpoints of person A and person B)
        B = natalFrom(a, "b-")
        names = [*MODERN_PLANETS, "chiron", "northNode"]
        comp = [{"name": n, "lon": midpoint(_find(c["points"], n)["lon"], _find(B["points"], n)["lon"])} for n in names]
        comp.append({"name": "mc", "lon": midpoint(c["angles"]["mc"]["lon"], B["angles"]["mc"]["lon"])})
        from_ = dateFlag(a, "from", "now")
        to = dateFlag(a, "to") if a.get("to") else from_ + 365.25
        return {"composite": True, "from": isoFromJd(from_), "to": isoFromJd(to), "hits": transits(comp, from_, to, list_(a, "bodies", DEFAULT_TRANSITERS), list_(a, "aspects", MAJOR), _orb(a))}
    from_ = dateFlag(a, "from", "now")
    to = dateFlag(a, "to") if a.get("to") else from_ + 365.25
    return {
        "natal": c["input"], "from": isoFromJd(from_), "to": isoFromJd(to),
        "hits": transits(natalPoints(c), from_, to, list_(a, "bodies", DEFAULT_TRANSITERS), list_(a, "aspects", MAJOR), _orb(a)),
    }


def _sky(a):
    from_ = dateFlag(a, "from", "now")
    to = dateFlag(a, "to") if a.get("to") else from_ + 365.25
    bodies = list_(a, "bodies", ["mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "chiron"])
    retrogradeNow = []
    for b in bodies:
        p = position(b, from_)
        if p["speed"] < 0:
            retrogradeNow.append({"body": b, "pos": describeLon(p["lon"])["pos"], "speed": p["speed"]})
    return {"from": isoFromJd(from_), "to": isoFromJd(to), "retrogradeNow": retrogradeNow, "stations": stations(from_, to, bodies),
            "retrogradeShadows": retrogradeShadows(from_, to, list_(a, "shadow-bodies", ["mercury", "venus", "mars"])),
            "ingresses": ingresses(from_, to, list_(a, "ingress-bodies", ["sun", *bodies])), "lunations": lunations(from_, to, bool(a.get("quarters")))}


def _eclipses(a):
    from_ = dateFlag(a, "from", "now")
    to = dateFlag(a, "to") if a.get("to") else from_ + 366
    return {"from": isoFromJd(from_), "to": isoFromJd(to), "eclipses": eclipses(from_, to)}


def _return(a):
    c = natalFrom(a)
    type_ = str_(a, "type", "solar")
    body = "sun" if type_ == "solar" else "moon" if type_ == "lunar" else type_
    natalLon = _find(c["points"], body)["lon"]
    if _has(a, "year"):
        # the return nearest the birthday in that calendar year: start searching 5 days before the birthday
        b = calendarFromJd(c["input"]["jdUt"])
        searchFrom = julianDay(num(a, "year"), b["month"], min(b["day"], 28)) - 5
    else:
        searchFrom = dateFlag(a, "after", "now")
    t = nextReturn(body, natalLon, searchFrom, c["input"]["jdUt"] if a.get("precess") else None)
    if t is None:
        raise ValueError("return not found in search window")
    lat = num(a, "at-lat") if _has(a, "at-lat") else c["input"]["lat"]
    lon = num(a, "at-lon") if _has(a, "at-lon") else c["input"]["lon"]
    rc = computeChart(t, lat, lon, chartOptions(a))
    # return-chart planets in the natal houses
    overlay = [{"planet": p["name"], "pos": p["pos"], "returnHouse": p["house"], "natalHouse": houseIn(p["lon"], c) if c["input"]["options"]["timeKnown"] else None} for p in rc["points"] if p["name"] in MODERN_PLANETS]
    return {"type": type_, "body": body, "natalLon": natalLon, "precessionCorrected": bool(a.get("precess")), "moment": isoFromJd(t), "location": {"lat": lat, "lon": lon}, "chart": rc, "overlayOnNatal": overlay}


_PH = ["New", "Crescent", "First Quarter", "Gibbous", "Full", "Disseminating", "Last Quarter", "Balsamic"]


def _progress(a):
    c = natalFrom(a)
    inp = c["input"]
    target = dateFlag(a, "target", "now")
    kind = str_(a, "kind", "secondary")
    # secondary: 1 day after birth = 1 year of life; tertiary: 1 day = 1 tropical lunar month (27.321582 d) of life;
    # minor: 1 lunar month after birth = 1 year of life.
    years = (target - inp["jdUt"]) / YEAR_TROPICAL
    if kind == "tertiary":
        pj = inp["jdUt"] + (target - inp["jdUt"]) / 27.321582
    elif kind == "minor":
        pj = inp["jdUt"] + years * 27.321582
    else:
        pj = progressedJd(inp["jdUt"], target, 1)
    method = str_(a, "angles", "sa-ra")
    ang = progressedAngles(inp["jdUt"], pj, inp["lat"], inp["lon"], method, years, inp["options"]["houseSystem"])
    pc = computeChart(pj, inp["lat"], inp["lon"], chartOptions(a))
    names = [*MODERN_PLANETS, "chiron", "northNode"]
    prog = [{"name": p["name"], "lon": p["lon"], "speed": 0 if _undef(p.get("speed")) else p["speed"]} for p in pc["points"] if p["name"] in names]
    prog.append({"name": "asc", "lon": ang["asc"], "speed": 0, "isAngle": True})
    prog.append({"name": "mc", "lon": ang["mc"], "speed": 0, "isAngle": True})
    nat = [{**p, "speed": 0} for p in natalPoints(c)]
    orb = _orb(a)
    asp = [x for x in aspectsBetween(prog, nat, {"set": "modern", "minor": bool(a.get("minor")), "orbScale": 1}, "prog", "natal") if x["orb"] <= orb]
    pm, ps = _find(pc["points"], "moon"), _find(pc["points"], "sun")
    phaseAngle = norm360(pm["lon"] - ps["lon"])
    tk = inp["options"]["timeKnown"]
    return {
        "kind": kind, "target": isoFromJd(target), "ageYears": round(years, 4), "progressedMoment": isoFromJd(pj),
        "angles": {"method": method, "asc": {"lon": round(ang["asc"], 5), **describeLon(ang["asc"])}, "mc": {"lon": round(ang["mc"], 5), **describeLon(ang["mc"])}},
        "planets": [{"name": p["name"], "pos": p["pos"], "lon": p["lon"], "speed": p.get("speed", UNDEF), "retrograde": p.get("retrograde", UNDEF), "natalHouse": houseIn(p["lon"], c) if tk else None, "outOfBounds": p.get("outOfBounds", UNDEF)} for p in pc["points"] if p["name"] in names],
        "progressedMoon": {"pos": pm["pos"], "natalHouse": houseIn(pm["lon"], c) if tk else None},
        "progressedLunation": {"angle": round(phaseAngle, 3), "phase": _PH[_m.floor(phaseAngle / 45)]},
        "aspectsToNatal": [{**x, "orb": round(x["orb"], 3), "exactIn": UNDEF} for x in asp],
    }


def _solar_arc(a):
    c = natalFrom(a)
    key = str_(a, "key", "solar")
    sgn = -1 if a.get("converse") else 1  # converse: points are directed backwards by the arc
    if _has(a, "from"):
        from_ = dateFlag(a, "from")
        to = dateFlag(a, "to") if a.get("to") else from_ + 365.25 * 5
        return {"key": key, "from": isoFromJd(from_), "to": isoFromJd(to), "converse": bool(a.get("converse")), "hits": solarArcHits(natalPoints(c), c["input"]["jdUt"], from_, to, list_(a, "aspects", ["conjunction", "opposition", "square", "semisquare", "sesquiquadrate"]), key, sgn)}
    target = dateFlag(a, "target", "now")
    arc = solarArc(c["input"]["jdUt"], target, key)
    dir_ = [{"name": p["name"], "lon": norm360(p["lon"] + sgn * arc), "speed": sgn} for p in natalPoints(c)]
    nat = [{**p, "speed": 0, "isAngle": True} for p in natalPoints(c)]
    orb = _orb(a)
    contacts = [{"directed": x["p1"][3:], "aspect": x["type"], "natal": x["p2"][6:], "orb": round(x["orb"], 3), "applying": x["applying"]}
                for x in aspectsBetween(dir_, nat, {"set": "modern", "minor": True}, "SA", "natal") if x["orb"] <= orb and x["p1"][3:] != x["p2"][6:]]
    return {
        "key": key, "converse": bool(a.get("converse")), "target": isoFromJd(target), "arc": round(arc, 4), "directed": [{"name": d["name"], "lon": round(d["lon"], 4), **describeLon(d["lon"])} for d in dir_],
        "contacts": contacts,
    }


def _directions(a):
    c = natalFrom(a)
    lons = {}
    for p in c["points"]:
        lt = p.get("lat")
        lons[p["name"]] = {"lon": p["lon"], "lat": 0 if _undef(lt) else lt}
    res = primaryDirections(lons, c["input"]["jdUt"], c["input"]["lat"], c["input"]["lon"], {
        "key": str_(a, "key", "naibod"), "maxAge": num(a, "max-age", 90), "converse": bool(a.get("converse")),
        "significators": list_(a, "significators", ["asc", "mc", "sun", "moon"]), "promissors": list_(a, "promissors", ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]),
        "zodiacal": a.get("mundane") is not True or a.get("zodiacal") is True, "mundane": bool(a.get("mundane")), "aspects": list_(a, "aspects", MAJOR),
    })
    if _has(a, "from-age"):
        res = [d for d in res if d["age"] >= num(a, "from-age")]
    return {"method": "Placidus semi-arc", "key": str_(a, "key", "naibod"), "directions": res}


_SEVEN = ("sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn")


def _planet_signs(c): return {p["name"]: signOf(p["lon"]) for p in c["points"] if p["name"] in _SEVEN}


def _profection(a):
    c = natalFrom(a)
    return profections(c["angles"]["asc"]["lon"], c["input"]["jdUt"], dateFlag(a, "target", "now"), _planet_signs(c))


def _firdaria(a):
    c = natalFrom(a)
    return firdaria(c["input"]["jdUt"], c["sect"]["isDay"], str_(a, "variant", "A"), num(a, "year-days", YEAR_TROPICAL), num(a, "cycles", 1))


def _zr(a):
    c = natalFrom(a)
    lotName = str_(a, "lot", "spirit")
    lot = next((l for l in c["lots"] if l["name"].lower().startswith(lotName.lower())), None)
    if lot is None:
        raise ValueError("Cannot read properties of undefined (reading 'name')")
    target = dateFlag(a, "target", "now")
    from_ = dateFlag(a, "from") if _has(a, "from") else target - 1
    to = dateFlag(a, "to") if _has(a, "to") else target + 1
    return {
        "lot": lot["name"], "lotPos": lot["pos"], "fortune": c["lots"][0]["pos"], "yearDays": num(a, "year-days", 360), "levels": num(a, "levels", 2),
        "periods": zodiacalReleasing(lot["lon"], c["lots"][0]["lon"], c["input"]["jdUt"], {"yearDays": num(a, "year-days", 360), "levels": num(a, "levels", 2), "fromUt": from_, "toUt": to}),
    }


def _decennials(a):
    c = natalFrom(a)
    l = {p["name"]: p["lon"] for p in c["points"]}
    return decennials(l, c["sect"]["isDay"], c["input"]["jdUt"], str_(a, "releaser") if a.get("releaser") else None, num(a, "year-days", 360))


def _timelords(a):
    c = natalFrom(a)
    target = dateFlag(a, "target", "now")
    ps = _planet_signs(c)
    f = firdaria(c["input"]["jdUt"], c["sect"]["isDay"], str_(a, "variant", "A"), YEAR_TROPICAL, 2)
    t = isoFromJd(target)
    curF = next((p for p in reversed(f["periods"]) if p["start"] <= t), None)
    if curF is None:
        raise ValueError("Cannot read properties of undefined (reading 'subs')")
    curSub = next((s for s in reversed(curF["subs"]) if s["start"] <= t), None) if curF.get("subs") else None

    def zr(lot):
        res = []
        for p in zodiacalReleasing(c["lots"][lot]["lon"], c["lots"][0]["lon"], c["input"]["jdUt"], {"yearDays": 360, "levels": 3, "fromUt": target, "toUt": target}):
            ch = p.get("children")
            l2 = [f"{q['sign']} ({q['lord']}){' LOOSING OF THE BOND' if q.get('loosing') else ''}{' ' + q['peak'] if q.get('peak') else ''}" for q in ch] if ch is not None else None
            c0 = ch[0] if ch else None
            ch3 = c0.get("children") if c0 else None
            l3 = [f"{q['sign']} ({q['lord']})" for q in ch3] if ch3 is not None else None
            res.append({"L1": f"{p['sign']} ({p['lord']}){' ' + p['peak'] if p.get('peak') else ''}", "L2": l2[0] if l2 else UNDEF, "L3": l3[0] if l3 else UNDEF,
                        "L2Start": c0["start"] if c0 else UNDEF, "L2End": c0["end"] if c0 else UNDEF})
        return res
    zs, zf = zr(1), zr(0)
    return {"target": t, "sect": "day" if c["sect"]["isDay"] else "night", "profection": profections(c["angles"]["asc"]["lon"], c["input"]["jdUt"], target, ps),
            "firdaria": {"major": curF["lord"], "sub": curSub["lord"] if curSub else UNDEF, "majorStart": curF["start"], "majorEnd": curF["end"], "subStart": curSub["start"] if curSub else UNDEF},
            "zrSpirit": zs[0] if zs else UNDEF, "zrFortune": zf[0] if zf else UNDEF}


_SYN_NAMES = [*MODERN_PLANETS, "chiron", "northNode"]
_MAXORB = {"conjunction": 10, "opposition": 10, "square": 9, "trine": 9, "sextile": 6, "quincunx": 3, "semisquare": 2.5, "sesquiquadrate": 2.5}


def _maxOrb(t): return _MAXORB.get(t, 2)


def _synastry(a):
    from ..jscompat import js_sign
    A, B = natalFrom(a), natalFrom(a, "b-")
    syn = synastry(A, B, {"set": "modern", "minor": bool(a.get("minor"))})
    decl = []
    for x in A["points"]:
        for y in B["points"]:
            if _undef(x.get("dec")) or _undef(y.get("dec")) or x["name"] not in _SYN_NAMES or y["name"] not in _SYN_NAMES:
                continue
            if js_sign(x["dec"]) == js_sign(y["dec"]) and abs(x["dec"] - y["dec"]) <= 1:
                decl.append({"p1": "A." + x["name"], "p2": "B." + y["name"], "type": "parallel", "orb": round(abs(x["dec"] - y["dec"]), 3)})
            elif js_sign(x["dec"]) != js_sign(y["dec"]) and abs(x["dec"] + y["dec"]) <= 1:
                decl.append({"p1": "A." + x["name"], "p2": "B." + y["name"], "type": "contraparallel", "orb": round(abs(x["dec"] + y["dec"]), 3)})
    vtx = []

    def vt(X, Y, lx, ly):
        if not X["input"]["options"]["timeKnown"]:
            return
        for y in Y["points"]:
            if y["name"] not in [*MODERN_PLANETS, "northNode"]:
                continue
            for t, ang in (("conjunction", 0), ("opposition", 180)):
                o = abs(separation(X["angles"]["vertex"]["lon"], y["lon"]) - ang)
                if o <= 1.5:
                    vtx.append({"p1": lx + ".vertex", "p2": ly + "." + y["name"], "type": t, "orb": round(o, 3)})
    vt(A, B, "A", "B"); vt(B, A, "B", "A")
    interAspects = []
    for i, x in enumerate(syn["interAspects"]):
        c = synastryContact(syn["interAspects"], i, _maxOrb)
        interAspects.append({**x, "weight": round(c["w"], 2), "categories": [k for k, v in c["T"].items() if v > 0]})
    return {"A": summary(A), "B": summary(B), **syn, "interAspects": interAspects, "declinations": decl, "vertexContacts": vtx, "tallies": synastryTallies(syn["interAspects"], _maxOrb)}


def _composite(a):
    A, B = natalFrom(a), natalFrom(a, "b-")
    if _has(a, "target"):
        # progressed composite: progress both charts (secondary) to the target date, then take midpoints
        t = dateFlag(a, "target")
        A = {**A, **computeChart(progressedJd(A["input"]["jdUt"], t), A["input"]["lat"], A["input"]["lon"], A["input"]["options"])}
        B = {**B, **computeChart(progressedJd(B["input"]["jdUt"], t), B["input"]["lat"], B["input"]["lon"], B["input"]["options"])}
    return composite(A, B, str_(a, "angles", "derived"), str_(a, "house", DEFAULT_OPTIONS["houseSystem"]), {"set": "modern", "minor": bool(a.get("minor"))}, num(a, "at-lat") if _has(a, "at-lat") else None)


def _davison(a):
    A, B = natalFrom(a), natalFrom(a, "b-")
    return davison(A, B, chartOptions(a))


def _acg(a):
    c = natalFrom(a)
    inp = c["input"]
    bodies = list_(a, "bodies", ACG_BODIES)
    inMundo = not a.get("zodiaco")
    out = {"natal": inp, "convention": "in mundo (actual body incl. latitude, Lewis)" if inMundo else "in zodiaco (ecliptic degree, latitude 0)"}
    pr = parans(inp["jdUt"], bodies, inMundo) if a.get("parans") else None
    if _has(a, "place"):
        places = [[js_number(x) for x in s.split(",")] for s in js_str(a["place"]).split(";")]
        res = []
        for pl in places:
            la = pl[0]
            lo = pl[1] if len(pl) > 1 else _m.nan
            r = {"lat": la, "lon": lo if len(pl) > 1 else UNDEF, "lines": linesNearPlace(inp["jdUt"], la, lo, bodies, inMundo, num(a, "max-km", 1500)), "localSpace": localSpace(inp["jdUt"], la, lo, bodies)}
            if pr is not None:
                # parans work along a whole latitude band: list those within 1° of each place's latitude
                r["parans"] = [{**x, "latitudeDiff": round(x["latitude"] - la, 3)} for x in pr if abs(x["latitude"] - la) <= 1]
            res.append(r)
        out["places"] = res
    if _has(a, "geodetic"):
        out["geodetic"] = {"variant": str_(a, "geodetic", "sepharial"), "lines": geodeticLines(inp["jdUt"], bodies, "sepharial" if a["geodetic"] is True else str_(a, "geodetic"), num(a, "lat-step", 2))}
    if a.get("local-space"):
        out["localSpaceLines"] = localSpaceLines(inp["jdUt"], inp["lat"], inp["lon"], bodies)
    if a.get("lines") or (not _has(a, "place") and not _has(a, "geodetic") and not a.get("local-space") and not a.get("parans")):
        out["lines"] = acgLines(inp["jdUt"], bodies, inMundo, num(a, "lat-step", 2))
    if pr is not None:
        out["parans"] = pr
    return out


def _relocate(a):
    c = natalFrom(a)
    return computeChart(c["input"]["jdUt"], num(a, "at-lat"), num(a, "at-lon"), chartOptions(a))


def _noMoment(a): return not _has(a, "date") and not _has(a, "utc") and not _has(a, "jd")


def _horary(a):
    lat, lon = num(a, "lat"), num(a, "lon")
    m = {"jdUt": dateFlag(a, "at", "now")} if _noMoment(a) else momentFrom(a, "", lon)
    off = m.get("tzOffsetMinutes", UNDEF)
    if _undef(off):
        off = zoneOffsetAt(m["jdUt"], str_(a, "tz"), lon) if _has(a, "tz") else None
    h = horary(m["jdUt"], lat, lon, chartOptions(a))
    asked = {"utc": isoFromJd(m["jdUt"])}
    if off is not None:
        asked["tzOffsetMinutes"] = off
        asked["local"] = isoFromJd(m["jdUt"] + off / 1440).replace("T", " ", 1).replace("Z", "", 1)
    if m.get("tzNote"):
        asked["tzNote"] = m["tzNote"]
    return {"asked": asked, **h}


def _moon_void(a):
    return moonVoid(dateFlag(a, "at", "now") if _noMoment(a) else momentFrom(a, "", 0)["jdUt"], bool(a.get("modern")))


def _hours(a):
    lat, lon = num(a, "lat"), num(a, "lon")
    day = dateFlag(a, "date", "now")
    ev = riseSet("sun", day - 0.5, day + 2, lat, lon)
    rise = next((t for t in ev["rise"] if t >= day - 0.5 + 0.0001), None)
    set_ = next((t for t in ev["set"] if t > rise), None) if rise is not None else None
    nxt = next((t for t in ev["rise"] if t > set_), None) if set_ is not None else None
    if not rise or not set_ or not nxt:
        raise ValueError("no sunrise/sunset (polar day/night)")
    ruler = DAY_RULERS[_m.floor(rise + lon / 360 + 1.5) % 7]
    i0 = CHALDEAN.index(ruler)
    hours = []
    for i in range(24):
        st = rise + i * (set_ - rise) / 12 if i < 12 else set_ + (i - 12) * (nxt - set_) / 12
        hours.append({"hour": i + 1, "part": "day" if i < 12 else "night", "start": isoFromJd(st), "ruler": CHALDEAN[(i0 + i) % 7]})
    return {"dayRuler": ruler, "sunrise": isoFromJd(rise), "sunset": isoFromJd(set_), "nextSunrise": isoFromJd(nxt), "hours": hours, "current": planetaryHour(dateFlag(a, "at"), lat, lon) if a.get("at") else UNDEF}


_HOURS = re.compile(r"^(\d{1,2})-(\d{1,2})\Z", re.ASCII)


def _elect(a):
    # with --tz, --from/--to are local clock times and candidates also show local time
    lon = num(a, "lon")
    tz = str_(a, "tz") if _has(a, "tz") else None

    def toUt(k):
        n = dateFlag(a, k)
        if not tz or str_(a, k) == "now" or _NUMLIKE.match(str_(a, k)):
            return n
        o1 = zoneOffsetAt(n, tz, lon)
        return n - zoneOffsetAt(n - o1 / 1440, tz, lon) / 1440
    from_, to = toUt("from"), toUt("to")
    if to - from_ > 62:
        raise ValueError("window too long (max 62 days); narrow it or raise --step")
    purpose = str_(a, "purpose") if _has(a, "purpose") else None
    if purpose and purpose not in ELECT_PURPOSES:
        raise ValueError(f"--purpose {'|'.join(ELECT_PURPOSES.keys())}")
    hours = None
    if _has(a, "hours"):
        m = _HOURS.match(str_(a, "hours"))
        if not m or int(m.group(1)) > 24 or int(m.group(2)) > 24:
            raise ValueError("--hours HH-HH (local clock, e.g. 08-20)")
        hours = [int(m.group(1)), int(m.group(2))]
    house = num(a, "for-house") if _has(a, "for-house") else None
    # --natal: radical election against the native's chart given with --birth-* flags (electional.md §3.2)
    if not _has(a, "natal") and any(k.startswith("birth-") for k in a):
        raise ValueError("--birth-* flags need --natal")
    if _has(a, "natal") and a["natal"] is not True:
        raise ValueError("--natal takes no value; give the birth data with --birth-date --birth-time --birth-tz --birth-lat --birth-lon")
    natal = natalFrom(a, "birth-") if a.get("natal") else None
    h = house if house is not None else (ELECT_PURPOSES[purpose][0] if purpose else None)
    tkn = natal["input"]["options"]["timeKnown"] if natal else None
    out = {"from": isoFromJd(from_), "to": isoFromJd(to)}
    if tz:
        out["tz"] = tz
    if purpose:
        out["purpose"] = purpose; out["house"] = ELECT_PURPOSES[purpose][0]; out["significator"] = ELECT_PURPOSES[purpose][1]
    if hours:
        out["hours"] = str_(a, "hours")
    if natal:
        ni = natal["input"]
        nb = {"utc": ni["utc"], "lat": ni["lat"], "lon": ni["lon"]}
        if not _undef(ni.get("tzOffsetMinutes")):
            nb["tzOffsetMinutes"] = ni["tzOffsetMinutes"]
        nb["timeKnown"] = tkn
        if tkn:
            nb["ascSign"] = natal["chartRuler"]["ascSign"]; nb["ascRuler"] = natal["chartRuler"]["traditional"]
            if h:
                nb["matterRuler"] = RULER[signOf(natal["houses"]["cusps"][h - 1]["lon"])]
        nb["orb"] = NATAL_ORB
        nb["note"] = "Radical election (references/electional.md §3.2): natal reasons are tagged with their source and summed in natalScore; the score already includes them."
        out["natal"] = nb
    out["candidates"] = electionScan(from_, to, num(a, "step", 20), num(a, "lat"), lon, {"top": num(a, "top", 10), "benefitHouse": UNDEF if house is None else house, "purpose": UNDEF if purpose is None else purpose, "hours": UNDEF if hours is None else hours, "natal": UNDEF if natal is None else natal, "offsetAt": (lambda jd: zoneOffsetAt(jd, tz, lon)) if tz else UNDEF})
    out["note"] = "Scores are a screening aid (references/electional.md §2): check the top moments by hand - Moon impediments, the purpose significators (§8) and the asker's natal chart."
    return out


def _diurnal(a):
    # diurnal chart: the birth's clock time (UT time of day) on a given date, at the current location
    c = natalFrom(a)
    day = dateFlag(a, "on", "now")
    frac = c["input"]["jdUt"] + 0.5 - _m.floor(c["input"]["jdUt"] + 0.5)
    t = _m.floor(day + 0.5) - 0.5 + frac
    if a.get("sunrise"):
        ev = riseSet("sun", _m.floor(day + 0.5) - 0.5 - 0.3, _m.floor(day + 0.5) + 0.8, num(a, "at-lat", c["input"]["lat"]), num(a, "at-lon", c["input"]["lon"]))
        if not ev["rise"]:
            raise ValueError("no sunrise")
        t = ev["rise"][0]
    return {"mode": "sunrise" if a.get("sunrise") else "birth time-of-day", "moment": isoFromJd(t), "chart": computeChart(t, num(a, "at-lat", c["input"]["lat"]), num(a, "at-lon", c["input"]["lon"]), chartOptions(a))}


def _milestones(a):
    c = natalFrom(a)
    return {"natal": c["input"], "milestones": milestones(c, num(a, "from-age", 0), num(a, "to-age", 90))}


def _forecast(a):
    c = natalFrom(a)
    from_ = dateFlag(a, "from", "now")
    to = dateFlag(a, "to") if a.get("to") else from_ + 365.25
    if to - from_ > 3 * 366:
        raise ValueError("forecast window max 3 years")
    return forecast(c, from_, to)


def _ephemeris(a):
    from_ = dateFlag(a, "from", "now")
    to = dateFlag(a, "to") if a.get("to") else from_ + 30
    step = num(a, "step", 1)
    if (to - from_) / step > 5000:
        raise ValueError("too many rows (max 5000)")
    return ephemerisTable(from_, to, step, list_(a, "bodies", ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]), num(a, "dial", 0))


def _ingress(a):
    year = num(a, "year")
    sign = str_(a, "sign", "aries").lower()
    try:
        k = ["aries", "cancer", "libra", "capricorn"].index(sign)
    except ValueError:
        raise ValueError("--sign aries|cancer|libra|capricorn")
    t = nextReturn("sun", k * 90, julianDay(year, 1, 1) - 1)
    if t is None:
        raise ValueError("ingress not found")
    return {"ingress": sign, "moment": isoFromJd(t), "chart": computeChart(t, num(a, "lat"), num(a, "lon"), chartOptions(a))}


def _conjunctions(a):
    from_, to = dateFlag(a, "from"), dateFlag(a, "to")
    pairs = [x.split("-") for x in list_(a, "pairs", ["jupiter-saturn", "jupiter-uranus", "jupiter-neptune", "jupiter-pluto", "saturn-uranus", "saturn-neptune", "saturn-pluto", "uranus-neptune", "uranus-pluto", "neptune-pluto"])]
    return {"from": isoFromJd(from_), "to": isoFromJd(to), "events": planetPairEvents(from_, to, [(p[0], p[1] if len(p) > 1 else "undefined") for p in pairs], list_(a, "aspects", ["conjunction"]))}


def _decumbiture(a):
    lat, lon = num(a, "lat"), num(a, "lon")
    m = {"jdUt": dateFlag(a, "at", "now")} if _noMoment(a) else momentFrom(a, "", lon)
    c = computeChart(m["jdUt"], lat, lon, {"houseSystem": "R", "terms": "ptolemaic", "triplicity": "lilly", "set": "traditional", **chartOptions(a)})
    return {"chart": c, "criticalDays": criticalDays(c), "note": "Educational/historical technique only - never a substitute for medical care (references/medical.md §0)."}


_EVDATE = re.compile(r"^(\d+)-(\d+)-(\d+)\Z", re.ASCII)


def _rectify(a):
    lat, lon = num(a, "lat"), num(a, "lon")
    from_ = momentFrom({**a, "time": str_(a, "from-time", "00:00")}, "", lon)["jdUt"]
    to = momentFrom({**a, "time": str_(a, "to-time", "23:59")}, "", lon)["jdUt"]
    events = []
    for e in list_(a, "events", []):
        d, *lab = e.split(":")
        m = _EVDATE.match(d)
        if not m:
            raise ValueError("--events YYYY-MM-DD:label,...")
        events.append({"date": julianDay(js_number(m.group(1)), js_number(m.group(2)), js_number(m.group(3)), 12), "label": ":".join(lab) or d})
    if not events:
        raise ValueError('give --events "YYYY-MM-DD:marriage,YYYY-MM-DD:job"')
    res = rectify(lat, lon, from_, to, num(a, "step", 4), events, chartOptions(a))
    from ..astro.horary import _slice_end
    return {"window": [isoFromJd(from_), isoFromJd(to)], "events": [{"date": isoFromJd(e["date"])[:10], "label": e["label"]} for e in events], "top": res[:_slice_end(num(a, "top", 5))],
            "note": "Heuristic score: transits of Jupiter-Pluto to Asc/MC + solar-arc contacts of angles at each event. Confirm with the client; see references/consultation-ethics.md (rectification)."}


_PERIODS = {"day": 1, "week": 7, "month": 30.4375, "year": 365.25}


def _horoscope(a):
    # Sun-sign horoscope data (no birth data): the sign is treated as the 1st house ("solar houses").
    sign = str_(a, "sign").lower()
    if sign not in SIGN_LIST:
        raise ValueError("--sign aries..pisces")
    si = SIGN_LIST.index(sign)
    from_ = dateFlag(a, "from", "now")
    per = str_(a, "period", "day")
    if _has(a, "to"):
        to = dateFlag(a, "to")
    else:
        to = from_ + _PERIODS[per] if per in _PERIODS else _m.nan
    if not to or to != to:
        raise ValueError("--period day|week|month|year")

    def sh(lon): return ((signOf(lon) - si + 12) % 12) + 1
    pos = []
    for b in ("sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"):
        p = position(b, from_)
        pos.append({"body": b, "pos": describeLon(p["lon"])["pos"], "solarHouse": sh(p["lon"]), "retrograde": p["retrograde"]})
    events = []
    for x in ingresses(from_, to, ["sun", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]):
        lx = x["sign"].lower()
        events.append({"date": x["date"], "jdUt": x["jdUt"], "event": f"{x['body']} enters {x['sign']}{' (retrograde)' if x['retrograde'] else ''}", "solarHouse": ((SIGN_LIST.index(lx) - si + 12) % 12) + 1 if lx in SIGN_LIST else 0})
    for x in stations(from_, to, ["mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]):
        l = position(x["body"], x["jdUt"])["lon"]
        events.append({"date": x["date"], "jdUt": x["jdUt"], "event": f"{x['body']} {x['type']} at {x['pos']}", "solarHouse": sh(l)})
    for x in lunations(from_, to, True):
        e = x.get("eclipse")
        eclTxt = f" ({e['type']} {e['kind']} eclipse)" if e else ""
        events.append({"date": x["date"], "jdUt": x["jdUt"], "event": f"{x['type']} at {x['pos']}{eclTxt}", "solarHouse": sh(x["lon"])})
    for x in skyAspects(from_, to):
        events.append({"date": isoFromJd(x["jdUt"]), "jdUt": x["jdUt"], "event": f"{x['a']} {x['aspect']} {x['b']} ({describeLon(x['lonA'])['pos']} / {describeLon(x['lonB'])['pos']})", "solarHouse": sh(x["lonA"])})
    events.sort(key=lambda e: e["jdUt"])
    mi = ingresses(from_, to, ["moon"])
    moonIngress = [{"date": x["date"], "sign": x["sign"], "solarHouse": ((SIGN_LIST.index(x["sign"].lower()) - si + 12) % 12) + 1} for x in mi]
    # void-of-course Moon (traditional): from the Moon's last Ptolemaic aspect in a sign until it leaves the sign
    voc = None
    if to - from_ <= 32:
        voc = []
        for x in mi:
            v = moonVoid(x["jdUt"] - 0.001)
            la = v.get("lastAspect")
            la = None if _undef(la) else la
            voc.append({"start": la["date"] if la else None, "end": v["leavesSign"], "moonSign": v["moonSign"], "lastAspect": f"moon {la['aspect']} {la['body']}" if la else None})
    out = {"sign": SIGN_LIST[si], "from": isoFromJd(from_), "to": isoFromJd(to), "positions": pos, "moonIngresses": moonIngress}
    if voc is not None:
        out["voidOfCourse"] = voc
    else:
        out["vocNote"] = "void-of-course periods are listed for windows up to a month; use moon-void for a given moment"
    out["events"] = events
    out["note"] = "Solar-house horoscope: house N = Nth sign counted from the reader's Sun sign. Generic for everyone of that sign; a personal chart is far more specific."
    return out


def _qizheng(a):
    # 七政四餘 chart (../../qizheng-siyu/): frames, 羅計 naming, 命 rule and 限 version are options
    from ..astro.qizheng import qizheng, qizhengText

    def pick(k, d, ok):
        v = str_(a, k, d)
        if v not in ok:
            raise ValueError(f"--{k} {'|'.join(ok)}")
        return v
    lon = num(a, "lon"); lat = num(a, "lat", 0)
    o = {"frame": pick("frame", "classical", ["classical", "zheng", "tropical", "liangtian"]), "nodes": pick("nodes", "ming", ["ming", "qing"]), "node": pick("node", "mean", ["mean", "true"]),
         "hourBasis": pick("hour-basis", "apparent", ["apparent", "mean"]), "mingRule": pick("ming-rule", "mao", ["mao", "solstice"]),
         "mingPeriod": pick("ming-period", "continuous", ["continuous", "rows", "zhongqi", "fixed15"]), "mingSpan": pick("ming-span", "degree", ["degree", "palace"]),
         "kongwang": pick("kongwang", "jia", ["jia", "geng"]), "tianxiong": pick("tianxiong", "table", ["table", "verse"]), "wenchang": pick("wenchang", "verse", ["verse", "table"]),
         "xiaoxianChange": pick("xiaoxian-change", "birthday", ["birthday", "lichun"]), "lunarMonth": 0}
    if _has(a, "lunar-month"):
        m = num(a, "lunar-month")
        if not (float(m).is_integer() and 1 <= m <= 12):
            raise ValueError("--lunar-month must be 1..12")
        o["lunarMonth"] = int(m)
    year = None
    if _has(a, "year"):
        year = num(a, "year")
        if not (float(year).is_integer() and -3000 <= year <= 3000):
            raise ValueError("--year must be an integer year")
        year = int(year)
    m = momentFrom(a, "", lon)
    c = qizheng(m["jdUt"], lat, lon, o, year)
    if m.get("tzOffsetMinutes") is not None and m.get("tzOffsetMinutes") is not UNDEF:
        from ..jscompat import js_round
        c["input"]["tzOffsetMinutes"] = js_round(m["tzOffsetMinutes"])
    return qizhengText(c) if a.get("text") else c


def _vedicNewyear(a):
    # the moments of the year's mundane jyotish charts (annual-and-mundane.md §4)
    from ..astro.vedic import vedicNewYear
    y = num(a, "year")
    if not float(y).is_integer() or y < -3000 or y > 3000:
        raise ValueError("--year must be an integer year")
    ay = str_(a, "ayanamsa", "lahiri")
    if ay not in ("lahiri", "raman", "kp", "fagan-bradley", "true-chitra"):
        raise ValueError("--ayanamsa lahiri|raman|kp|fagan-bradley|true-chitra")
    return vedicNewYear(int(y), ay)


def _vedic(a):
    # Vedic (jyotish) chart, SJC core (.cache/vedic-spec.md): every author disagreement is an option
    from ..astro.vedic import vedic, vedicText, VARGAS_ALL, VARGAS_SOURCED

    def pick(k, d, ok):
        v = str_(a, k, d)
        if v not in ok:
            raise ValueError(f"--{k} {'|'.join(ok)}")
        return v
    lat = num(a, "lat"); lon = num(a, "lon")
    dasas = list_(a, "dasas", ["vimshottari", "narayana", "drig"])
    for d in dasas:
        if d not in ["vimshottari", "narayana", "drig"]:
            raise ValueError("--dasas vimshottari,narayana,drig")
    vargas = [js_number(x) for x in list_(a, "vargas", [str(x) for x in VARGAS_SOURCED])]
    for v in vargas:
        if v not in VARGAS_ALL:
            raise ValueError(f"--vargas: choose from {','.join(str(x) for x in VARGAS_ALL)}")
    vargas = [int(v) for v in vargas]
    frm = None; to = None
    if _has(a, "year"):
        y = num(a, "year")
        if not (float(y).is_integer() and -3000 <= y <= 3000):
            raise ValueError("--year must be an integer year")
        frm = julianDay(int(y), 1, 1); to = julianDay(int(y) + 1, 1, 1)
    elif _has(a, "from") or _has(a, "to"):
        frm = dateFlag(a, "from"); to = dateFlag(a, "to")
        if not (to > frm):
            raise ValueError("--to must be after --from")
    levels = 2 if frm is None else 3
    if _has(a, "levels"):
        levels = num(a, "levels")
        if not (float(levels).is_integer() and 1 <= levels <= 6):
            raise ValueError("--levels must be 1..6")
        levels = int(levels)
    if levels > 3 and frm is None:
        raise ValueError("--levels above 3 needs --year or --from/--to")
    lifespan = num(a, "lifespan", 120)
    if not (lifespan > 0 and lifespan <= 120):
        raise ValueError("--lifespan must be in (0, 120] years")
    o = {
        "ayanamsa": pick("ayanamsa", "lahiri", ["lahiri", "raman", "kp", "fagan-bradley", "true-chitra", "none"]), "node": pick("node", "mean", ["mean", "true"]),
        "houses": pick("houses", "whole", ["whole", "bhava"]), "karakas": int(pick("karakas", "8", ["8", "7"])), "seed": pick("seed", "moon", ["moon", "lagna", "sun", "utpanna"]),
        "yearLength": pick("year-length", "365.25", ["365.25", "365.2425", "360", "sun"]), "rasiYearLength": pick("rasi-year-length", "sun", ["sun", "365.25"]),
        "levels": levels, "dasas": dasas, "vargas": vargas, "rahuAspects": pick("rahu-aspects", "koch", ["koch", "pvr", "trines", "seventh"]), "ketuAspects": pick("ketu-aspects", "none", ["none", "trines"]),
        "nodeDignity": pick("node-dignity", "pvr", ["pvr", "trivedi", "web"]), "combustion": pick("combustion", "classical", ["classical", "koch", "pada", "deck"]),
        "argala": pick("argala", "koch", ["koch", "pvr"]), "mksMercury": int(pick("mks-mercury", "7", ["7", "4"])), "malika": pick("malika", "no-nodes", ["no-nodes", "nodes"]),
        "saKe": pick("sa-ke", "sign", ["sign", "degrees"]), "sunriseDef": pick("sunrise-def", "centre", ["centre", "limb", "refraction"]), "lifespan": lifespan,
        "at": dateFlag(a, "at") if _has(a, "at") else None, "from": frm, "to": to,
    }
    m = momentFrom(a, "", lon)
    c = vedic(m["jdUt"], lat, lon, o)
    if m.get("tzOffsetMinutes") is not None and m.get("tzOffsetMinutes") is not UNDEF:
        from ..jscompat import js_round
        c["input"]["tzOffsetMinutes"] = js_round(m["tzOffsetMinutes"])
    return vedicText(c) if a.get("text") else c


def _geo(a):
    from ..core.geo import geoSearch
    return {"query": str_(a, "q"), "results": geoSearch(str_(a, "q"), str_(a, "country") if a.get("country") else None, num(a, "limit", 5)), "attribution": "GeoNames (CC BY 4.0)"}


def _dump(a):
    # validation helper: positions for TT Julian days given as positional arguments
    jds = [js_number(x) for x in (a.get("_") or [])]
    res = []
    for jd in jds:
        o = {}
        for b in BODIES:
            p = position(b, jd, True)
            o[b] = [p["lon"], p["lat"], p["dist"], p["speed"]]
        res.append({"jd": jd, "out": o})
    return res


COMMANDS = {
    "chart": _chart, "wheel": _wheel, "positions": _positions, "transits": _transits, "sky": _sky, "eclipses": _eclipses,
    "return": _return, "progress": _progress, "solar-arc": _solar_arc, "directions": _directions, "profection": _profection,
    "firdaria": _firdaria, "zr": _zr, "decennials": _decennials, "timelords": _timelords, "synastry": _synastry,
    "composite": _composite, "davison": _davison, "acg": _acg, "relocate": _relocate, "horary": _horary, "moon-void": _moon_void,
    "hours": _hours, "elect": _elect, "diurnal": _diurnal, "milestones": _milestones, "forecast": _forecast,
    "midpoints": lambda a: midpointsReport(natalFrom(a), num(a, "orb", 1.5)), "ephemeris": _ephemeris, "ingress": _ingress,
    "conjunctions": _conjunctions, "decumbiture": _decumbiture, "rectify": _rectify, "horoscope": _horoscope, "geo": _geo, "qizheng": _qizheng, "vedic": _vedic, "vedic-newyear": _vedicNewyear, "dump": _dump,
}


def houseIn(lon, c):
    cusps = [x["lon"] for x in c["houses"]["cusps"]]
    for i in range(12):
        s, e = cusps[i], cusps[(i + 1) % 12]
        if norm360(lon - s) < norm360(e - s):
            return i + 1
    return 1


def summary(c):
    return {"utc": c["input"]["utc"], "lat": c["input"]["lat"], "lon": c["input"]["lon"], "asc": c["angles"]["asc"]["pos"], "sun": c["points"][0]["pos"], "moon": c["points"][1]["pos"], "timeKnown": c["input"]["options"]["timeKnown"]}


HELP = 'Western astrology engine (Python). Usage: python3 astro.py <command> [flags]  -> JSON (wheel: SVG)\n\nBirth/event moment (any command that needs a chart):\n  --date YYYY-MM-DD --time HH:MM[:SS] --tz <IANA zone | +HH:MM | UTC | LMT>   (local civil time)\n  --utc YYYY-MM-DDTHH:MM[:SS]      or   --jd <Julian Day UT>\n  --lat <deg, N+>  --lon <deg, E+ / W->   [--time-unknown]\nSecond person (synastry/composite/davison/transits --composite/wheel): same flags prefixed with b-\nChart options: --house P|K|R|C|A|O|E|W|M|T|X  --terms egyptian|ptolemaic  --triplicity dorothean|lilly|all\n  --node true|mean  --lilith mean|osc  --asteroids  --extra eris  --orbs modern|traditional  --minor\n  --no-reverse-fortune  --eros paulus|valens  --star-orb 1  --dodek 12|13 (dodekatemorion: Ptolemy x12, Valens x13)\nDates for ranges/targets: YYYY-MM-DD[THH:MM] (UTC), a JD, or now.   Add --compact for one-line JSON.\n\nQuick (no birth data):\n  horoscope --sign leo [--from DATE] [--period day|week|month|year | --to DATE]   sun-sign (solar houses) horoscope data\nPlaces:\n  geo --q "<city>" [--country CC|name] [--limit 5]     offline gazetteer -> lat, lon, IANA tz (GeoNames)\n\nNatal & chart-level:\n  chart            positions, houses, dignities, sect, aspects, patterns, shape, lots (+extended), stars,\n                   dispositors, temperament, phases, draconic, dodekatemoria, Sabian degrees, almuten, hour\n  positions [--at DATE|--utc ..] [--bodies a,b]      raw ephemeris for a moment\n  midpoints [--orb 1.5]                              midpoint pictures, 90-degree dial\n  relocate --at-lat --at-lon                         relocated chart\n  diurnal --on DATE [--at-lat --at-lon] [--sunrise]  diurnal chart (birth time-of-day on that date)\n  wheel [chart flags] [--out FILE.svg] [--size 720] [--theme light|dark] [--title "Name"]\n        [--transits DATE | b- flags [--b-title "Name"]] [--cross-aspects [--cross-orb 3]]\n                   SVG chart wheel (Asc at 9 o\'clock; 0 Aries with --time-unknown). Without --out the SVG goes\n                   to stdout; with --out it is written there and a JSON summary is printed. Outer ring: transits\n                   for DATE or a second chart (biwheel). Aspect lines: natal majors (all with --minor), or\n                   inner-outer aspects within --cross-orb degrees with --cross-aspects\nPrediction:\n  forecast --from DATE [--to DATE]   unified year-ahead timeline (transits, stations, eclipses, progressions,\n                                     solar arcs, solar return, profections, firdaria, ZR) with priority weights\n  transits --from --to [--bodies ..] [--aspects ..] [--orb 1] [--composite + b- flags]\n  milestones [--from-age 0 --to-age 90]              Saturn/Jupiter returns, Uranus/Neptune/Pluto squares,\n                                                     nodal & Chiron cycles, progressed lunar return/New Moon\n  progress --target DATE [--kind secondary|tertiary|minor] [--angles sa-ra|sa-long|naibod-ra|naibod-long|quotidian] [--orb 1]\n  solar-arc --target DATE [--key solar|naibod] [--converse] [--orb 1]   |  --from --to (exact hits)\n  directions [--key naibod|ptolemy] [--max-age 90] [--converse] [--mundane] [--significators asc,mc,sun,moon]\n  return --type solar|lunar|<planet> (--year Y | --after DATE) [--at-lat --at-lon] [--precess]\n  profection --target DATE   firdaria [--variant A|B]   decennials [--releaser sun]\n  zr [--lot spirit|fortune|eros..] [--target|--from --to] [--levels 2] [--year-days 360]\n  timelords --target DATE    (profection + firdaria + ZR snapshot)\nSky / mundane:\n  sky --from --to [--quarters] [--shadow-bodies mercury,venus,mars]   stations, retrograde shadows, ingresses, lunations\n  eclipses --from --to       (type, magnitude/gamma, Saros)        ephemeris --from --to [--step 1] [--dial 90]\n  ingress --year Y --sign aries|cancer|libra|capricorn --lat --lon  (ingress chart)\n  conjunctions --from --to [--pairs jupiter-saturn,...] [--aspects conjunction,opposition]\nRelationships:\n  synastry (inter-aspects, overlays, declinations, Vertex, tallies) | composite [--angles derived|midpoint] [--at-lat L] [--target DATE]\n  davison\nLocational:\n  acg [--place "lat,lon;lat,lon"] [--lines] [--parans] [--zodiaco] [--geodetic sepharial|johndro] [--local-space] [--bodies ..]\nHorary / electional / medical:\n  horary (moment = now unless given)    moon-void [--at DATE] [--modern]    hours --date DATE --lat --lon [--at DATE]\n  elect --from --to --lat --lon [--tz Z] [--purpose P] [--hours 08-20] [--step 20] [--top 10] [--for-house N]\n        [--natal --birth-date D --birth-time T --birth-tz Z --birth-lat L --birth-lon L]   radical election: adds\n        natal-contact reasons + natalScore (birth moment also as --birth-utc/--birth-jd; --birth-time-unknown, --birth-house)\n  decumbiture --utc .. --lat --lon      (chart + Lilly critical days; educational only)\nRectification:\n  rectify --date D --tz Z --lat --lon --from-time HH:MM --to-time HH:MM --events "YYYY-MM-DD:label,..." [--step 4]\n'
