# Traditional tables. Port of ts/src/astro/constants.ts (verified against references/dignities.md, time-lords.md, lots.md).
import math as _m

SIGN_NAMES = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
ELEMENTS = ["fire", "earth", "air", "water"]
MODALITIES = ["cardinal", "fixed", "mutable"]


def signOf(lon):
    return _m.floor(_m.fmod(_m.fmod(lon, 360) + 360, 360) / 30)


def elementOf(sign): return ELEMENTS[sign % 4]
def modalityOf(sign): return MODALITIES[sign % 3]


CLASSICAL = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]
MODERN_PLANETS = [*CLASSICAL, "uranus", "neptune", "pluto"]
# Chaldean order, descending (slowest first).
CHALDEAN = ["saturn", "jupiter", "mars", "sun", "venus", "mercury", "moon"]
DIURNAL_PLANETS = ["sun", "jupiter", "saturn"]
NOCTURNAL_PLANETS = ["moon", "venus", "mars"]

# Traditional domicile rulers by sign index.
RULER = ["mars", "venus", "mercury", "moon", "sun", "mercury", "venus", "mars", "jupiter", "saturn", "saturn", "jupiter"]
# Modern rulers (outer planets) where they differ.
MODERN_RULER = ["mars", "venus", "mercury", "moon", "sun", "mercury", "venus", "pluto", "jupiter", "saturn", "uranus", "neptune"]
# Exaltation: sign index -> [planet, degree]
EXALTATION = {0: ["sun", 19], 1: ["moon", 3], 3: ["jupiter", 15], 5: ["mercury", 15], 6: ["saturn", 21], 9: ["mars", 28], 11: ["venus", 27]}
NODE_EXALTATION = {"northNode": [2, 3], "southNode": [8, 3]}


def detrimentSigns(planet):
    return [x for x in [((i + 6) % 12 if r == planet else -1) for i, r in enumerate(RULER)] if x >= 0]


def fallSign(planet):
    for s, (p, _d) in EXALTATION.items():
        if p == planet:
            return (s + 6) % 12
    return None


# Dorothean triplicity rulers [day, night, participating] by element index (fire, earth, air, water).
TRIPLICITY_DOROTHEAN = [["sun", "jupiter", "saturn"], ["venus", "moon", "mars"], ["saturn", "mercury", "jupiter"], ["venus", "mars", "moon"]]
# Lilly (Ptolemy as tabulated by Lilly): [day, night]. Water = Mars both.
TRIPLICITY_LILLY = [["sun", "jupiter"], ["venus", "moon"], ["saturn", "mercury"], ["mars", "mars"]]

_TL = {"J": "jupiter", "V": "venus", "M": "mercury", "A": "mars", "S": "saturn"}


def _T(s):
    out = []
    for x in s.split(" "):
        p, d = x.split(":")
        out.append([_TL[p], int(d)])
    return out


# Egyptian terms (end degree, exclusive).
TERMS_EGYPTIAN = [
    _T("J:6 V:12 M:20 A:25 S:30"), _T("V:8 M:14 J:22 S:27 A:30"), _T("M:6 J:12 V:17 A:24 S:30"), _T("A:7 V:13 M:19 J:26 S:30"),
    _T("J:6 V:11 S:18 M:24 A:30"), _T("M:7 V:17 J:21 A:28 S:30"), _T("S:6 M:14 J:21 V:28 A:30"), _T("A:7 V:11 M:19 J:24 S:30"),
    _T("J:12 V:17 M:21 S:26 A:30"), _T("M:7 J:14 V:22 S:26 A:30"), _T("M:7 V:13 J:20 A:25 S:30"), _T("V:12 J:16 M:19 A:28 S:30"),
]
# Ptolemaic terms as printed by Lilly.
TERMS_PTOLEMAIC = [
    _T("J:6 V:14 M:21 A:26 S:30"), _T("V:8 M:15 J:22 S:26 A:30"), _T("M:7 J:14 V:21 S:25 A:30"), _T("A:6 J:13 M:20 V:27 S:30"),
    _T("S:6 M:13 V:19 J:25 A:30"), _T("M:7 V:13 J:18 S:24 A:30"), _T("S:6 V:11 J:19 M:24 A:30"), _T("A:6 J:14 V:21 M:27 S:30"),
    _T("J:8 V:14 M:19 S:25 A:30"), _T("V:6 M:12 J:19 A:25 S:30"), _T("S:6 M:12 V:20 J:25 A:30"), _T("V:8 J:14 M:20 A:26 S:30"),
]


def termLord(lon, table="egyptian"):
    s = signOf(lon)
    d = lon - s * 30
    t = (TERMS_PTOLEMAIC if table == "ptolemaic" else TERMS_EGYPTIAN)[s]
    for p, end in t:
        if d < end:
            return p
    return t[4][0]


def faceLord(lon):
    """Chaldean faces: Aries 0-10 = Mars, then descending Chaldean order."""
    n = _m.floor(_m.fmod(_m.fmod(lon, 360) + 360, 360) / 10)  # 0..35
    start = CHALDEAN.index("mars")
    return CHALDEAN[(start + n) % 7]


# Planetary years: minor (ZR/decennials), firdaria.
MINOR_YEARS = {"saturn": 30, "jupiter": 12, "mars": 15, "sun": 19, "venus": 8, "mercury": 20, "moon": 25}
# Zodiacal releasing years per sign (Capricorn 27, Aquarius 30; sum 211).
ZR_YEARS = [15, 8, 20, 25, 19, 20, 8, 15, 12, 27, 30, 12]
FIRDARIA_YEARS = {"sun": 10, "venus": 8, "mercury": 13, "moon": 9, "saturn": 11, "jupiter": 12, "mars": 7, "northNode": 3, "southNode": 2}
FIRDARIA_DAY = ["sun", "venus", "mercury", "moon", "saturn", "jupiter", "mars", "northNode", "southNode"]
FIRDARIA_NIGHT = ["moon", "saturn", "jupiter", "mars", "sun", "venus", "mercury", "northNode", "southNode"]
# Variant B (medieval Latin, nodes after Mars).
FIRDARIA_NIGHT_B = ["moon", "saturn", "jupiter", "mars", "northNode", "southNode", "sun", "venus", "mercury"]

# Planetary joys (house numbers).
JOYS = {"mercury": 1, "moon": 3, "venus": 5, "mars": 6, "sun": 9, "jupiter": 11, "saturn": 12}
# Weekday rulers, Sunday = 0.
DAY_RULERS = ["sun", "moon", "mars", "mercury", "jupiter", "venus", "saturn"]

# Default orb set (references/aspects.md §3.3).
ASPECTS = [
    {"name": "conjunction", "angle": 0, "orb": 8, "orbLuminary": 10, "major": True, "symbol": "☌"},
    {"name": "opposition", "angle": 180, "orb": 8, "orbLuminary": 10, "major": True, "symbol": "☍"},
    {"name": "square", "angle": 90, "orb": 7, "orbLuminary": 9, "major": True, "symbol": "□"},
    {"name": "trine", "angle": 120, "orb": 7, "orbLuminary": 9, "major": True, "symbol": "△"},
    {"name": "sextile", "angle": 60, "orb": 4, "orbLuminary": 6, "major": True, "symbol": "⚹"},
    {"name": "quincunx", "angle": 150, "orb": 3, "orbLuminary": 3, "major": False, "symbol": "⚻"},
    {"name": "semisquare", "angle": 45, "orb": 2, "orbLuminary": 2.5, "major": False, "symbol": "∠"},
    {"name": "sesquiquadrate", "angle": 135, "orb": 2, "orbLuminary": 2.5, "major": False, "symbol": "⚼"},
    {"name": "semisextile", "angle": 30, "orb": 2, "orbLuminary": 2, "major": False, "symbol": "⚺"},
    {"name": "quintile", "angle": 72, "orb": 2, "orbLuminary": 2, "major": False, "symbol": "Q"},
    {"name": "biquintile", "angle": 144, "orb": 2, "orbLuminary": 2, "major": False, "symbol": "bQ"},
]
# Lilly's orbs ("moieties" are half of these), traditional mode.
LILLY_ORBS = {"saturn": 10, "jupiter": 12, "mars": 7.5, "sun": 17, "venus": 8, "mercury": 7, "moon": 12.5}

# Western/Arabic lunar mansions (28 x 12°51'26" from 0° Aries tropical).
LUNAR_MANSIONS = [
    "Al-Sharatain", "Al-Butain", "Al-Thurayya", "Al-Dabaran", "Al-Haq'a", "Al-Han'a", "Al-Dhira", "Al-Nathra",
    "Al-Tarf", "Al-Jabhah", "Al-Zubrah", "Al-Sarfah", "Al-Awwa", "Al-Simak", "Al-Ghafr", "Al-Zubana", "Al-Iklil",
    "Al-Qalb", "Al-Shaulah", "Al-Na'aim", "Al-Baldah", "Sa'd al-Dhabih", "Sa'd Bula", "Sa'd al-Su'ud",
    "Sa'd al-Akhbiyah", "Al-Fargh al-Awwal", "Al-Fargh al-Thani", "Batn al-Hut",
]
