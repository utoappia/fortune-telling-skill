# Essential dignity, sect, solar phase, reception.  Port of ts/src/astro/dignity.ts.
from ..core.math import norm360, angDiff, separation
from .constants import (
    signOf, RULER, MODERN_RULER, EXALTATION, TRIPLICITY_DOROTHEAN, TRIPLICITY_LILLY, termLord, faceLord,
    detrimentSigns, fallSign, CLASSICAL,
)


def triplicityLords(sign, isDay, scheme):
    """Triplicity lords of a sign for a chart sect, according to the chosen scheme."""
    el = sign % 4
    if scheme == "lilly":
        d, n = TRIPLICITY_LILLY[el]
        return [d if isDay else n]
    d, n, p = TRIPLICITY_DOROTHEAN[el]
    if scheme == "all":
        return [d, n, p]
    return [d, n, p] if isDay else [n, d, p]  # ordered by sect; scoring uses the first (sect ruler) only


def dignityPoints(lon, isDay, opt):
    """Points each planet gets at a degree (5/4/3/2/1) - used for almutens."""
    s = signOf(lon)
    pts = {}

    def add(p, n):
        pts[p] = pts.get(p, 0) + n
    add(RULER[s], 5)
    if s in EXALTATION:
        add(EXALTATION[s][0], 4)
    tl = triplicityLords(s, isDay, opt["triplicity"])
    if opt["triplicity"] == "all":
        for p in tl:
            add(p, 3)
    else:
        add(tl[0], 3)
    add(termLord(lon, opt["terms"]), 2)
    add(faceLord(lon), 1)
    return pts


def essential(planet, lon, isDay, opt):
    s = signOf(lon)
    tl = triplicityLords(s, isDay, opt["triplicity"])
    r = {
        "domicile": RULER[s], "modernDomicile": MODERN_RULER[s], "exaltation": EXALTATION[s][0] if s in EXALTATION else None,
        "triplicity": tl, "term": termLord(lon, opt["terms"]), "face": faceLord(lon),
    }
    e = {
        "domicile": r["domicile"] == planet, "exaltation": r["exaltation"] == planet,
        "triplicity": (planet in tl) if opt["triplicity"] == "all" else tl[0] == planet,
        "term": r["term"] == planet, "face": r["face"] == planet,
        "detriment": s in detrimentSigns(planet), "fall": fallSign(planet) == s,
        "peregrine": False, "score": 0, "rulers": r,
    }
    if planet not in CLASSICAL:
        return e  # outer planets: no traditional dignity scoring
    e["score"] = ((5 if e["domicile"] else 0) + (4 if e["exaltation"] else 0) + (3 if e["triplicity"] else 0) + (2 if e["term"] else 0) + (1 if e["face"] else 0)
                  - (5 if e["detriment"] else 0) - (4 if e["fall"] else 0))
    # Lilly: peregrine = no essential dignity (domicile, exaltation, triplicity, term, face); -5
    e["peregrine"] = not (e["domicile"] or e["exaltation"] or e["triplicity"] or e["term"] or e["face"])
    if e["peregrine"]:
        e["score"] -= 5
    return e


def solarPhase(planet, lon, sunLon):
    """Lilly defaults: cazimi 17', combust 8.5 deg, under beams 17 deg (Hellenistic beams = 15 deg reported too)."""
    if planet == "sun":
        return None
    elong = separation(lon, sunLon)
    d = angDiff(lon, sunLon)  # >0 planet ahead of Sun in zodiac (evening/occidental)
    status = "free"
    if elong <= 17 / 60:
        status = "cazimi"
    elif elong <= 8.5:
        status = "combust"
    elif elong <= 17:
        status = "under the beams"
    sp = {"elongation": elong, "status": status, "oriental": d < 0}
    if status == "under the beams" and elong > 15:
        sp["note"] = "within Lilly's 17° beams but outside the Hellenistic 15°"
    return sp


def sectInfo(planet, lon, aboveHorizon, isDay, sunLon):
    """Sect information for a planet."""
    sect = None
    if planet in ("sun", "jupiter", "saturn"):
        sect = "diurnal"
    elif planet in ("moon", "venus", "mars"):
        sect = "nocturnal"
    elif planet == "mercury":
        sect = "diurnal" if angDiff(lon, sunLon) < 0 else "nocturnal"  # morning star = diurnal
    if not sect:
        return None
    inSect = (sect == "diurnal") == isDay
    masculineSign = signOf(lon) % 2 == 0
    halb = aboveHorizon == isDay if sect == "diurnal" else aboveHorizon != isDay
    genderOk = masculineSign if planet == "mars" else (sect == "diurnal") == masculineSign
    return {"sect": sect, "inSect": inSect, "halb": halb, "hayz": inSect and halb and genderOk}


def receptionOf(aLon, b, isDay, opt):
    """Reception of A by B: A is in a sign/exaltation/triplicity/term/face of B."""
    s = signOf(aLon)
    out = []
    if RULER[s] == b:
        out.append("domicile")
    if s in EXALTATION and EXALTATION[s][0] == b:
        out.append("exaltation")
    if b in triplicityLords(s, isDay, opt["triplicity"]):
        out.append("triplicity")
    if termLord(aLon, opt["terms"]) == b:
        out.append("term")
    if faceLord(aLon) == b:
        out.append("face")
    return out


def antiscion(lon): return norm360(180 - lon)
def contraAntiscion(lon): return norm360(360 - lon)
