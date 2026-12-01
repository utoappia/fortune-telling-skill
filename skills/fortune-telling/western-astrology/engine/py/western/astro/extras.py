# Chart extras: dodekatemoria, Sabian degree numbers, draconic positions, triplicity lords of the sect light,
# temperament (Avelar & Ribeiro's simplified Lilly method; references/medical.md §4), extended medieval lots.
# Port of ts/src/astro/extras.ts.
import math as _m
from ..core.math import norm360, separation, fmtLon
from .constants import SIGN_NAMES, signOf, RULER, TRIPLICITY_DOROTHEAN, MODERN_PLANETS


def dodekatemorion(lon, mult=12):
    s = signOf(lon)
    return norm360(s * 30 + (norm360(lon) - s * 30) * mult)


def sabianDegree(lon):
    """Sabian symbol number for a degree: the degree is rounded UP (0°01'-1°00' Aries = Aries 1)."""
    l = norm360(lon)
    s = signOf(l)
    d = _m.ceil(l - s * 30 - 1e-9)
    if d == 0:
        d = 1  # exactly 0°00'00" counts as degree 1
    return {"sign": SIGN_NAMES[s], "degree": d, "index": s * 30 + d}


def sectLightTriplicity(isDay, sunLon, moonLon):
    light = "sun" if isDay else "moon"
    s = signOf(sunLon if isDay else moonLon)
    d, n, p = TRIPLICITY_DOROTHEAN[s % 4]
    return {"light": light, "sign": SIGN_NAMES[s], "first": d if isDay else n, "second": n if isDay else d, "participating": p}


def draconic(points, northNode):
    out = []
    for p in points:
        if p["name"] in MODERN_PLANETS or p["name"] in ("asc", "mc", "northNode", "chiron"):
            l = norm360(p["lon"] - northNode)
            out.append({"name": p["name"], "lon": l, "pos": fmtLon(l)})
    return out


# ------------------------------------------------------------------ temperament
def SIGN_Q(s): return [["hot", "dry"], ["cold", "dry"], ["hot", "moist"], ["cold", "moist"]][s % 4]
def SEASON_Q(sunLon): return [["hot", "moist"], ["hot", "dry"], ["cold", "dry"], ["cold", "moist"]][_m.floor(signOf(sunLon) / 3)]
def PHASE_Q(elong): return [["hot", "moist"], ["hot", "dry"], ["cold", "dry"], ["cold", "moist"]][_m.floor(norm360(elong) / 90)]


# Lilly's natures (Venus cold & moist per Lilly/Frawley/Campion; Avelar has hot & moist).
NATURE = {"saturn": ["cold", "dry"], "jupiter": ["hot", "moist"], "mars": ["hot", "dry"], "sun": ["hot", "dry"], "venus": ["cold", "moist"], "mercury": ["cold", "dry"], "moon": ["cold", "moist"], "northNode": ["hot", "moist"], "southNode": ["cold", "dry"]}


def TEMPER(a, b): return ("choleric" if b == "dry" else "sanguine") if a == "hot" else "melancholic" if b == "dry" else "phlegmatic"


PTOL = [0, 60, 90, 120, 180]
def ORB(a, b): return 9 if a == "sun" or a == "moon" or b == "sun" or b == "moon" else 7


def temperament(p, asc, house1):
    q = {"hot": 0, "cold": 0, "moist": 0, "dry": 0}
    pairs = {"choleric": 0, "sanguine": 0, "melancholic": 0, "phlegmatic": 0}
    factors = []

    def add(label, ab):
        a, b = ab
        q[a] += 1; q[b] += 1; pairs[TEMPER(a, b)] += 1
        factors.append({"factor": label, "qualities": f"{a}+{b}"})
    elong = p["moon"] - p["sun"]

    def aspectsTo(target, exclude):
        for pl in ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]:
            if pl == exclude:
                continue
            sep = separation(p[pl], target)
            for a in PTOL:
                if abs(sep - a) <= ORB(pl, "moon" if exclude == "moon" else "x"):
                    label = f"{pl} {'conjunct' if a == 0 else 'aspects'} {'Moon' if exclude == 'moon' else 'Asc'}"
                    if a == 0 and exclude == "moon":
                        add(label + " (nature)", NATURE[pl])
                    elif pl == "sun":
                        add(label + " (season)", SEASON_Q(p["sun"]))
                    elif pl == "moon":
                        add(label + " (phase)", PHASE_Q(elong))
                    elif a == 0:
                        add(label + " (nature)", NATURE[pl])
                    else:
                        add(label + " (its sign)", SIGN_Q(signOf(p[pl])))
                    break
    add("Ascendant sign", SIGN_Q(signOf(asc)))
    add(f"Asc ruler {RULER[signOf(asc)]}'s sign", SIGN_Q(signOf(p[RULER[signOf(asc)]])))
    for pl in house1:
        if pl in NATURE:
            add(f"{pl} in the 1st (nature)", NATURE[pl])
    aspectsTo(asc, "asc")
    add("Moon phase", PHASE_Q(elong))
    add("Moon sign", SIGN_Q(signOf(p["moon"])))
    aspectsTo(p["moon"], "moon")
    add("Sun season", SEASON_Q(p["sun"]))
    hc = "balanced" if q["hot"] == q["cold"] else "hot" if q["hot"] > q["cold"] else "cold"
    md = "balanced" if q["moist"] == q["dry"] else "moist" if q["moist"] > q["dry"] else "dry"
    primary = f"mixed ({hc}/{md})" if hc == "balanced" or md == "balanced" else TEMPER(hc, md)
    ranked = sorted(pairs.items(), key=lambda kv: -kv[1])
    sub = next((t for t, _ in ranked if t != primary), None)
    from ..jscompat import UNDEF
    return {
        "totals": q, "primary": primary, "subTone": UNDEF if sub is None else sub, "pairCounts": pairs, "factors": factors,
        "note": "Avelar & Ribeiro's simplified Lilly method (references/medical.md §4). Lilly natures (Venus cold+moist). Whole chart takes precedence over the count.",
    }


# ------------------------------------------------------------------ extended (medieval) lots, references/lots.md §6
def extendedLots(p, asc, cusps, isDay, F, S):
    def L(a, b, from_=asc): return norm360(from_ + b - a)
    def rev(a, b): return L(a, b) if isDay else L(b, a)
    def lord(h): return p[RULER[signOf(cusps[h - 1])]]
    rows = [
        ["Faith / Religion", rev(p["moon"], p["mercury"]), "Asc + Mercury - Moon (reversed at night)", "B"],
        ["Kingdom / Authority", rev(p["mars"], p["moon"]), "Asc + Moon - Mars (reversed at night)", "B"],
        ["Journeys / Travel", L(lord(9), cusps[8]), "Asc + cusp 9 - lord of 9th", "B"],
        ["Enemies (private)", L(lord(12), cusps[11]), "Asc + cusp 12 - lord of 12th", "B"],
        ["Death (descriptive only)", L(p["moon"], cusps[7], p["saturn"]), "Saturn + cusp 8 - Moon", "A/B"],
        ["Inheritance", L(p["saturn"], p["moon"]), "Asc + Moon - Saturn", "C"],
        ["Hope", rev(p["jupiter"], p["mercury"]), "Asc + Mercury - Jupiter (reversed at night)", "C"],
        ["Commerce", L(S, F), "Asc + Fortune - Spirit", "C"],
        ["Sons (medieval)", L(p["moon"], p["jupiter"]), "Asc + Jupiter - Moon", "C"],
        ["Daughters (medieval)", L(p["moon"], p["venus"]), "Asc + Venus - Moon", "C"],
    ]
    return [{"name": name, "lon": lon, "pos": fmtLon(lon), "formula": formula, "confidence": confidence} for name, lon, formula, confidence in rows]
