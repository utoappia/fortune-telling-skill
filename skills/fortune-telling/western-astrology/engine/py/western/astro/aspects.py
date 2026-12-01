# Aspects, declination contacts, antiscia, aspect patterns, Jones chart shapes.  Port of ts/src/astro/aspects.ts.
import math as _m
from functools import cmp_to_key
from ..core.math import norm360, separation, angDiff
from ..jscompat import js_round, js_sign, js_str, UNDEF
from .constants import ASPECTS, LILLY_ORBS, signOf, elementOf, modalityOf, MODERN_PLANETS
from .dignity import antiscion, contraAntiscion


def LUMINARY(n): return n == "sun" or n == "moon"


def _orbScale(opt):
    v = opt.get("orbScale", UNDEF)
    return 1 if v is None or v is UNDEF else v


def allowedOrb(a, p1, p2, opt):
    if opt["set"] == "traditional":
        # sum of moieties (half-orbs); bodies without a Lilly orb get 3 deg moiety (nodes/angles conventional)
        def m(n): return LILLY_ORBS.get(n, 6) / 2
        return (m(p1) + m(p2)) * _orbScale(opt)
    return (a["orbLuminary"] if LUMINARY(p1) or LUMINARY(p2) else a["orb"]) * _orbScale(opt)


_TRAD = ("conjunction", "opposition", "square", "trine", "sextile")


def findAspect(a, b, opt):
    sep = separation(a["lon"], b["lon"])
    best = None
    trad = opt["set"] == "traditional"
    minor = opt.get("minor")
    for d in ASPECTS:
        if trad and d["name"] not in _TRAD:
            continue
        if not minor and not d["major"] and d["name"] != "quincunx":
            continue
        orb = abs(sep - d["angle"])
        if orb > allowedOrb(d, a["name"], b["name"], opt):
            continue
        if best is not None and orb >= best["orb"]:
            continue
        # applying: does |sep - angle| shrink as the bodies move? Angles are treated as stationary.
        dt = 0.01
        va = 0 if a.get("isAngle") else a["speed"]
        vb = 0 if b.get("isAngle") else b["speed"]
        sep2 = separation(a["lon"] + va * dt, b["lon"] + vb * dt)
        orb2 = abs(sep2 - d["angle"])
        rel = abs((orb - orb2) / dt)  # deg/day closing speed
        applying = None if abs(orb2 - orb) < 1e-9 else orb2 < orb
        signDist = (signOf(b["lon"]) - signOf(a["lon"]) + 12) % 12
        signSep = min(signDist, 12 - signDist) * 30
        best = {
            "p1": a["name"], "p2": b["name"], "type": d["name"], "angle": d["angle"], "orb": orb,
            "applying": applying,
            "partile": _m.floor(_m.fmod(norm360(a["lon"]), 30)) == _m.floor(_m.fmod(norm360(b["lon"]), 30)) and signSep == d["angle"],
            "outOfSign": d["angle"] % 30 == 0 and signSep != d["angle"],
        }
        if applying and rel > 1e-6:
            best["exactIn"] = orb / rel
    return best


def aspectsAmong(points, opt):
    out = []
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            if points[i].get("isAngle") and points[j].get("isAngle"):
                continue
            a = findAspect(points[i], points[j], opt)
            if a:
                out.append(a)
    return sorted(out, key=cmp_to_key(byOrb))


def q9(x): return js_round(x * 1e9)


def byOrb(x, y):
    d = q9(x["orb"]) - q9(y["orb"])
    if d:
        return d
    return -1 if x["p1"] < y["p1"] else 1 if x["p1"] > y["p1"] else -1 if x["p2"] < y["p2"] else 1 if x["p2"] > y["p2"] else 0


def aspectsBetween(A, B, opt, labelA="A", labelB="B"):
    out = []
    for a in A:
        for b in B:
            asp = findAspect(a, b, opt)
            if asp:
                x = dict(asp)
                x["p1"] = f"{labelA}.{a['name']}"
                x["p2"] = f"{labelB}.{b['name']}"
                out.append(x)
    return sorted(out, key=cmp_to_key(byOrb))


def _has_dec(p):
    v = p.get("dec", UNDEF)
    return v is not UNDEF


def declinationContacts(points, orb=1):
    """Parallels / contraparallels (orb 1 deg)."""
    out = []
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = points[i], points[j]
            if not _has_dec(a) or not _has_dec(b):
                continue
            if js_sign(a["dec"]) == js_sign(b["dec"]) and abs(a["dec"] - b["dec"]) <= orb:
                out.append({"p1": a["name"], "p2": b["name"], "type": "parallel", "orb": abs(a["dec"] - b["dec"])})
            elif js_sign(a["dec"]) != js_sign(b["dec"]) and abs(a["dec"] + b["dec"]) <= orb:
                out.append({"p1": a["name"], "p2": b["name"], "type": "contraparallel", "orb": abs(a["dec"] + b["dec"])})
    return out


def antisciaContacts(points):
    """Antiscion / contra-antiscion contacts (orb 1.5 deg, 2 with a luminary)."""
    out = []
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = points[i], points[j]
            orb = 2 if LUMINARY(a["name"]) or LUMINARY(b["name"]) else 1.5
            d1 = separation(antiscion(a["lon"]), b["lon"])
            d2 = separation(contraAntiscion(a["lon"]), b["lon"])
            if d1 <= orb:
                out.append({"p1": a["name"], "p2": b["name"], "type": "antiscion", "orb": d1})
            if d2 <= orb:
                out.append({"p1": a["name"], "p2": b["name"], "type": "contra-antiscion", "orb": d2})
    return out


# ------------------------------------------------------------------ patterns
def findPatterns(aspects, points, houseOf=None):
    # index aspects by (type, unordered pair): has() returns the first matching aspect, like Array.find
    idx = {}
    for x in aspects:
        k1 = (x["type"], x["p1"], x["p2"])
        if k1 not in idx:
            idx[k1] = x
        k2 = (x["type"], x["p2"], x["p1"])
        if k2 not in idx:
            idx[k2] = x

    def has(t, a, b):
        x1 = idx.get((t, a, b))
        return x1
    # NB: Array.find returns the first aspect in list order matching either orientation; with one aspect per pair and
    # type (aspectsAmong/aspectsBetween never repeat a pair) both orientations map to the same object.
    names = [p["name"] for p in points if not p.get("isAngle")]
    lonMap = {}
    for p in points:
        if p["name"] not in lonMap:
            lonMap[p["name"]] = p["lon"]

    def lonOf(n): return lonMap[n]
    out = []
    key = set()

    def push(p):
        k = p["type"] + ":" + ",".join(sorted(p["planets"]))
        if k not in key:
            key.add(k)
            out.append(p)

    def dis(*as_):
        return any(a is not None and a.get("outOfSign") for a in as_)
    N = len(names)
    for i in range(N):
        for j in range(i + 1, N):
            for k in range(j + 1, N):
                a, b, c = names[i], names[j], names[k]
                t1 = has("trine", a, b); t2 = has("trine", b, c); t3 = has("trine", a, c)
                if t1 and t2 and t3:
                    push({"type": "Grand Trine", "planets": [a, b, c], "element": elementOf(signOf(lonOf(a))), "dissociate": dis(t1, t2, t3)})
                for x, y, z in ((a, b, c), (a, c, b), (b, c, a)):
                    o = has("opposition", x, y); s1 = has("square", z, x); s2 = has("square", z, y)
                    if o and s1 and s2:
                        push({"type": "T-Square", "planets": [x, y, z], "apex": z, "emptyLeg": norm360(lonOf(z) + 180), "mode": modalityOf(signOf(lonOf(z))), "dissociate": dis(o, s1, s2)})
                    sx = has("sextile", x, y); q1 = has("quincunx", z, x); q2 = has("quincunx", z, y)
                    if sx and q1 and q2 and sx["orb"] <= 7 and q1["orb"] <= 3 and q2["orb"] <= 3:
                        push({"type": "Yod", "planets": [x, y, z], "apex": z, "dissociate": dis(sx, q1, q2)})
    # 4-planet patterns
    for i in range(N):
        for j in range(i + 1, N):
            for k in range(j + 1, N):
                for l in range(k + 1, N):
                    q = [names[i], names[j], names[k], names[l]]
                    perms = ((q[0], q[1], q[2], q[3]), (q[0], q[2], q[1], q[3]), (q[0], q[3], q[1], q[2]))
                    for a, c, b, d in perms:
                        # a-c and b-d oppositions
                        o1 = has("opposition", a, c); o2 = has("opposition", b, d)
                        if not o1 or not o2:
                            continue
                        sq = [has("square", a, b), has("square", b, c), has("square", c, d), has("square", d, a)]
                        if all(sq):
                            push({"type": "Grand Cross", "planets": q, "mode": modalityOf(signOf(lonOf(a))), "dissociate": dis(o1, o2, *sq)})
                        tr1 = has("trine", a, b); sx1 = has("sextile", b, c); tr2 = has("trine", c, d); sx2 = has("sextile", d, a)
                        tr1b = has("trine", a, d); sx1b = has("sextile", d, c); tr2b = has("trine", c, b); sx2b = has("sextile", b, a)
                        if (tr1 and sx1 and tr2 and sx2) or (tr1b and sx1b and tr2b and sx2b):
                            push({"type": "Mystic Rectangle", "planets": q, "dissociate": False})
    # Kite = Grand Trine + planet opposite one corner, sextile the other two
    for gt in [p for p in out if p["type"] == "Grand Trine"]:
        for x in names:
            if x in gt["planets"]:
                continue
            for c in gt["planets"]:
                others = [p for p in gt["planets"] if p != c]
                if has("opposition", x, c) and all(has("sextile", x, o) for o in others):
                    push({"type": "Kite", "planets": [*gt["planets"], x], "apex": x, "dissociate": gt["dissociate"]})
    # Stelliums: 4+ planets (Sun..Pluto) in one sign / one house (Cunningham); 3 reported as "cluster"
    classical = [p for p in points if p["name"] in MODERN_PLANETS]
    bySign = {}
    for p in classical:
        s = signOf(p["lon"])
        bySign[s] = [*bySign.get(s, []), p["name"]]
    for s, ps in bySign.items():
        if len(ps) >= 4:
            push({"type": "Stellium (sign)", "planets": ps, "element": elementOf(s), "mode": modalityOf(s), "dissociate": False})
    if houseOf:
        byHouse = {}
        for p in classical:
            h = houseOf(p["lon"])
            byHouse[h] = [*byHouse.get(h, []), p["name"]]
        for h, ps in byHouse.items():
            if len(ps) >= 4:
                push({"type": f"Stellium (house {js_str(h)})", "planets": ps, "dissociate": False})
    # a Grand Cross contains T-squares; a Kite contains a Grand Trine: report the larger only
    crosses = [p for p in out if p["type"] == "Grand Cross"]
    kites = [p for p in out if p["type"] == "Kite"]

    def keep(p):
        if p["type"] == "T-Square" and any(all(x in c["planets"] for x in p["planets"]) for c in crosses):
            return False
        if p["type"] == "Grand Trine" and any(all(x in c["planets"] for x in p["planets"]) for c in kites):
            return False
        return True
    return [p for p in out if keep(p)]


def chartShape(lons):
    """Marc Edmund Jones chart shape from the ten planets (heuristic thresholds per references/aspects.md §6)."""
    ps = sorted([{"p": p, "l": norm360(lons[p])} for p in MODERN_PLANETS if lons.get(p, UNDEF) is not UNDEF], key=lambda x: x["l"])
    n = len(ps)
    gaps = [{"after": x["p"], "before": ps[(i + 1) % n]["p"], "size": norm360(ps[(i + 1) % n]["l"] - x["l"]) or (360 if n == 1 else 0)} for i, x in enumerate(ps)]
    sorted_ = sorted(gaps, key=lambda g: -g["size"])
    G1 = sorted_[0]
    span = 360 - G1["size"]
    leading = G1["before"]  # first planet met in zodiacal order after the empty arc
    if span <= 120:
        return {"shape": "Bundle", "leadingPlanet": leading, "largestGap": G1["size"], "note": "all planets within a trine"}
    if span <= 180:
        return {"shape": "Bowl", "leadingPlanet": leading, "largestGap": G1["size"], "note": "all planets within half the zodiac"}
    # Bucket: remove one planet; remaining span <= 180 and the removed planet lies in their empty arc
    for h in ps:
        rest = [x for x in ps if x is not h]
        rg = sorted([{"start": x["l"], "size": norm360(rest[(i + 1) % len(rest)]["l"] - x["l"])} for i, x in enumerate(rest)], key=lambda g: -g["size"])[0]
        if 360 - rg["size"] <= 180 and norm360(h["l"] - rg["start"]) < rg["size"]:
            return {"shape": "Bucket", "handle": h["p"], "largestGap": G1["size"], "note": f"handle {h['p']}"}
    G2 = sorted_[1]

    def mid(g): return norm360(lons[g["after"]] + g["size"] / 2)
    if G1["size"] >= 60 and G2["size"] >= 60 and abs(separation(mid(G1), mid(G2)) - 180) <= 30 and (G1["size"] >= 90 or G2["size"] >= 90):
        return {"shape": "Seesaw", "largestGap": G1["size"], "note": "two opposed groups"}
    if G1["size"] >= 120:
        return {"shape": "Locomotive", "leadingPlanet": leading, "largestGap": G1["size"], "note": "empty trine"}
    occupied = len(set(signOf(x["l"]) for x in ps))
    if G1["size"] < 60 and occupied >= 7:
        return {"shape": "Splash", "largestGap": G1["size"], "note": "evenly spread"}
    return {"shape": "Splay", "largestGap": G1["size"], "note": "irregular clusters (residual type)"}


_unused = angDiff
