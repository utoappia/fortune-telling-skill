# Additional techniques: milestones, year-ahead forecast (unified timeline), midpoints, ephemeris table,
# great conjunctions, decumbiture critical days, rectification, retrograde shadows, Saros numbers,
# planetary phases, synastry tallies.  Port of ts/src/astro/more.ts.
import math as _m
from ..jscompat import UNDEF, js_round, js_str
from ..core.math import norm360, norm180, separation, midpoint, round, fmtLon, angDiff
from ..core.ephem import lonAt, position, obliquity
from ..core.time import ttFromUt, utFromTt, isoFromJd
from ..core.search import angleCrossings, scalarCrossings
from ..core.houses import houseOf
from .constants import SIGN_NAMES, signOf, elementOf, ASPECTS, MODERN_PLANETS, RULER


def _chart():
    from . import chart  # lazy: chart.ts imports more.ts (module cycle)
    return chart


from .predict import _lonMemo  # noqa: E402  (lonAt memo; predict imports chart, not more)


def bodyId(n): return "trueNode" if n == "northNode" else "meanLilith" if n == "lilith" else n


def _find(c, name):
    for p in c["points"]:
        if p["name"] == name:
            return p
    return None


# ------------------------------------------------------------------ milestones (life-cycle transits)
MILESTONES = [
    ["jupiter", "jupiter", [0], "Jupiter return (~12 y)"],
    ["saturn", "saturn", [0], "Saturn return (~29.5 y)"],
    ["saturn", "saturn", [90, 180], "Saturn square/opposition to natal Saturn (~7/14/22 y)"],
    ["uranus", "uranus", [90, 180, 0], "Uranus square (~21), opposition (~42), return (~84)"],
    ["neptune", "neptune", [90], "Neptune square natal Neptune (~41)"],
    ["pluto", "pluto", [90], "Pluto square natal Pluto (age depends on generation)"],
    ["chiron", "chiron", [0, 180], "Chiron opposition (~varies) and return (~50)"],
    ["northNode", "northNode", [0, 180], "Nodal return (~18.6 y) and reversal (~9.3 y)"],
]


def milestones(c, fromAge, toAge):
    from .predict import transits, YEAR_TROPICAL
    birth = c["input"]["jdUt"]
    out = []
    L = _lonMemo()  # Saturn is sampled for two milestone rows on the same grid

    def lon(n): return _find(c, n)["lon"]
    for tb, nb, angs, label in MILESTONES:
        hits = transits([{"name": nb, "lon": lon(nb)}], birth + fromAge * YEAR_TROPICAL, birth + toAge * YEAR_TROPICAL, [tb], [a["name"] for a in ASPECTS if a["angle"] in angs], 1, L)
        # enter/leave: the 1° orb window around each exact pass
        for h in hits:
            e = {"date": h["date"], "age": round((h["jdUt"] - birth) / YEAR_TROPICAL, 2), "event": f"{tb} {h['aspect']} natal {nb} - {label}", "transitPos": h["transitPos"], "retrograde": h["retrograde"]}
            if h.get("enter"):
                e["enter"] = h["enter"]
            if h.get("leave"):
                e["leave"] = h["leave"]
            out.append(e)
    # progressed lunar return (~27.3 y) and progressed New Moons
    def pm(T): return lonAt("moon", ttFromUt(birth + (T - birth) / YEAR_TROPICAL))
    for t in angleCrossings(pm, lon("moon"), birth + fromAge * YEAR_TROPICAL, birth + toAge * YEAR_TROPICAL, 30):
        out.append({"date": isoFromJd(t), "age": round((t - birth) / YEAR_TROPICAL, 2), "event": "progressed Moon returns to natal Moon (progressed lunar return, ~27.3 y)", "transitPos": fmtLon(pm(t)), "retrograde": False})

    def ph(T):
        pj = ttFromUt(birth + (T - birth) / YEAR_TROPICAL)
        return lonAt("moon", pj) - lonAt("sun", pj)
    for a, nm in ((0, "progressed New Moon (new ~30-year lunation cycle)"), (180, "progressed Full Moon")):
        for t in angleCrossings(ph, a, birth + fromAge * YEAR_TROPICAL, birth + toAge * YEAR_TROPICAL, 30):
            out.append({"date": isoFromJd(t), "age": round((t - birth) / YEAR_TROPICAL, 2), "event": nm, "transitPos": fmtLon(pm(t)), "retrograde": False})
    # a body is trivially 'on' its own natal place right after birth: drop events in the first year
    return sorted([e for e in out if e["age"] >= 1], key=lambda e: e["age"])


# ------------------------------------------------------------------ progressed aspects (exact dates)
PROG_BODIES = ["sun", "moon", "mercury", "venus", "mars"]


def progressedHits(c, startUt, endUt, natal, aspectNames):
    from .predict import progressedAngles, YEAR_TROPICAL
    birth = c["input"]["jdUt"]
    defs = [a for a in ASPECTS if a["name"] in aspectNames]
    out = []
    L = _lonMemo()
    for b in PROG_BODIES:
        def g(T, b=b): return L(b, ttFromUt(birth + (T - birth) / YEAR_TROPICAL))
        step = 10 if b == "moon" else 30
        for n in natal:
            for d in defs:
                if n["name"] == b and d["angle"] == 0:
                    continue
                for tg in ([n["lon"] + d["angle"]] if d["angle"] == 0 or d["angle"] == 180 else [n["lon"] + d["angle"], n["lon"] - d["angle"]]):
                    for t in angleCrossings(g, norm360(tg), startUt, endUt, step):
                        out.append({"date": isoFromJd(t), "jdUt": t, "progressed": b, "aspect": d["name"], "natal": n["name"]})
    # progressed angles (solar arc in RA) to natal planets
    inp = c["input"]
    if inp["options"]["timeKnown"]:
        for ang in ("asc", "mc"):
            memo = {}

            def g(T, ang=ang, memo=memo):
                # progressedAngles is a pure function of T: memoised across the natal points / aspects that rescan it
                a = memo.get(T)
                if a is None:
                    y = (T - birth) / YEAR_TROPICAL
                    a = memo[T] = progressedAngles(birth, birth + y, inp["lat"], inp["lon"], "sa-ra", y, inp["options"]["houseSystem"])
                return a["asc"] if ang == "asc" else a["mc"]
            for n in natal:
                if n["name"] == "asc" or n["name"] == "mc":
                    continue
                for d in defs:
                    for tg in ([n["lon"] + d["angle"]] if d["angle"] == 0 or d["angle"] == 180 else [n["lon"] + d["angle"], n["lon"] - d["angle"]]):
                        for t in angleCrossings(g, norm360(tg), startUt, endUt, 20):
                            out.append({"date": isoFromJd(t), "jdUt": t, "progressed": ang, "aspect": d["name"], "natal": n["name"]})
    return sorted(out, key=lambda h: h["jdUt"])


def progressedMoonIngresses(c, startUt, endUt):
    """Progressed Moon sign ingresses and natal-house ingresses between dates."""
    from .predict import YEAR_TROPICAL
    birth = c["input"]["jdUt"]

    def g(T): return lonAt("moon", ttFromUt(birth + (T - birth) / YEAR_TROPICAL))
    out = []
    for k in range(12):
        for t in angleCrossings(g, k * 30, startUt, endUt, 10):
            out.append({"date": isoFromJd(t), "jdUt": t, "event": f"progressed Moon enters {SIGN_NAMES[k]}"})
    if c["input"]["options"]["timeKnown"]:
        for i, cu in enumerate(c["houses"]["cusps"]):
            for t in angleCrossings(g, cu["lon"], startUt, endUt, 10):
                out.append({"date": isoFromJd(t), "jdUt": t, "event": f"progressed Moon enters natal house {i + 1}"})
    return sorted(out, key=lambda h: h["jdUt"])


# ------------------------------------------------------------------ year-ahead forecast / unified timeline
def forecast(c, from_, to):
    from .predict import transits, stations, solarArcHits, nextReturn, YEAR_TROPICAL
    from .eclipses import lunations
    from .timelords import firdaria, zodiacalReleasing, profections
    inp = c["input"]
    natal = [{"name": p["name"], "lon": p["lon"]} for p in c["points"] if p["name"] in [*MODERN_PLANETS, "chiron", "northNode"]]
    if inp["options"]["timeKnown"]:
        natal.append({"name": "asc", "lon": c["angles"]["asc"]["lon"]})
        natal.append({"name": "mc", "lon": c["angles"]["mc"]["lon"]})
    ev = []

    def push(jd, category, weight, event, detail=UNDEF):
        ev.append({"date": isoFromJd(jd), "jdUt": round(jd, 5), "category": category, "weight": weight, "event": event, "detail": detail})
    MAJOR = ["conjunction", "opposition", "square", "trine", "sextile"]
    for h in transits(natal, from_, to, ["jupiter", "saturn", "uranus", "neptune", "pluto", "chiron", "northNode"], MAJOR, 1):
        slow = h["transiting"] in ("saturn", "uranus", "neptune", "pluto")
        personal = h["natal"] in ("sun", "moon", "asc", "mc", "mercury", "venus", "mars")
        push(h["jdUt"], "transit", (3 if slow else 2) + (1 if personal else 0) + (1 if h["aspect"] in ("conjunction", "opposition", "square") else 0),
             f"transiting {h['transiting']} {h['aspect']} natal {h['natal']}{' (retrograde pass)' if h['retrograde'] and h['transiting'] != 'northNode' else ''}",
             f"in orb (1°) {h['enter'][:10]} → {h['leave'][:10]}" if h.get("enter") and h.get("leave") else UNDEF)
    for s in stations(from_, to, ["mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]):
        lon = lonAt(s["body"], ttFromUt(s["jdUt"]))
        for n in natal:
            for a in (0, 90, 180):
                if abs(separation(lon, n["lon"]) - a) <= 1:
                    push(s["jdUt"], "station", 3, f"{s['body']} {s['type']} {'conjunct' if a == 0 else 'square' if a == 90 else 'opposite'} natal {n['name']}", s["pos"])
    for l in lunations(from_, to):
        e = l.get("eclipse")
        if not e:
            continue
        lon = l["lon"]
        hits = [n["name"] for n in natal if separation(lon, n["lon"]) <= 3 or abs(separation(lon, n["lon"]) - 180) <= 3]
        # weight: on a luminary or angle 5, on another natal point 4 (penumbral lunar: one less), otherwise 1 (background)
        ew = 5 if any(h in ("sun", "moon", "asc", "mc") for h in hits) else 4 if hits else 1
        push(l["jdUt"], "eclipse", ew - 1 if hits and e["type"] == "penumbral" else ew, f"{e['type']} {e['kind']} eclipse at {l['pos']}{' on natal ' + ', '.join(hits) if hits else ''}",
             f"natal house {js_str(houseOf(lon, [x['lon'] for x in c['houses']['cusps']]))}" if inp["options"]["timeKnown"] else UNDEF)
    for h in progressedHits(c, from_, to, natal, ["conjunction", "opposition", "square", "trine", "sextile"]):
        push(h["jdUt"], "progression", 2 if h["progressed"] == "moon" else 4, f"progressed {h['progressed']} {h['aspect']} natal {h['natal']}", "1° orb ≈ ±1 month around the exact date" if h["progressed"] == "moon" else "1° orb ≈ ±1 year around the exact date (a slow, background theme)")
    for h in progressedMoonIngresses(c, from_, to):
        push(h["jdUt"], "progression", 2, h["event"])
    for h in solarArcHits(natal, inp["jdUt"], from_, to, ["conjunction", "opposition", "square"]):
        push(h["jdUt"], "solar arc", 4 if h["directed"] in ("asc", "mc") or h["natal"] in ("asc", "mc", "sun", "moon") else 3, f"solar arc {h['directed']} {h['aspect']} natal {h['natal']}", "arc ≈ 1°/year: 1° orb ≈ ±1 year around the exact date")
    # solar return(s) in the window
    sunLon = c["points"][0]["lon"]
    t = from_
    while True:
        r = nextReturn("sun", sunLon, t)
        if r is None or r > to:
            break
        rc = _chart().computeChart(r, inp["lat"], inp["lon"], inp["options"])
        push(r, "solar return", 3, f"solar return (birthplace): Asc {rc['angles']['asc']['sign']}, SR Sun in SR house {js_str(rc['points'][0]['house'])}, SR Moon {rc['points'][1]['pos']}", "cast `return --type solar` for the full chart / relocated return")
        t = r + 300
    # time lords
    ps = {p["name"]: signOf(p["lon"]) for p in c["points"] if p["name"] in ("sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn")}
    age = _m.floor((from_ - inp["jdUt"]) / YEAR_TROPICAL)
    while inp["jdUt"] + age * YEAR_TROPICAL <= to:
        t = inp["jdUt"] + age * YEAR_TROPICAL
        pr = profections(c["angles"]["asc"]["lon"], inp["jdUt"], t + 1, ps)
        push(max(t, from_), "time lord", 3, f"profection year (age {js_str(pr['age'])}): {pr['sign']}, house {js_str(pr['profectedHouse'])}, lord of the year {pr['lordOfYear']}")
        age += 1
    fd = firdaria(inp["jdUt"], c["sect"]["isDay"], "A", YEAR_TROPICAL, 2)
    for p in fd["periods"]:
        subs = p.get("subs")
        for s in (subs if subs is not None else [{"lord": p["lord"], "start": p["start"]}]):
            jd = isoToJd(s["start"])
            if jd >= from_ and jd <= to:
                push(jd, "time lord", 2, f"firdaria sub-period begins: {p['lord']}/{s['lord']}")
    for li, nm in ((1, "Spirit"), (0, "Fortune")):
        zr = zodiacalReleasing(c["lots"][li]["lon"], c["lots"][0]["lon"], inp["jdUt"], {"yearDays": 360, "levels": 2, "fromUt": from_, "toUt": to})
        for p in zr:
            if p["startJd"] >= from_:
                push(p["startJd"], "time lord", 4, f"ZR from {nm}: L1 {p['sign']} ({p['lord']}){' - ' + p['peak'] if p.get('peak') else ''}")
            for q in p.get("children") or []:
                if q["startJd"] >= from_ and q["startJd"] <= to:
                    push(q["startJd"], "time lord", 3 if q.get("peak") or q.get("loosing") else 2, f"ZR from {nm}: L2 {q['sign']} ({q['lord']}){' - LOOSING OF THE BOND' if q.get('loosing') else ''}{' - ' + q['peak'] if q.get('peak') else ''}")
    ev.sort(key=lambda e: e["jdUt"])
    tl = timelordsAt(c, from_)
    return {"from": isoFromJd(from_), "to": isoFromJd(to), "atStart": tl, "events": ev, "note": "weight 1-5 = rough priority (slow/personal/hard contacts and time-lord peaks rank higher). Read references/transits.md §'how to prioritize'."}


def isoToJd(s):
    from .horary import isoToJd as f
    return f(s)


def timelordsAt(c, t):
    from .timelords import profections
    ps = {p["name"]: signOf(p["lon"]) for p in c["points"] if p["name"] in ("sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn")}
    pr = profections(c["angles"]["asc"]["lon"], c["input"]["jdUt"], t, ps)
    return {"profectionSign": pr["sign"], "profectedHouse": pr["profectedHouse"], "lordOfYear": pr["lordOfYear"]}


# ------------------------------------------------------------------ midpoints (Ebertin / Uranian)
_MP_ASP = ["conjunction", "semisquare", "square", "sesquiquadrate", "opposition", "sesquiquadrate", "square", "semisquare"]


def midpointsReport(c, orb=1.5):
    pts = [{"name": p["name"], "lon": p["lon"]} for p in c["points"] if p["name"] in [*MODERN_PLANETS, "northNode", "chiron"]]
    if c["input"]["options"]["timeKnown"]:
        pts.append({"name": "asc", "lon": c["angles"]["asc"]["lon"]})
        pts.append({"name": "mc", "lon": c["angles"]["mc"]["lon"]})
    mids = []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            l = midpoint(pts[i]["lon"], pts[j]["lon"])
            mids.append({"pair": f"{pts[i]['name']}/{pts[j]['name']}", "lon": l, "pos": fmtLon(l)})
    pictures = []
    for p in pts:
        for m in mids:
            if p["name"] in m["pair"].split("/"):
                continue
            d = _m.fmod(norm360(p["lon"] - m["lon"]), 45)
            off = min(d, 45 - d)
            k = js_round(norm360(p["lon"] - m["lon"]) / 45) % 8
            hard = k % 2 == 0
            lim = orb if hard else orb * 2 / 3
            if off <= lim:
                pictures.append({"point": p["name"], "midpoint": m["pair"], "aspect": _MP_ASP[int(k)], "orb": round(off, 3)})
    return {"orb": orb, "dial90": [{"name": p["name"], "dial": round(_m.fmod(norm360(p["lon"]), 90), 4)} for p in pts], "pictures": sorted(pictures, key=lambda x: x["orb"]), "midpoints": mids}


# ------------------------------------------------------------------ ephemeris table / graphic ephemeris data
def ephemerisTable(from_, to, step, bodies, dial):
    rows = []
    t = from_
    while t <= to + 1e-9:
        row = {"date": isoFromJd(t)}
        for b in bodies:
            p = position(bodyId(b), t)
            row[b] = round(_m.fmod(norm360(p["lon"]), dial), 4) if dial else round(p["lon"], 4)
            if p["retrograde"]:
                row[b + "R"] = True
        rows.append(row)
        t += step
    return {"from": isoFromJd(from_), "to": isoFromJd(to), "stepDays": step, "dial": dial or None, "rows": rows}


# ------------------------------------------------------------------ conjunctions between transiting planets (mundane)
def planetPairEvents(from_, to, pairs, aspectNames):
    from .predict import stepFor
    out = []
    defs = [a for a in ASPECTS if a["name"] in aspectNames]
    L = _lonMemo()
    for a, b in pairs:
        ia, ib = bodyId(a), bodyId(b)

        def g(t, ia=ia, ib=ib): return L(ia, t) - L(ib, t)
        step = min(stepFor(ia), stepFor(ib)) * 0.5
        for d in defs:
            for tg in ([d["angle"]] if d["angle"] == 0 or d["angle"] == 180 else [d["angle"], -d["angle"]]):
                for t in angleCrossings(g, tg, ttFromUt(from_), ttFromUt(to), step):
                    l = L(ia, t)
                    out.append({"date": isoFromJd(utFromTt(t)), "jdUt": round(utFromTt(t), 5), "pair": f"{a}-{b}", "aspect": d["name"], "pos": fmtLon(l), "sign": SIGN_NAMES[signOf(l)], "element": elementOf(signOf(l))})
    return sorted(out, key=lambda x: x["jdUt"])


def skyAspects(from_, to):
    """Exact major aspects between transiting planets (Sun..Pluto, no Moon), for sign horoscopes."""
    from .predict import stepFor
    B = ["sun", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]
    defs = [a for a in ASPECTS if a["name"] in ("conjunction", "opposition", "square", "trine", "sextile")]
    out = []
    L = _lonMemo()
    for i in range(len(B)):
        for j in range(i + 1, len(B)):
            a, b = B[i], B[j]

            def g(t, a=a, b=b): return L(a, t) - L(b, t)
            step = min(stepFor(a), stepFor(b)) * 0.5
            for d in defs:
                for tg in ([d["angle"]] if d["angle"] == 0 or d["angle"] == 180 else [d["angle"], -d["angle"]]):
                    for t in angleCrossings(g, tg, ttFromUt(from_), ttFromUt(to), step):
                        out.append({"jdUt": round(utFromTt(t), 6), "a": a, "b": b, "aspect": d["name"], "lonA": L(a, t), "lonB": L(b, t)})
    return out


# ------------------------------------------------------------------ decumbiture critical days (references/medical.md §7)
_CD_NAMES = {2: "half-crisis", 4: "crisis (first square)", 6: "half-crisis", 8: "full crisis (opposition)", 10: "half-crisis", 12: "crisis (second square)", 14: "half-crisis", 16: "end of first lunar cycle (re-evaluate; chronic if unresolved)"}
_CD_ANG = [0, 60, 90, 120, 180]
_CD_ASP = ["conjunction", "sextile", "square", "trine", "opposition"]


def criticalDays(c):
    m0 = _find(c, "moon")["lon"]
    t0 = ttFromUt(c["input"]["jdUt"])
    out = []
    start = t0
    for k in range(1, 17):
        target = norm360(m0 + k * 22.5)
        hits = angleCrossings(lambda t: lonAt("moon", t), target, start, start + 4, 0.1)
        if not hits:
            continue
        t = hits[0]; start = t + 0.05
        contacts = []
        for pl in ("sun", "mercury", "venus", "mars", "jupiter", "saturn"):
            sep = separation(lonAt(pl, t), target)
            for a in _CD_ANG:
                if abs(sep - a) <= 3:
                    contacts.append(f"{_CD_ASP[_CD_ANG.index(a)]} {pl} ({js_str(round(abs(sep - a), 2))}°)")
        out.append({"k": k, "distance": k * 22.5, "kind": _CD_NAMES.get(k, "indicative day"), "date": isoFromJd(utFromTt(t)), "moonPos": fmtLon(target), "contacts": contacts})
    return out


# ------------------------------------------------------------------ rectification (heuristic, transparent)
def rectify(lat, lon, startUt, endUt, stepMin, events, opts):
    from .predict import YEAR_TROPICAL
    computeChart = _chart().computeChart
    cands = []
    slow = ["jupiter", "saturn", "uranus", "neptune", "pluto"]
    # transiting positions at each event are independent of the birth time: cache them
    evPos = [{**e, "lons": {b: lonAt(b, ttFromUt(e["date"])) for b in slow}} for e in events]
    t = startUt
    while t <= endUt + 1e-9:
        c = computeChart(t, lat, lon, opts)
        asc, mc = c["angles"]["asc"]["lon"], c["angles"]["mc"]["lon"]
        hits = []
        score = 0
        natal = [p for p in c["points"] if p["name"] in MODERN_PLANETS]
        for e in evPos:
            for b in slow:
                for an, al in (("asc", asc), ("mc", mc)):
                    for a in (0, 90, 180):
                        orb = abs(separation(e["lons"][b], al) - a)
                        if orb <= 1.5:
                            w = (1 if b == "jupiter" else 2) * (1.5 - orb) / 1.5
                            score += w
                            hits.append(f"{e['label']}: transit {b} {'conj' if a == 0 else 'square' if a == 90 else 'opp'} {an} ({js_str(round(orb, 2))}°)")
            years = (e["date"] - t) / YEAR_TROPICAL
            if years <= 0:
                continue
            arc = norm360(lonAt("sun", ttFromUt(t + years)) - c["points"][0]["lon"])
            for an, al in (("asc", asc), ("mc", mc)):
                for p in natal:
                    for a in (0, 90, 180):
                        o1 = abs(separation(al + arc, p["lon"]) - a); o2 = abs(separation(p["lon"] + arc, al) - a)
                        if o1 <= 1:
                            score += 3 * (1 - o1)
                            hits.append(f"{e['label']}: SA {an} {'conj' if a == 0 else 'square' if a == 90 else 'opp'} natal {p['name']} ({js_str(round(o1, 2))}°)")
                        if o2 <= 1:
                            score += 3 * (1 - o2)
                            hits.append(f"{e['label']}: SA {p['name']} {'conj' if a == 0 else 'square' if a == 90 else 'opp'} natal {an} ({js_str(round(o2, 2))}°)")
        cands.append({"time": isoFromJd(t), "jdUt": round(t, 6), "asc": c["angles"]["asc"]["pos"], "mc": c["angles"]["mc"]["pos"], "score": round(score, 3), "hits": hits})
        t += stepMin / 1440
    return sorted(cands, key=lambda x: -x["score"])


# ------------------------------------------------------------------ retrograde shadows
def retrogradeShadows(from_, to, bodies):
    from .predict import stations, stepFor
    out = []
    for b in bodies:
        st = stations(from_ - 200, to + 200, [b])
        for i in range(len(st)):
            if st[i]["type"] != "station retrograde":
                continue
            sr = st[i]
            sd = next((x for x in st[i + 1:] if x["type"] == "station direct"), None)
            if sr["jdUt"] > to or (sd and sd["jdUt"] < from_):
                continue
            id_ = bodyId(b)
            Lr = lonAt(id_, ttFromUt(sr["jdUt"]))
            Ld = lonAt(id_, ttFromUt(sd["jdUt"])) if sd else _m.nan
            pre = post = None
            if sd:
                pc = angleCrossings(lambda t: lonAt(id_, t), Ld, ttFromUt(sr["jdUt"]) - 200, ttFromUt(sr["jdUt"]) - 0.5, stepFor(id_))
                pre = pc[-1] if pc else None
                qc = angleCrossings(lambda t: lonAt(id_, t), Lr, ttFromUt(sd["jdUt"]) + 0.5, ttFromUt(sd["jdUt"]) + 200, stepFor(id_))
                post = qc[0] if qc else None
            out.append({"body": b, "preShadowStart": isoFromJd(utFromTt(pre)) if pre else None, "stationRetrograde": sr["date"], "stationDirect": sd["date"] if sd else None,
                        "postShadowEnd": isoFromJd(utFromTt(post)) if post else None, "range": f"{fmtLon(Ld)} - {fmtLon(Lr)}" if sd else fmtLon(Lr)})
    return out


# ------------------------------------------------------------------ planetary phases (Rudhyar), synastry tallies
ORDER = ["moon", "mercury", "venus", "sun", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]  # fastest -> slowest (mean)
PH8 = ["new", "crescent", "first quarter", "gibbous", "full", "disseminating", "last quarter", "balsamic"]


def planetaryPhases(lons):
    out = []
    for i in range(len(ORDER)):
        for j in range(i + 1, len(ORDER)):
            fast, slow = ORDER[i], ORDER[j]
            if (fast == "mercury" or fast == "venus") and slow == "sun":
                continue  # inner planets never reach a full phase cycle with the Sun
            a = norm360(lons[fast] - lons[slow])
            out.append({"pair": f"{fast}-{slow}", "angle": round(a, 2), "phase": PH8[_m.floor(a / 45)], "waxing": a < 180})
    return out


PW = {"sun": 3, "moon": 3, "asc": 3, "venus": 2.5, "mars": 2.5, "dsc": 2.5, "mc": 2.5, "mercury": 2, "jupiter": 2, "saturn": 2, "vertex": 1.5, "northNode": 1.5, "uranus": 1.5, "neptune": 1.5, "pluto": 1.5, "chiron": 1.5, "lilith": 1, "fortune": 1}
AW = {"conjunction": 1, "opposition": 0.9, "square": 0.8, "trine": 0.7, "sextile": 0.5, "quincunx": 0.5, "semisquare": 0.3, "sesquiquadrate": 0.3}
PERSONAL = ["sun", "moon", "mercury", "venus", "mars", "asc", "dsc", "mc"]
OUTER = ["uranus", "neptune", "pluto"]


def synastryContact(inter, i, maxOrb):
    """Weight of one synastry contact and the tallies it feeds (references/synastry.md §12)."""
    x = inter[i]
    a, b = x["p1"][2:], x["p2"][2:]
    w = PW.get(a, 1) * PW.get(b, 1) * AW.get(x["type"], 0.2) * max(0, 1 - (x["orb"] / maxOrb(x["type"])) ** 1.5)
    if a in OUTER and b in OUTER:
        w *= 0.2
    # double aspect: same two planets aspecting both ways (A's Venus-B's Mars and A's Mars-B's Venus)
    if a != b and any(y["p1"][2:] == b and y["p2"][2:] == a for y in inter):
        w *= 1.5

    def has(s): return a in s or b in s
    def both(s): return a in s and b in s
    soft = x["type"] in ("trine", "sextile")
    hard = x["type"] in ("square", "quincunx")
    T = {"chemistry": 0, "ease": 0, "glue": 0, "friction": 0}
    if has(["venus", "mars", "pluto", "lilith", "uranus"]) and (a in PERSONAL or b in PERSONAL):
        T["chemistry"] += w
    if x["type"] == "opposition" and both(PERSONAL):
        T["chemistry"] += w * 0.5
    if soft and both(PERSONAL):
        T["ease"] += w
    if (x["type"] == "conjunction" and has(["neptune"])) or (has(["jupiter"]) and not hard):
        T["ease"] += w * 0.5
    if has(["saturn"]) and (a in PERSONAL or b in PERSONAL) and x["type"] in ("conjunction", "opposition", "square", "trine", "sextile"):
        T["glue"] += w
    if both(["sun", "moon"]) and a != b:
        T["glue"] += w
    if x["type"] == "conjunction" and ((a in ("sun", "moon") and b in ("asc", "dsc", "mc")) or (b in ("sun", "moon") and a in ("asc", "dsc", "mc"))):
        T["glue"] += w
    if hard and both(PERSONAL):
        T["friction"] += w
    if x["type"] in ("square", "opposition") and (((a in OUTER or a == "saturn") and b in ("moon", "venus")) or ((b in OUTER or b == "saturn") and a in ("moon", "venus"))):
        T["friction"] += w
    return {"w": w, "T": T}


def synastryTallies(inter, maxOrb):
    T = {"chemistry": 0, "ease": 0, "glue": 0, "friction": 0}
    for i in range(len(inter)):
        c = synastryContact(inter, i, maxOrb)["T"]
        T["chemistry"] += c["chemistry"]; T["ease"] += c["ease"]; T["glue"] += c["glue"]; T["friction"] += c["friction"]
    return {**{k: round(v, 1) for k, v in T.items()},
            "scale": "each tally is a sum of contact weights; one contact weighs up to ~13.5 (Sun/Moon/Asc conjunction, exact, mutual) and a typical meaningful contact 2-6. Compare the four tallies with each other, not with other couples.",
            "note": "Contact-density summary per references/synastry.md §12 - NOT a compatibility percentage. Read the profile (§12.3)."}


_u = {"angDiff": angDiff, "scalarCrossings": scalarCrossings, "norm180": norm180, "obliquity": obliquity, "RULER": RULER}
