# Natal / event chart assembly: everything an interpreter needs, as plain JSON.  Port of ts/src/astro/chart.ts.
import math as _m
from ..jscompat import UNDEF
from ..core.math import norm360, angDiff, separation, round, fmtLon
from ..core.ephem import position, lonAt, obliquity
from ..core.time import ttFromUt, deltaT, decimalYearFromJd, isoFromJd, gmst
from ..core.houses import houses as calcHouses, houseOf, wholeSignHouse
from ..core.rise import lst, riseSet
from ..core.stars import starPositions
from ..core.search import angleCrossings
from ..core.frames import eqToHorizon
from .constants import (
    SIGN_NAMES, signOf, elementOf, modalityOf, RULER, MODERN_RULER, CLASSICAL, MODERN_PLANETS, JOYS, CHALDEAN, DAY_RULERS, LUNAR_MANSIONS,
)
from .dignity import essential, solarPhase, sectInfo, receptionOf, antiscion, contraAntiscion, dignityPoints
from .aspects import aspectsAmong, declinationContacts, antisciaContacts, findPatterns, chartShape
from .lots import computeLots
from .extras import dodekatemorion, sabianDegree, sectLightTriplicity, draconic, temperament, extendedLots

DEFAULT_OPTIONS = {
    "houseSystem": "P", "terms": "egyptian", "triplicity": "dorothean", "reverseFortune": True, "erosVersion": "paulus",
    "set": "modern", "minor": False, "node": "true", "lilith": "mean", "asteroids": False, "extra": [], "timeKnown": True, "starOrb": 1, "dodek": 12,
}


def _undef(x): return x is None or x is UNDEF


def BODY_LIST(o):
    b = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "chiron"]
    b.append("meanNode" if o["node"] == "mean" else "trueNode")
    b.append("oscLilith" if o["lilith"] == "osc" else "meanLilith")
    if o["asteroids"]:
        b.extend(["ceres", "pallas", "juno", "vesta"])
    for e in o["extra"]:
        if e not in b:
            b.append(e)
    return b


def displayName(b): return "northNode" if b in ("trueNode", "meanNode") else "lilith" if b in ("meanLilith", "oscLilith") else b


def describeLon(lon):
    s = signOf(lon)
    return {"pos": fmtLon(lon), "sign": SIGN_NAMES[s], "degree": norm360(lon) - s * 30}


_DIST_BODIES = ("sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "chiron", "ceres", "pallas", "juno", "vesta", "eris")
_PHASES = ["New", "Crescent", "First Quarter", "Gibbous", "Full", "Disseminating", "Last Quarter", "Balsamic"]
_HOUSE_PTS = [0, 12, 4, 5, 9, 7, 2, 10, 3, 6, 11, 8, 1]  # index by house number


def _planetaryPhases(lons):
    from .more import planetaryPhases  # lazy: more.ts imports chart.ts (module cycle)
    return planetaryPhases(lons)


def computeChart(jdUt, lat, lonEast, opts=None):
    o = {**DEFAULT_OPTIONS, **(opts or {})}
    jdTt = ttFromUt(jdUt)
    eps = obliquity(jdTt)
    armc = lst(jdUt, lonEast)
    H = calcHouses(armc, lat, eps, o["houseSystem"])
    W = calcHouses(armc, lat, eps, "W")
    asc, mc = H["angles"]["asc"], H["angles"]["mc"]
    cuspsH = H["cusps"]

    raw = {}
    for b in BODY_LIST(o):
        raw[displayName(b)] = position(b, jdUt)
    sun = raw["sun"]
    # sect: Sun's true altitude
    sunHz = eqToHorizon(sun["ra"], sun["dec"], armc, lat)
    isDay = sunHz["alt"] > 0

    points = []
    lonOf = {}
    for name, p in raw.items():
        lonOf[name] = p["lon"]
        hz = eqToHorizon(p["ra"], p["dec"], armc, lat)
        pt = {"name": name, "lon": p["lon"], **describeLon(p["lon"]), "lat": p["lat"], "speed": p["speed"], "retrograde": p["retrograde"],
              "dec": p["dec"], "ra": p["ra"], "outOfBounds": abs(p["dec"]) > eps and name != "sun",
              "house": houseOf(p["lon"], cuspsH), "wholeSignHouse": wholeSignHouse(p["lon"], asc),
              "antiscion": antiscion(p["lon"]), "contraAntiscion": contraAntiscion(p["lon"])}
        if name in _DIST_BODIES:
            pt["dist"] = p["dist"]
        if p.get("approx"):
            pt["approx"] = True
        sb = sabianDegree(p["lon"])
        pt["sabian"] = f"{sb['sign']} {sb['degree']}"
        pt["dodekatemorion"] = fmtLon(dodekatemorion(p["lon"], o["dodek"]))
        if name in MODERN_PLANETS:
            pt["essential"] = essential(name, p["lon"], isDay, o)
            pt["solarPhase"] = solarPhase(name, p["lon"], sun["lon"])
            pt["sect"] = sectInfo(name, p["lon"], hz["alt"] > 0, isDay, sun["lon"])
            if JOYS.get(name):
                pt["joy"] = wholeSignHouse(p["lon"], asc) == JOYS[name]
            if name != "sun" and name != "moon" and abs(p["speed"]) < stationThreshold(name):
                pt["station"] = "stationary (turning direct soon or just turned retrograde)" if p["speed"] < 0 else "stationary"
        points.append(pt)
    sNode = norm360(lonOf["northNode"] + 180)
    nn = next(q for q in points if q["name"] == "northNode")
    points.append({"name": "southNode", "lon": sNode, **describeLon(sNode), "speed": nn["speed"], "retrograde": nn["retrograde"], "house": houseOf(sNode, cuspsH), "wholeSignHouse": wholeSignHouse(sNode, asc)})
    lonOf["southNode"] = sNode

    angleList = [["asc", asc], ["mc", mc], ["dsc", H["angles"]["dsc"]], ["ic", H["angles"]["ic"]], ["vertex", H["angles"]["vertex"]], ["eastPoint", H["angles"]["eastPoint"]]]
    anglesOut = {n: {"lon": l, **describeLon(l)} for n, l in angleList}

    # lots
    lordOf2 = lonOf.get(RULER[signOf(W["cusps"][1])], UNDEF)
    saturnBeams = separation(lonOf["saturn"], sun["lon"]) < 15
    lots = []
    for l in computeLots({**lonOf, "lordOf2": lordOf2}, asc, isDay, W["cusps"], o, saturnBeams):
        x = {**l, "lon": l["lon"], **describeLon(l["lon"]), "house": houseOf(l["lon"], cuspsH), "wholeSignHouse": wholeSignHouse(l["lon"], asc), "lord": RULER[signOf(l["lon"])]}
        lots.append(x)
    fortune = lots[0]["lon"]

    # aspects
    aspPts = [{"name": p["name"], "lon": p["lon"], "speed": 0 if _undef(p.get("speed", UNDEF)) else p["speed"], "dec": p.get("dec", UNDEF)}
              for p in points if p["name"] != "southNode" and p["name"] != "lilith"]
    if o["timeKnown"]:
        aspPts.append({"name": "asc", "lon": asc, "speed": 0, "isAngle": True})
        aspPts.append({"name": "mc", "lon": mc, "speed": 0, "isAngle": True})
    aspects = aspectsAmong(aspPts, o)
    planetPts = [p for p in aspPts if p["name"] in MODERN_PLANETS]
    patterns = findPatterns(aspects, planetPts, (lambda l: houseOf(l, cuspsH)) if o["timeKnown"] else None)
    shape = chartShape({p: lonOf[p] for p in MODERN_PLANETS})
    declinations = [{**x, "orb": round(x["orb"], 3)} for x in declinationContacts([p for p in aspPts if p.get("dec", UNDEF) is not UNDEF])]
    antiscia = [{**x, "orb": round(x["orb"], 3)} for x in antisciaContacts([p for p in aspPts if not p.get("isAngle")])]

    # dispositors & mutual receptions (traditional rulers)
    def dispositor(p): return RULER[signOf(lonOf[p])]
    chains = {}
    for p in CLASSICAL:
        chain = [p]; cur = p
        for _ in range(8):
            d = dispositor(cur)
            if d in chain:
                chain.append(d); break
            chain.append(d); cur = d
        chains[p] = chain
    finals = [p for p in CLASSICAL if dispositor(p) == p]
    mutual = []
    for i in range(len(CLASSICAL)):
        for j in range(i + 1, len(CLASSICAL)):
            a, b = CLASSICAL[i], CLASSICAL[j]
            ra, rb = receptionOf(lonOf[a], b, isDay, o), receptionOf(lonOf[b], a, isDay, o)
            for t in ("domicile", "exaltation"):
                if t in ra and t in rb:
                    mutual.append({"planets": [a, b], "type": t})
            if ("domicile" in ra and "exaltation" in rb) or ("exaltation" in ra and "domicile" in rb):
                mutual.append({"planets": [a, b], "type": "mixed (domicile/exaltation)"})

    # emphasis
    def count(f):
        c = {}
        for p in MODERN_PLANETS:
            k = f(signOf(lonOf[p]))
            c[k] = c.get(k, 0) + 1
        return c
    hemis = {"aboveHorizon": 0, "belowHorizon": 0, "east": 0, "west": 0}
    for p in MODERN_PLANETS:
        h = houseOf(lonOf[p], cuspsH)
        if h >= 7:
            hemis["aboveHorizon"] += 1
        else:
            hemis["belowHorizon"] += 1
        if h >= 10 or h <= 3:
            hemis["east"] += 1
        else:
            hemis["west"] += 1

    # Moon phase, mansion
    elong = norm360(lonOf["moon"] - sun["lon"])
    moonPhase = {"angle": round(elong, 3), "phase": _PHASES[_m.floor(elong / 45)], "waxing": elong < 180, "illumination": round((1 - _m.cos(elong * _m.pi / 180)) / 2, 3)}
    mansionIdx = _m.floor(lonOf["moon"] / (360 / 28))
    lunarMansion = {"number": mansionIdx + 1, "name": LUNAR_MANSIONS[mansionIdx]}

    # prenatal syzygy (last New or Full Moon before birth)
    def elongF(t): return lonAt("moon", t) - lonAt("sun", t)
    cache = o.get("cache", UNDEF)
    cache = None if _undef(cache) else cache
    sc = cache.get("syz") if cache is not None else None
    if sc and sc["from"] <= jdTt < sc["to"]:
        syzT = sc["t"]; isNew = sc["isNew"]
    else:
        lastNew = angleCrossings(elongF, 0, jdTt - 31, jdTt, 0.5)[-1]
        lastFull = angleCrossings(elongF, 180, jdTt - 31, jdTt, 0.5)[-1]
        syzT = max(lastNew, lastFull); isNew = syzT == lastNew
        if cache is not None:  # valid until the next New or Full Moon
            nxs = []
            for a in (0, 180):
                cr = angleCrossings(elongF, a, jdTt, jdTt + 16, 0.5)
                nxs.append(cr[0] if cr else _m.inf)
            cache["syz"] = {"from": jdTt, "to": min(nxs), "t": syzT, "isNew": isNew}
    syzLon = lonAt("sun", syzT) if isNew else lonAt("moon", syzT)
    prenatalSyzygy = {"type": "New Moon" if isNew else "Full Moon", "jdTt": round(syzT, 6), "date": isoFromJd(syzT - (ttFromUt(syzT) - syzT)), "lon": round(syzLon, 4), **describeLon(syzLon)}

    # planetary day & hour
    hour = planetaryHour(jdUt, lat, lonEast, cache)

    # almuten figuris (essential dignities over Sun, Moon, Asc, Fortune, syzygy + house + day/hour ruler points)
    alm = {}
    for pt in (sun["lon"], lonOf["moon"], asc, fortune, syzLon):
        for pl, v in dignityPoints(pt, isDay, o).items():
            alm[pl] = alm.get(pl, 0) + v
    almuten = {}
    for pl in CLASSICAL:
        almuten[pl] = alm.get(pl, 0) + _HOUSE_PTS[houseOf(lonOf[pl], cuspsH)] + (7 if hour and hour["dayRuler"] == pl else 0) + (6 if hour and hour["hourRuler"] == pl else 0)
    almutenWinner = sorted(almuten.items(), key=lambda kv: -kv[1])[0][0]

    # fixed stars conjunct planets/angles
    stars = starPositions(jdTt)
    starHits = []
    starTargets = [[p["name"], p["lon"]] for p in points if p["name"] in MODERN_PLANETS or p["name"] == "northNode"]
    if o["timeKnown"]:
        starTargets += [["asc", asc], ["mc", mc], ["dsc", H["angles"]["dsc"]], ["ic", H["angles"]["ic"]]]
    starTargets.append(["fortune", fortune])
    starOrb = o["starOrb"]
    for s in stars:
        sl = s["lon"]
        for n, l in starTargets:
            d = separation(sl, l)
            if d <= starOrb:
                starHits.append({"star": s["name"], "point": n, "orb": round(d, 3), "starLon": fmtLon(sl), "mag": s["mag"]})

    # extras
    house1 = [pl for pl in CLASSICAL if wholeSignHouse(lonOf[pl], asc) == 1]
    temper = temperament({**lonOf}, asc, house1)
    drac = draconic([*points, {"name": "asc", "lon": asc}, {"name": "mc", "lon": mc}], lonOf["northNode"])
    lotsExtended = extendedLots(lonOf, asc, W["cusps"], isDay, lots[0]["lon"], lots[1]["lon"])
    angSabian = {"asc": sabianDegree(asc), "mc": sabianDegree(mc)}

    # sect summary
    benefic = "jupiter" if isDay else "venus"
    malefic = "saturn" if isDay else "mars"
    ascRuler = RULER[signOf(asc)]

    return {
        "input": {"jdUt": jdUt, "utc": isoFromJd(jdUt), "lat": lat, "lon": lonEast, "options": o},
        "meta": {
            "jdTt": round(jdTt, 8), "deltaTsec": round(deltaT(decimalYearFromJd(jdUt)), 2), "obliquity": round(eps, 6), "armc": round(armc, 6),
            "gmst": round(gmst(jdUt), 6), "houseSystem": H["systemName"], "houseWarning": H.get("warning", UNDEF), "timeKnown": o["timeKnown"],
            "zodiac": "tropical", "coordinates": "geocentric apparent, true equinox of date",
        },
        "sect": {
            "isDay": isDay, "sunAltitude": round(sunHz["alt"], 3), "borderline": abs(sunHz["alt"]) < 1,
            "light": "sun" if isDay else "moon", "beneficOfSect": benefic, "maleficOfSect": malefic,
            "beneficContrary": "venus" if isDay else "jupiter", "maleficContrary": "mars" if isDay else "saturn",
        },
        "angles": anglesOut,
        "houses": {"system": H["systemName"], "cusps": [{"lon": c, **describeLon(c)} for c in cuspsH], "wholeSignCusps": [SIGN_NAMES[signOf(c)] for c in W["cusps"]]},
        "chartRuler": {"traditional": ascRuler, "modern": MODERN_RULER[signOf(asc)], "ascSign": SIGN_NAMES[signOf(asc)]},
        "points": points, "lots": lots, "aspects": aspects, "declinations": declinations, "antiscia": antiscia, "patterns": patterns, "shape": shape,
        "dispositors": {"chains": chains, "finalDispositors": finals, "mutualReceptions": mutual},
        "emphasis": {"elements": count(elementOf), "modalities": count(modalityOf), "hemispheres": hemis},
        "moonPhase": moonPhase, "lunarMansion": lunarMansion, "prenatalSyzygy": prenatalSyzygy, "planetaryHour": hour,
        "almutenFiguris": {"winner": almutenWinner, "scores": almuten, "note": "Ibn Ezra-style: 5/4/3/2/1 over Sun, Moon, Asc, Fortune, prenatal syzygy + house points + day(7)/hour(6) ruler"},
        "fixedStars": sorted(starHits, key=lambda h: h["orb"]),
        "sectLightTriplicity": sectLightTriplicity(isDay, sun["lon"], lonOf["moon"]),
        "temperament": temper,
        "planetaryPhases": _planetaryPhases(lonOf),
        "draconic": drac,
        "lotsExtended": lotsExtended,
        "angleSabian": {"asc": f"{angSabian['asc']['sign']} {angSabian['asc']['degree']}", "mc": f"{angSabian['mc']['sign']} {angSabian['mc']['degree']}"},
    }


_STATION_MEAN = {"mercury": 1.38, "venus": 1.2, "mars": 0.52, "jupiter": 0.083, "saturn": 0.033, "uranus": 0.012, "neptune": 0.006, "pluto": 0.004}


def stationThreshold(p):
    # a planet moving slower than ~5% of its mean speed is "stationary"
    return _STATION_MEAN.get(p, 0) * 0.05


def planetaryHour(jdUt, lat, lonEast, cache=None):
    """Planetary day and hour (unequal/temporal hours from sunrise). Null near the poles."""
    hc = cache.get("hour") if cache is not None else None
    if hc and hc["rise"] <= jdUt < hc["nextRise"]:
        rise, set_, nextRise = hc["rise"], hc["set"], hc["nextRise"]
    else:
        ev = riseSet("sun", jdUt - 1.2, jdUt + 1.2, lat, lonEast)
        before = [t for t in ev["rise"] if t <= jdUt]
        rise = before[-1] if before else None
        nextRise = next((t for t in ev["rise"] if t > jdUt), None)
        if rise is None or nextRise is None:
            return None
        r0, r1 = rise, nextRise
        set_ = next((t for t in ev["set"] if r0 < t < r1), None)
        if set_ is None:
            return None
        if cache is not None:
            cache["hour"] = {"rise": rise, "set": set_, "nextRise": nextRise}
    # weekday of the local date of the sunrise that began this planetary day
    localJd = rise + lonEast / 360
    weekday = _m.floor(localJd + 1.5) % 7  # 0 = Sunday
    dayRuler = DAY_RULERS[weekday]
    isDayHour = jdUt < set_
    idx = _m.floor((jdUt - rise) / ((set_ - rise) / 12)) if isDayHour else 12 + _m.floor((jdUt - set_) / ((nextRise - set_) / 12))
    hourRuler = CHALDEAN[(CHALDEAN.index(dayRuler) + idx) % 7]
    return {
        "dayRuler": dayRuler, "hourRuler": hourRuler, "hourNumber": idx + 1, "isDayHour": isDayHour,
        "sunrise": isoFromJd(rise), "sunset": isoFromJd(set_), "nextSunrise": isoFromJd(nextRise),
        "dayHourLengthMin": round((set_ - rise) / 12 * 1440, 2), "nightHourLengthMin": round((nextRise - set_) / 12 * 1440, 2),
    }
