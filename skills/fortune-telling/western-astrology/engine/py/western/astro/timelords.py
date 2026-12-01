# Hellenistic/Persian time-lord techniques (references/time-lords.md).  Port of ts/src/astro/timelords.ts.
import math as _m
from functools import cmp_to_key
from ..jscompat import UNDEF
from ..core.time import isoFromJd
from ..core.math import round, norm360
from .constants import SIGN_NAMES, signOf, RULER, CHALDEAN, ZR_YEARS, MINOR_YEARS, FIRDARIA_YEARS, FIRDARIA_DAY, FIRDARIA_NIGHT, FIRDARIA_NIGHT_B

YEAR = 365.24219


# ------------------------------------------------------------------ profections
def profections(ascLon, birthUt, targetUt, planetSigns):
    age = _m.floor((targetUt - birthUt) / YEAR + 1e-9)
    ascSign = signOf(ascLon)
    sign = (ascSign + age) % 12
    yearStart = birthUt + age * YEAR
    lord = RULER[sign]
    inSign = [p for p, s in planetSigns.items() if s == sign]
    # monthly profections: 12 equal parts of the profection year (Paulus/modern convention), each advancing one sign
    frac = ((targetUt - birthUt) / YEAR) - age
    m = _m.floor(frac * 12)
    months = [{"month": i + 1, "start": isoFromJd(yearStart + i * YEAR / 12), "sign": SIGN_NAMES[(sign + i) % 12], "lord": RULER[(sign + i) % 12]} for i in range(12)]
    return {
        "age": age, "yearStart": isoFromJd(yearStart), "yearEnd": isoFromJd(yearStart + YEAR),
        "profectedHouse": (age % 12) + 1, "sign": SIGN_NAMES[sign], "lordOfYear": lord, "planetsInProfectedSign": inSign,
        "currentMonth": months[m] if 0 <= m < 12 else UNDEF, "months": months,
        "note": "Whole-sign from the Ascendant; year starts on the birthday (solar-return moment differs by < 1 day). Monthly = 12 equal parts.",
    }


# ------------------------------------------------------------------ firdaria
def firdaria(birthUt, isDay, variant="A", yearDays=YEAR, cycles=1):
    seq = FIRDARIA_DAY if isDay else FIRDARIA_NIGHT_B if variant == "B" else FIRDARIA_NIGHT
    out = []
    age = 0
    c = 0
    while c < cycles:
        for lord in seq:
            y = FIRDARIA_YEARS[lord]
            start = birthUt + age * yearDays
            entry = {"lord": lord, "start": isoFromJd(start), "end": isoFromJd(start + y * yearDays), "startAge": round(age, 4), "years": y}
            if not lord.endswith("Node"):
                i0 = CHALDEAN.index(lord)
                entry["subs"] = [{"lord": CHALDEAN[(i0 + k) % 7], "start": isoFromJd(start + k * y * yearDays / 7)} for k in range(7)]
            out.append(entry); age += y
        c += 1
    return {"sect": "day" if isDay else "night", "variant": "n/a (diurnal)" if isDay else "A: nodes last (Abu Ma'shar, Hand)" if variant == "A" else "B: nodes after Mars (medieval Latin / 'Bonatti')", "yearDays": yearDays, "periods": out}


# ------------------------------------------------------------------ zodiacal releasing
def _jsmin(a, b):
    if a != a or b != b:
        return _m.nan
    return a if a <= b else b


def zodiacalReleasing(lotLon, fortuneLon, birthUt, opt):
    """Zodiacal releasing from a lot (see the TS source for the conventions)."""
    yd = opt["yearDays"]
    unit = [yd, yd / 12, yd / 144, yd / 1728]
    fSign = signOf(fortuneLon)

    def peak(s):
        h = ((s - fSign + 12) % 12) + 1
        return "1st from Fortune (major peak)" if h == 1 else "10th from Fortune (major peak)" if h == 10 else "7th from Fortune (moderate peak)" if h == 7 else "4th from Fortune (minor peak)" if h == 4 else None

    def mk(level, s, start, len_, loosing=False):
        p = {"level": level, "sign": SIGN_NAMES[s], "lord": RULER[s], "start": isoFromJd(start), "end": isoFromJd(start + len_), "startJd": round(start, 5), "endJd": round(start + len_, 5)}
        if loosing:
            p["loosing"] = True
        pk = peak(s)
        if pk:
            p["peak"] = pk
        return p

    def subdivide(parent, parentSign, level):
        res = []
        cur = parentSign; t = parent["startJd"]; count = 0; loosed = False
        u = unit[level - 1] if 0 <= level - 1 < len(unit) else _m.nan
        while t < parent["endJd"] - 1e-9:
            lb = False
            if count == 12 and not loosed:
                cur = (parentSign + 6) % 12; loosed = True; lb = True
            len_ = _jsmin(ZR_YEARS[cur] * u, parent["endJd"] - t)
            res.append(mk(level, cur, t, len_, lb))
            t += len_; cur = (cur + 1) % 12; count += 1
        return res

    def inRange(p): return p["endJd"] >= opt["fromUt"] and p["startJd"] <= opt["toUt"]
    out = []
    s = signOf(lotLon); t = birthUt
    while t < opt["toUt"]:
        p = mk(1, s, t, ZR_YEARS[s] * unit[0])
        if inRange(p):
            out.append(p)
        t = p["endJd"]; s = (s + 1) % 12

    def recurse(p, level):
        if level > opt["levels"]:
            return
        p["children"] = [c for c in subdivide(p, SIGN_NAMES.index(p["sign"]), level) if inRange(c)]
        for c in p["children"]:
            recurse(c, level + 1)
    for p in out:
        recurse(p, 2)
    return out


# ------------------------------------------------------------------ decennials (Valens VI)
def decennials(lons, isDay, birthUt, releaser=None, yearDays=360):
    rel = releaser if releaser is not None else ("sun" if isDay else "moon")
    seven = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]
    # order = releaser, then the others in the order they follow it in zodiacal longitude
    rl = lons.get(rel, _m.nan)

    def cmp(a, b):
        v = norm360(lons[a] - rl) - norm360(lons[b] - rl)
        return 0 if v != v else (-1 if v < 0 else 1 if v > 0 else 0)
    order = sorted(seven, key=cmp_to_key(cmp))
    month = yearDays / 12
    out = []
    t = birthUt
    for k in range(7):
        lord = order[k]
        i0 = order.index(lord)
        subs = []
        s = t
        for j in range(7):
            l = order[(i0 + j) % 7]
            subs.append({"lord": l, "start": isoFromJd(s), "months": MINOR_YEARS[l]})
            s += MINOR_YEARS[l] * month
        out.append({"lord": lord, "start": isoFromJd(t), "subs": subs})
        t += 129 * month
    return {"releaser": rel, "order": order, "yearDays": yearDays, "periods": out, "note": "Each decennial = 129 months (10y9m); sub-periods = minor years as months, in natal zodiacal order from the lord."}
