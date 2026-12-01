# Lots (Arabic parts). Formula convention "Asc + B - A" = "from A to B projected from the Ascendant".
# See references/lots.md. Fortune & Spirit reverse by sect unless reverseFortune=false (Ptolemy/modern).
# Port of ts/src/astro/lots.ts.
from ..core.math import norm360
from ..jscompat import UNDEF


def computeLots(p, asc, isDay, cusps, opt, saturnUnderBeams=False):
    def L(a, b, from_=asc): return norm360(from_ + b - a)  # from a to b

    def rev(day, name, formulaDay, formulaNight, reverse=True):
        return {"name": name, "lon": L(day[0], day[1]) if isDay or not reverse else L(day[1], day[0]),
                "formula": formulaDay if isDay or not reverse else formulaNight}
    rf = opt["reverseFortune"]
    fortune = rev([p["sun"], p["moon"]], "Fortune", "Asc + Moon - Sun", "Asc + Sun - Moon", rf)
    spirit = rev([p["moon"], p["sun"]], "Spirit", "Asc + Sun - Moon", "Asc + Moon - Sun", rf)
    F, S = fortune["lon"], spirit["lon"]
    lots = [fortune, spirit]
    if opt["erosVersion"] == "paulus":
        lots.append(rev([S, p["venus"]], "Eros", "Asc + Venus - Spirit", "Asc + Spirit - Venus"))
        lots.append(rev([p["mercury"], F], "Necessity", "Asc + Fortune - Mercury", "Asc + Mercury - Fortune"))
    else:
        lots.append({**rev([F, S], "Eros", "Asc + Spirit - Fortune", "Asc + Fortune - Spirit"), "note": "Valens version"})
        lots.append({**rev([S, F], "Necessity", "Asc + Fortune - Spirit", "Asc + Spirit - Fortune"), "note": "Valens version"})
    lots.append(rev([p["mars"], F], "Courage", "Asc + Fortune - Mars", "Asc + Mars - Fortune"))
    lots.append(rev([S, p["jupiter"]], "Victory", "Asc + Jupiter - Spirit", "Asc + Spirit - Jupiter"))
    lots.append(rev([p["saturn"], F], "Nemesis", "Asc + Fortune - Saturn", "Asc + Saturn - Fortune"))
    # Valens: shortest arc between Fortune and Spirit projected from the Asc; always falls below the horizon
    c1, c2 = L(F, S), L(S, F)

    def below(x): return norm360(x - asc) < 180
    lots.append({"name": "Basis (Foundation)", "lon": c1 if below(c1) else c2, "formula": "Asc + Spirit - Fortune" if below(c1) else "Asc + Fortune - Spirit", "note": "the version below the horizon"})
    # family / life lots (references/lots.md §5)
    if saturnUnderBeams:
        lots.append({"name": "Father", "lon": L(p["mars"], p["jupiter"]), "formula": "Asc + Jupiter - Mars", "note": "Saturn under the beams: Dorotheus/Paulus substitute"})
    else:
        lots.append(rev([p["sun"], p["saturn"]], "Father", "Asc + Saturn - Sun", "Asc + Sun - Saturn"))
    lots.append(rev([p["venus"], p["moon"]], "Mother", "Asc + Moon - Venus", "Asc + Venus - Moon"))
    lots.append({"name": "Siblings", "lon": L(p["saturn"], p["jupiter"]), "formula": "Asc + Jupiter - Saturn", "note": "not reversed (Dorotheus/Paulus)"})
    lots.append({"name": "Children", "lon": L(p["jupiter"], p["saturn"]), "formula": "Asc + Saturn - Jupiter", "note": "not reversed (Dorotheus/Paulus)"})
    lots.append({"name": "Marriage (men)", "lon": L(p["saturn"], p["venus"]), "formula": "Asc + Venus - Saturn", "note": "Dorotheus/Paulus, not reversed"})
    lots.append({"name": "Marriage (women)", "lon": L(p["venus"], p["saturn"]), "formula": "Asc + Saturn - Venus", "note": "Dorotheus/Paulus, not reversed"})
    lots.append(rev([p["jupiter"], p["venus"]], "Marriage (Valens)", "Asc + Venus - Jupiter", "Asc + Jupiter - Venus"))
    lots.append(rev([p["saturn"], p["mars"]], "Accusation / Illness", "Asc + Mars - Saturn", "Asc + Saturn - Mars"))
    lots.append({"name": "Exaltation", "lon": L(p["sun"], 19), "formula": "Asc + 19 Aries - Sun"} if isDay else {"name": "Exaltation", "lon": L(p["moon"], 33), "formula": "Asc + 3 Taurus - Moon"})
    if cusps:
        # whole-sign style: 2nd place = start of the 2nd sign (Schmidt) is used when cusps are whole-sign
        l2 = p.get("lordOf2", UNDEF)
        lots.append({"name": "Livelihood", "lon": L(0 if l2 is None or l2 is UNDEF else l2, cusps[1]), "formula": "Asc + cusp2 - lord of 2nd", "note": "not reversed"})
    return lots
