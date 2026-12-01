# Horary helpers: void-of-course Moon, applying aspects with time to perfection, considerations; election scan.
# Port of ts/src/astro/horary.ts.
import math as _m
import re
from ..jscompat import UNDEF, js_str, to_fixed
from .predict import stations
from .eclipses import lunations
from ..core.math import norm360, norm180, separation, round
from ..core.ephem import lonAt, position
from ..core.time import ttFromUt, utFromTt, isoFromJd, _days_from_civil
from ..core.search import angleCrossings, nextCrossing
from .constants import signOf, SIGN_NAMES, ASPECTS, RULER
from .chart import computeChart

PTOLEMAIC = [a for a in ASPECTS if a["name"] in ("conjunction", "sextile", "square", "trine", "opposition")]


def moonVoid(jdUt, modern=False):
    """Moon's next perfected Ptolemaic aspect before leaving its sign. modern=True includes Uranus/Neptune/Pluto."""
    tt = ttFromUt(jdUt)
    moonLon = lonAt("moon", tt)
    nextSign = (signOf(moonLon) + 1) % 12
    tExit = nextCrossing(lambda t: lonAt("moon", t), nextSign * 30, tt, 0.25, 3)
    bodies = ["sun", "mercury", "venus", "mars", "jupiter", "saturn", *(["uranus", "neptune", "pluto"] if modern else [])]
    events = []
    lastEvents = []
    se = angleCrossings(lambda t: lonAt("moon", t), signOf(moonLon) * 30, tt - 3, tt, 0.25)
    signEntry = se[-1] if se else tt - 2.5
    # every aspect search walks the same time grid: memoize longitudes so each body is computed once per grid point
    memo = {}

    def L(b, t):
        m = memo.get(b)
        if m is None:
            m = memo[b] = {}
        v = m.get(t)
        if v is None:
            v = m[t] = lonAt(b, t)
        return v
    for b in bodies:
        for a in PTOLEMAIC:
            for s in ([1] if a["angle"] == 0 or a["angle"] == 180 else [1, -1]):
                def g(t, b=b): return L("moon", t) - L(b, t)
                for t in angleCrossings(g, s * a["angle"], tt, tExit, 0.1):
                    events.append({"body": b, "aspect": a["name"], "jdTt": t})
                for t in angleCrossings(g, s * a["angle"], signEntry, tt, 0.1):
                    lastEvents.append({"body": b, "aspect": a["name"], "jdTt": t})
    events.sort(key=lambda x: x["jdTt"])
    lastEvents.sort(key=lambda x: -x["jdTt"])

    def fmt(e): return {"body": e["body"], "aspect": e["aspect"], "date": isoFromJd(utFromTt(e["jdTt"]))} if e else UNDEF
    return {
        "voidOfCourse": len(events) == 0, "moonSign": SIGN_NAMES[signOf(moonLon)],
        "leavesSign": isoFromJd(utFromTt(tExit)), "nextAspect": fmt(events[0] if events else None), "lastAspect": fmt(lastEvents[0] if lastEvents else None),
        "definition": "modern (incl. outer planets)" if modern else "traditional (Sun-Saturn), no Ptolemaic aspect perfected before sign change",
    }


def applyingAspects(jdUt):
    """All applying Ptolemaic aspects between the seven planets with degrees and days to perfection (within their sign)."""
    tt = ttFromUt(jdUt)
    P = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]
    pos = {b: position(b, tt, True) for b in P}  # position() is pure: one call per body instead of one per pair
    out = []
    for i in range(len(P)):
        for j in range(len(P)):
            if i == j:
                continue
            a, b = P[i], P[j]
            pa, pb = pos[a], pos[b]
            if abs(pa["speed"]) <= abs(pb["speed"]):
                continue  # a = the faster (applying) planet
            v = pa["speed"] - pb["speed"]
            if abs(v) < 1e-6:
                continue
            for asp in PTOLEMAIC:
                for s in ([1] if asp["angle"] == 0 or asp["angle"] == 180 else [1, -1]):
                    # estimate time to perfection from current speeds, then refine in a window around it
                    est = norm180(s * asp["angle"] - (pa["lon"] - pb["lon"])) / v
                    if not (est > 0 and est < 40):
                        continue

                    def g(t, a=a, b=b): return lonAt(a, t) - lonAt(b, t)
                    w = max(1, est * 0.5)
                    hits = angleCrossings(g, s * asp["angle"], tt + max(0, est - w), tt + est + w, 0.1 if a == "moon" else 0.5)
                    if not hits:
                        continue
                    t = hits[0]
                    la = lonAt(a, t)
                    deg = separation(la, pa["lon"])
                    if deg > 30:
                        continue  # only within the next ~sign of travel
                    before = signOf(la) == signOf(pa["lon"]) and signOf(lonAt(b, t)) == signOf(pb["lon"])
                    out.append({"faster": a, "slower": b, "aspect": asp["name"], "degreesToPerfect": round(deg, 3), "daysToPerfect": round(t - tt, 3), "perfectsBeforeSignChange": before, "date": isoFromJd(utFromTt(t))})
    seen = set()
    res = []
    for x in sorted(out, key=lambda x: x["daysToPerfect"]):
        k = "-".join(sorted([x["faster"], x["slower"]])) + x["aspect"]
        if k in seen:
            continue
        seen.add(k)
        res.append(x)
    return res


def horary(jdUt, lat, lon, opts):
    chart = computeChart(jdUt, lat, lon, {"houseSystem": "R", "terms": "ptolemaic", "triplicity": "lilly", "set": "traditional", **opts})
    ascDeg = chart["angles"]["asc"]["degree"]
    moon = next(p for p in chart["points"] if p["name"] == "moon")
    sat = next(p for p in chart["points"] if p["name"] == "saturn")
    considerations = []
    if ascDeg < 3:
        considerations.append(f"Ascendant early ({to_fixed(ascDeg, 2)}° < 3°): Lilly - too early to judge / matter not yet ripe")
    if ascDeg > 27:
        considerations.append(f"Ascendant late ({to_fixed(ascDeg, 2)}° > 27°): Lilly - too late / already decided")
    voc = moonVoid(jdUt)
    if voc["voidOfCourse"]:
        considerations.append("Moon void of course (traditional definition): 'nothing will come of the matter' unless strong testimony otherwise")
    viaComb = norm360(moon["lon"] - 195) < 30
    if viaComb:
        considerations.append("Moon in the via combusta (15° Libra - 15° Scorpio)")
    if moon["degree"] >= 29:
        considerations.append("Moon in the last degree of a sign")
    if sat["house"] == 1 or sat["house"] == 7:
        considerations.append(f"Saturn in the {'1st' if sat['house'] == 1 else '7th'} house (Lilly: the astrologer's judgment may err / matter afflicted)")
    if chart["angles"]["asc"] and sat["house"] == 10:
        considerations.append("Saturn in the 10th (Lilly: discredit to the astrologer)")
    # one planet ruling several house cusps signifies all those matters (Lilly: use co-significators / the Moon)
    byRuler = {}
    for i, c in enumerate(chart["houses"]["cusps"]):
        byRuler.setdefault(RULER[signOf(c["lon"])], []).append(i + 1)
    sharedRulers = [{"planet": planet, "houses": houses} for planet, houses in byRuler.items() if len(houses) > 1]
    for sr in sharedRulers:
        if sr["houses"][0] == 1:
            considerations.append(f"The Ascendant ruler {sr['planet']} also rules house {', '.join(js_str(h) for h in sr['houses'][1:])}: querent and quesited share a significator - use the Moon and other co-significators (horary.md)")
    # stations soon: a significator about to turn changes the course of the matter
    upcomingStations = [{"date": x["date"], "body": x["body"], "type": x["type"], "pos": x["pos"], "daysAway": round(x["jdUt"] - jdUt, 1)} for x in stations(jdUt, jdUt + 60, ["mercury", "venus", "mars", "jupiter", "saturn"])]
    return {
        "chart": chart, "considerations": considerations, "moonVoid": voc, "applyingAspects": applyingAspects(jdUt),
        "rulers": {f"house{i + 1}": RULER[signOf(c["lon"])] for i, c in enumerate(chart["houses"]["cusps"])},
        "sharedRulers": sharedRulers, "upcomingStations": upcomingStations,
        "note": "Defaults: Regiomontanus houses, Ptolemaic terms, Lilly triplicities, Lilly orbs. See references/horary.md.",
    }


# Purposes (references/electional.md §8): the house of the matter and its natural significator.
ELECT_PURPOSES = {
    "marriage": [7, "venus"], "relationship": [7, "venus"], "business": [10, "sun"], "launch": [10, "sun"], "contract": [7, "mercury"], "travel": [9, "mercury"],
    "legal": [7, "jupiter"], "property": [4, "moon"], "move": [4, "moon"], "job": [10, "sun"], "money": [2, "jupiter"], "study": [9, "mercury"], "creative": [5, "venus"],
}
HARMONIOUS = ["conjunction", "trine", "sextile"]
BENEFICS = ["jupiter", "venus"]
MALEFICS = ["mars", "saturn"]

# Election-to-natal contacts (references/electional.md §3.2): orb for every election/natal contact, in degrees.
NATAL_ORB = 3
ASPECT_ANGLES = [["conjunction", 0], ["sextile", 60], ["square", 90], ["trine", 120], ["opposition", 180]]


def aspectOf(a, b):
    d = separation(a, b)
    for n, x in ASPECT_ANGLES:
        if abs(d - x) <= NATAL_ORB:
            return n
    return None


def _find(c, name):
    for p in c["points"]:
        if p["name"] == name:
            return p
    return None


def phaseAngle(x): return norm360(_find(x, "moon")["lon"] - _find(x, "sun")["lon"])


def _get(d, k):
    v = d.get(k, UNDEF) if d is not None else UNDEF
    return None if v is UNDEF else v


def natalLayer(c, n, house, voc, plus):
    """Radical (personalised) election: extra reasons from the election chart c against the nativity n (electional.md §3.2)."""
    def E(x): return _find(c, x)
    def N(x): return _find(n, x)
    tk = n["input"]["options"]["timeKnown"]
    natAscRuler = n["chartRuler"]["traditional"] if tk else None
    natHouseRuler = RULER[signOf(n["houses"]["cusps"][house - 1]["lon"])] if tk and house else None
    # natal override: a malefic ruling the native's Ascendant or the matter is not a malefic for him (Robson EA p.15, p.22)
    exempt = [m for m in MALEFICS if m == natAscRuler or m == natHouseRuler]
    na = None if voc["voidOfCourse"] else _get(voc, "nextAspect")
    eAng = [["Asc", c["angles"]["asc"]["lon"]], ["MC", c["angles"]["mc"]["lon"]]]
    if tk:
        # rising sign: the natal Ascendant, or a fortunate natal 10th/11th sign (Robson EA p.15; 10th-house matters p.28-29)
        def afflicted(s): return any(m not in exempt and signOf(N(m)["lon"]) == s for m in MALEFICS)

        def fortunate(s):
            e = _get(N(RULER[s]), "essential")
            return not afflicted(s) and not (e and (e["detriment"] or e["fall"]))
        rising = signOf(c["angles"]["asc"]["lon"]); s1 = signOf(n["angles"]["asc"]["lon"]); s10 = signOf(n["houses"]["cusps"][9]["lon"]); s11 = signOf(n["houses"]["cusps"][10]["lon"])
        if rising == s1:
            if not afflicted(s1):
                plus(2, f"natal Ascendant sign ({SIGN_NAMES[s1]}) rising [Robson EA p.15]")
        elif rising == s10:
            if fortunate(s10):
                plus(2 if house == 10 else 1, f"natal 10th-house sign ({SIGN_NAMES[s10]}) rising{' for a 10th-house matter' if house == 10 else ''} [Robson EA p.15, p.28-29]")
        elif rising == s11:
            if fortunate(s11):
                plus(1, f"natal 11th-house sign ({SIGN_NAMES[s11]}) rising [Robson EA p.15]")
        # the natal Ascendant ruler: angular/succedent and oriental, not cadent or occidental with the Moon (Robson EA p.15)
        r = E(natAscRuler)
        if r["house"] in (3, 6, 9, 12):
            plus(-1, f"natal Asc ruler {r['name']} cadent in the election (house {js_str(r['house'])}) [Robson EA p.15]")
        else:
            plus(1, f"natal Asc ruler {r['name']} {'angular' if r['house'] in (1, 4, 7, 10) else 'succedent'} in the election (house {js_str(r['house'])}) [Robson EA p.15]")
        rsp = _get(r, "solarPhase")
        if r["name"] != "sun" and r["name"] != "moon" and rsp:
            if rsp["oriental"]:
                plus(1, f"natal Asc ruler {r['name']} oriental of the Sun [Robson EA p.15]")
            elif signOf(r["lon"]) == signOf(E("moon")["lon"]):
                plus(-1, f"natal Asc ruler {r['name']} occidental of the Sun and with the Moon [Robson EA p.15]")
        # election Asc ruler and Moon linked to the natal Asc ruler (Robson EA p.29, p.95; Moon p.33, p.63)
        ea = c["chartRuler"]["traditional"]
        if ea != natAscRuler:
            asp = aspectOf(E(ea)["lon"], r["lon"])
            if asp == "sextile" or asp == "trine":
                plus(1, f"election Asc ruler {ea} {asp} the natal Asc ruler {r['name']} [Robson EA p.29, p.95]")
        if na and na["body"] == natAscRuler and na["aspect"] in HARMONIOUS:
            plus(1, f"Moon next applies to the natal Asc ruler {natAscRuler} ({na['aspect']}) [Robson EA p.33, p.63]")
        # the natal ruler of the house of the matter (Robson EA p.14-15; Hampar EA p.9)
        if natHouseRuler:
            h = E(natHouseRuler)
            hsp = _get(h, "solarPhase")
            sp = hsp["status"] if hsp and hsp["status"] in ("combust", "under the beams") else None
            if na and na["body"] == natHouseRuler and na["aspect"] in HARMONIOUS:
                plus(1, f"Moon next applies to the natal house-{js_str(house)} ruler {natHouseRuler} ({na['aspect']}) [Hampar EA p.9]")
            he = _get(h, "essential")
            if h.get("retrograde") or sp:
                plus(-1, f"natal house-{js_str(house)} ruler {natHouseRuler} {'retrograde' if h.get('retrograde') else sp} in the election [Robson EA p.14-15]")
            elif (he and he["score"] > 0) or h["house"] in (1, 4, 7, 10):
                plus(1, f"natal house-{js_str(house)} ruler {natHouseRuler} {'dignified' if he and he['score'] > 0 else 'angular'} in the election [Robson EA p.14-15]")
        # natal override: give back the malefic penalties of the base scan for an exempt malefic
        for m in exempt:
            p = E(m)
            v = 0
            if p["house"] == 1 or p["house"] == 10 or p["house"] == 7:
                v += 3
            if p["house"] == 4:
                v += 1
            for al in (c["angles"]["asc"]["lon"], c["angles"]["mc"]["lon"], c["angles"]["dsc"]["lon"], c["angles"]["ic"]["lon"]):
                if separation(p["lon"], al) <= 3:
                    v += 2
            if na and na["body"] == m and na["aspect"] in ("conjunction", "square", "opposition"):
                v += 2
            if v:
                plus(v, f"{m} rules the natal {'Ascendant' if m == natAscRuler else f'house {js_str(house)}'}: its malefic penalties do not count for the native [Robson EA p.15, p.22]")
    # election malefics on the natal angles and lights (Robson EA p.14; Dorotheus CA IV.4; Saturn-Sun Hampar EA p.16-17)
    targets = ([["Asc", n["angles"]["asc"]["lon"]], ["MC", n["angles"]["mc"]["lon"]], ["Moon", N("moon")["lon"]]] if tk else []) + [["Sun", N("sun")["lon"]]]
    for m in MALEFICS:
        if m in exempt:
            continue
        for tn, tl in targets:
            asp = aspectOf(E(m)["lon"], tl)
            if not asp or asp == "sextile" or asp == "trine":
                continue
            tag = ("[Hampar EA p.16-17; Dorotheus CA IV.4]" if m == "saturn" else "[Dorotheus CA IV.4]") if tn == "Sun" else "[Robson EA p.14; Dorotheus CA IV.4]" if tn == "Moon" else "[Robson EA p.14]"
            plus(-1 if asp == "square" else -2, f"election {m} {asp} natal {tn} {tag}")
    # the election Moon against unfortunate natal planets and her own natal place (Robson EA p.33-34; Dorotheus CA IV.4)
    em = E("moon")["lon"]
    for m in MALEFICS:
        if m in exempt:
            continue
        asp = aspectOf(em, N(m)["lon"])
        if asp == "conjunction" or asp == "square" or asp == "opposition":
            plus(-1, f"election Moon {asp} natal {m} [Robson EA p.33-34; Dorotheus CA IV.4]")
    if tk and aspectOf(em, N("moon")["lon"]) == "opposition":
        plus(-1, "election Moon opposition natal Moon [Dorotheus CA IV.4]")
    # lights and benefics trine/sextile the natal Sun, Venus, Jupiter (Campion PA ch.19: Dee's coronation election)
    hits = []
    for b in ("sun", "moon", "venus", "jupiter"):
        for t in ("sun", "venus", "jupiter"):
            asp = aspectOf(E(b)["lon"], N(t)["lon"])
            if asp == "sextile" or asp == "trine":
                hits.append(f"{b} {asp} natal {t}")
    if hits:
        plus(min(3, len(hits)), f"election {', '.join(hits[:3])}{f' (+{len(hits) - 3} more)' if len(hits) > 3 else ''} [Campion PA ch.19]")
    if tk:
        # election angles on natal lights/benefics/Asc ruler, election benefics on natal angles (Robson EA p.119, p.144; Hampar EA p.80)
        nt = [["Sun", N("sun")["lon"]], ["Moon", N("moon")["lon"]], ["Venus", N("venus")["lon"]], ["Jupiter", N("jupiter")["lon"]]]
        if natAscRuler not in ("sun", "moon", "venus", "jupiter"):
            nt.append([f"Asc ruler {natAscRuler}", N(natAscRuler)["lon"]])
        on = []
        for an, al in eAng:
            for tn, tl in nt:
                if separation(al, tl) <= NATAL_ORB:
                    on.append(f"election {an} on natal {tn}")
        for b in BENEFICS:
            for an, al in (["Asc", n["angles"]["asc"]["lon"]], ["MC", n["angles"]["mc"]["lon"]]):
                if separation(E(b)["lon"], al) <= NATAL_ORB:
                    on.append(f"election {b} on natal {an}")
        if on:
            plus(min(2, len(on)), f"{', '.join(on[:3])}{f' (+{len(on) - 3} more)' if len(on) > 3 else ''} [Robson EA p.119, p.144; Hampar EA p.80]")
        for m in MALEFICS:
            if m not in exempt:
                for an, al in eAng:
                    if separation(al, N(m)["lon"]) <= NATAL_ORB:
                        plus(-1, f"election {an} on natal {m} [Robson EA p.14, p.34]")
        # the Moon as far from the Sun as at birth ("it is said", Robson EA p.34)
        if abs(norm180(phaseAngle(c) - phaseAngle(n))) <= NATAL_ORB:
            plus(1, "Moon-Sun phase angle as at birth [Robson EA p.34]")


def _slice_end(x):
    if x != x:
        return 0
    if x in (_m.inf, -_m.inf):
        return None if x > 0 else 0
    return int(x)


def electionScan(startUt, endUt, stepMin, lat, lon, opts):
    """Election scan: score moments in a window with transparent reasons (references/electional.md)."""
    rows = []
    purpose = _get(opts, "purpose")
    pur = ELECT_PURPOSES[purpose] if purpose else None
    bh = _get(opts, "benefitHouse")
    house = bh if bh is not None else (pur[0] if pur else None)
    sig = pur[1] if pur else None
    offsetAt = _get(opts, "offsetAt")
    hoursOpt = _get(opts, "hours")
    natal = _get(opts, "natal")
    # eclipses within 7 days of a moment weaken it (§7)
    ecl = [{"jd": x["jdUt"], "label": f"{x['eclipse']['type']} {x['eclipse']['kind']} eclipse {x['date'][:10]}"} for x in lunations(startUt - 7, endUt + 7) if x.get("eclipse")]
    # Moon's next aspect / void of course: one result stays valid until that aspect perfects or the Moon leaves the sign
    voc = None
    vocUntil = -_m.inf
    cache = {}  # the prenatal syzygy and the sunrise bracket change slowly: reuse them between steps
    t = startUt
    while t <= endUt:
        off = offsetAt(t) if offsetAt else 0
        if hoursOpt:
            h = _m.fmod(_m.fmod(t + off / 1440 + 0.5, 1) + 1, 1) * 24
            h0, h1 = hoursOpt
            if not ((h >= h0 and h < h1) if h0 <= h1 else (h >= h0 or h < h1)):
                t += stepMin / 1440
                continue
        c = computeChart(t, lat, lon, {"houseSystem": "R", "cache": cache})
        pmap = {}
        for p in c["points"]:
            if p["name"] not in pmap:
                pmap[p["name"]] = p

        def P(n): return pmap.get(n)
        moon = P("moon"); reasons = []; sc = [0]

        def plus(n, r):
            sc[0] += n
            reasons.append(r if n == 0 else ("+" if n > 0 else "") + js_str(n) + " " + r)
        if c["moonPhase"]["waxing"]:
            plus(2, "Moon waxing")
        else:
            plus(-1, "Moon waning")
        msp = _get(moon, "solarPhase")
        if msp and msp["status"] != "free":
            plus(-4, f"Moon {msp['status']}")
        if norm360(moon["lon"] - 195) < 30:
            plus(-2, "Moon in via combusta")
        me = _get(moon, "essential")
        if me and (me["domicile"] or me["exaltation"]):
            plus(2, "Moon dignified")
        if me and (me["detriment"] or me["fall"]):
            plus(-2, "Moon debilitated")
        ascRuler = P(c["chartRuler"]["traditional"])
        if ascRuler.get("retrograde"):
            plus(-2, f"Asc ruler {ascRuler['name']} retrograde")
        asp_ = _get(ascRuler, "solarPhase")
        if asp_ and asp_["status"] in ("combust", "under the beams"):
            plus(-3, f"Asc ruler {ascRuler['name']} {asp_['status']}")
        ae = _get(ascRuler, "essential")
        if ae and ae["score"] >= 4:
            plus(2, f"Asc ruler {ascRuler['name']} essentially strong ({js_str(ae['score'])})")
        if ascRuler.get("house") in (1, 4, 7, 10):
            plus(1, "Asc ruler angular")
        for m in MALEFICS:
            h = P(m)["house"]
            if h == 1 or h == 10 or h == 7:
                plus(-3, f"{m} in house {js_str(h)}")
            if h == 4:
                plus(-1, f"{m} in house 4")
        # a malefic within 3° of an angle (either side of the cusp) is worse than one merely in an angular house (§6.1)
        for m in MALEFICS:
            for an, al in (["Asc", c["angles"]["asc"]["lon"]], ["MC", c["angles"]["mc"]["lon"]], ["Dsc", c["angles"]["dsc"]["lon"]], ["IC", c["angles"]["ic"]["lon"]]):
                if separation(P(m)["lon"], al) <= 3:
                    plus(-2, f"{m} within 3° of the {an}")
        for b in BENEFICS:
            h = P(b)["house"]
            if h in (1, 10, 7, 4):
                plus(2, f"{b} angular (house {js_str(h)})")
            if h in (11, 5):
                plus(1, f"{b} in good house {js_str(h)}")
        if P("mercury").get("retrograde"):
            plus(-1, "Mercury retrograde (contracts, communication)")
        hr = None
        if house:
            hr = P(RULER[signOf(c["houses"]["cusps"][house - 1]["lon"])])
            he = _get(hr, "essential")
            if he and he["score"] > 0:
                plus(1, f"ruler of house {js_str(house)} ({hr['name']}) dignified")
            if pur:
                if hr.get("retrograde"):
                    plus(-2, f"ruler of house {js_str(house)} ({hr['name']}) retrograde")
                hsp = _get(hr, "solarPhase")
                if hsp and hsp["status"] in ("combust", "under the beams"):
                    plus(-2, f"ruler of house {js_str(house)} ({hr['name']}) {hsp['status']}")
                if hr.get("house") in (1, 4, 7, 10):
                    plus(1, f"ruler of house {js_str(house)} ({hr['name']}) angular")
        if sig and sig != "moon":
            g = P(sig)
            if g.get("retrograde"):
                plus(-2, f"significator {sig} retrograde")
            gsp = _get(g, "solarPhase")
            if gsp and gsp["status"] in ("combust", "under the beams"):
                plus(-2, f"significator {sig} {gsp['status']}")
            ge = _get(g, "essential")
            if ge and (ge["domicile"] or ge["exaltation"]):
                plus(1, f"significator {sig} dignified")
            if ge and (ge["detriment"] or ge["fall"]):
                plus(-1, f"significator {sig} debilitated")
        for e in ecl:
            if abs(e["jd"] - t) <= 7:
                plus(-2, f"within 7 days of the {e['label']}")
        ph = c["planetaryHour"]
        if ph:
            if sig and ph["hourRuler"] == sig:
                plus(1, f"hour of {sig} (purpose significator)")
            elif ph["hourRuler"] in BENEFICS:
                plus(1, f"hour of {ph['hourRuler']}")
            elif ph["hourRuler"] in MALEFICS:
                plus(-1, f"hour of {ph['hourRuler']}")
        # the Moon's next application (§4.5) and void of course (§5)
        if not (voc and t < vocUntil):
            voc = moonVoid(t)
            vocUntil = isoToJd(voc["leavesSign"] if voc["voidOfCourse"] else voc["nextAspect"]["date"])
        if voc["voidOfCourse"]:
            plus(-5, "Moon void of course")
            moonNext = "void of course"
        else:
            na = voc["nextAspect"]
            moonNext = f"{na['aspect']} {na['body']} ({na['date'][:16].replace('T', ' ', 1)} UT)"
            if na["body"] in BENEFICS and na["aspect"] in HARMONIOUS:
                plus(2, f"Moon next applies to {na['body']} ({na['aspect']})")
            elif na["body"] in MALEFICS and na["aspect"] in ("conjunction", "square", "opposition"):
                plus(-2, f"Moon next applies to {na['body']} ({na['aspect']})")
            if hr and na["body"] == hr["name"] and na["aspect"] in HARMONIOUS:
                plus(2, f"Moon next applies to the house-{js_str(house)} ruler (perfection)")
        ns = [0]
        if natal:
            def nplus(v, r):
                ns[0] += v
                plus(v, r)
            natalLayer(c, natal, house, voc, nplus)
        row = {"date": c["input"]["utc"], "jdUt": round(t, 6)}
        if offsetAt:
            row["local"] = isoFromJd(t + off / 1440)[:16].replace("T", " ", 1)
        row["score"] = sc[0]
        if natal:
            row["natalScore"] = ns[0]
        row["reasons"] = reasons
        row["moonNext"] = moonNext
        rows.append(row)
        t += stepMin / 1440
    return sorted(rows, key=lambda r: -r["score"])[:_slice_end(opts["top"])]


_ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})Z\Z", re.ASCII)


def isoToJd(s):
    """Date.parse(s) / 86400000 + 2440587.5 for the ISO strings isoFromJd produces (NaN otherwise, like Date.parse)."""
    m = _ISO.match(s)
    if not m:
        return _m.nan
    y, mo, d, h, mi, se = (int(g) for g in m.groups())
    if not (1 <= mo <= 12 and 1 <= d <= 31 and h <= 24 and mi <= 59 and se <= 59) or (h == 24 and (mi or se)):
        return _m.nan
    ms = (_days_from_civil(y, mo, d) * 86400 + h * 3600 + mi * 60 + se) * 1000
    return ms / 86400000 + 2440587.5


_u = {"position": position}
