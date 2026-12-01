# Vedic (jyotish) chart. Port of ts/src/astro/vedic.ts (same JSON and text); see the TS file for the sources of every rule.
import math as _m
from ..jscompat import js_round, js_str
from ..core.ephem import position, lonAt, earthHelio
from ..core.time import ttFromUt, utFromTt, isoFromJd, julianDay
from ..core.math import norm360, norm180, sind, cosd, asind, separation, J2000, LIGHT_TIME_DAYS_PER_AU, sph2vec, vec2sph, vadd, vscale, vsub
from ..core.frames import nutation, meanObliquity, precessEquatorialJ2000ToDate, eqToEcl
from ..core.houses import asc1, raToEcl
from ..core.rise import lst
from ..core.search import refine, angleCrossings


def r4(x): return js_round(x * 10000) / 10000
def r2(x): return js_round(x * 100) / 100
def r6(x): return js_round(x * 1000000) / 1000000
def m12(x): return ((x % 12) + 12) % 12
def _fl(x): return int(_m.floor(x))
def isoMin(jd): return isoFromJd(jd)[:-4] + "Z"


KEYS = ["sun", "moon", "mars", "mercury", "jupiter", "venus", "saturn", "rahu", "ketu"]
ABBR = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa", "Ra", "Ke"]
GRAHA = ["Surya", "Chandra", "Mangala", "Budha", "Guru", "Shukra", "Shani", "Rahu", "Ketu"]
SIGN = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
SAB = ["Ar", "Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Cp", "Aq", "Pi"]
RASI = ["Mesha", "Vrishabha", "Mithuna", "Karka", "Simha", "Kanya", "Tula", "Vrishchika", "Dhanu", "Makara", "Kumbha", "Meena"]
LORD = [2, 5, 3, 1, 0, 3, 5, 2, 4, 6, 6, 4]
EXALT = [0, 1, 9, 5, 3, 11, 6, 2, 8]
OWN = [[4], [3], [0, 7], [2, 5], [8, 11], [1, 6], [9, 10], [10], [7]]
ODD_FOOTED = [1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0]
RISING = [2, 2, 0, 2, 0, 0, 0, 0, 2, 2, 0, 1]
NAT = [
    [0, 1, 1, 0, 1, -1, -1], [1, 0, 0, 1, 0, 0, 0], [1, 1, 0, -1, 1, 0, 0], [1, -1, 0, 0, 0, 1, 0], [1, 1, 1, -1, 0, -1, 0],
    [-1, -1, 0, 1, 0, 0, 1], [-1, -1, -1, 1, 0, 1, 0], [-1, -1, -1, 1, 0, 1, 1], [-1, -1, -1, 1, 0, 1, 1]]
REL5 = ["great enemy", "enemy", "neutral", "friend", "great friend"]
NAK = ["Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu", "Pushya", "Ashlesha", "Magha",
       "Purva Phalguni", "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha",
       "Uttara Ashadha", "Shravana", "Dhanishtha", "Shatabhisha", "Purva Bhadrapada", "Uttara Bhadrapada", "Revati"]
DEITY = ["Ashwini Kumaras", "Yama", "Agni", "Brahma", "Soma", "Rudra", "Aditi", "Brihaspati", "Nagas", "Pitris", "Bhaga",
         "Aryaman", "Savitar", "Tvashtar", "Vayu", "Indra and Agni", "Mitra", "Indra", "Nirriti", "Apas", "Vishvadevas", "Vishnu",
         "Vasus", "Varuna", "Aja Ekapada", "Ahir Budhnya", "Pushan"]
NK_GUNA = "211122020211122020211122020"
NK_GANA = "012101002211020202211022110"
NK_AIM = "012332100123321001233100123"
GUNAS = ["sattva", "rajas", "tamas"]; GANAS = ["deva", "manushya", "rakshasa"]; AIMS = ["dharma", "artha", "kama", "moksha"]
YONI = ["male horse", "male elephant", "female sheep", "male serpent", "female serpent", "female dog", "female cat", "male sheep",
        "male cat", "male rat", "female rat", "bull", "female buffalo", "female tiger", "male buffalo", "male tiger", "female deer", "male deer",
        "male dog", "male monkey", "mongoose", "female monkey", "lioness", "female horse", "lion", "cow", "female elephant"]
SYMBOL = ["horse's head", "yoni", "razor", "chariot", "head of the deer", "jewel / the head", "bow", "flower, arrow and circle",
          "serpent", "palanquin", "fireplace", "four legs of the bed", "palm of the hand", "pearl", "coral", "potter's wheel", "lotus", "earring",
          "tail of a lion / elephant goad", "elephant's tusk", "planks of a bed", "ear", "flute or drum", "hundred stars", "sword", "twins", "fish"]
V_ORDER = [8, 5, 0, 1, 2, 7, 4, 6, 3]
V_YEARS = [6, 10, 7, 17, 16, 20, 19, 18, 7]
LEVEL = ["mahadasa", "antardasa", "pratyantardasa", "sookshma", "prana", "deha"]
KARAKA8 = ["AK", "AmK", "BK", "MK", "PiK", "PK", "GK", "DK"]; KARAKA7 = ["AK", "AmK", "BK", "MK", "PiK", "GK", "DK"]
TITHI = ["Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashthi", "Saptami", "Ashtami", "Navami", "Dashami",
         "Ekadashi", "Dwadashi", "Trayodashi", "Chaturdashi"]
WEEKDAY = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
DAY_LORD = [0, 1, 2, 3, 4, 5, 6]
HORA_SEQ = [6, 4, 2, 0, 5, 3, 1]
DIKPALA = ["Indra", "Agni", "Yama", "Nirriti", "Varuna", "Vayu", "Kubera", "Isana", "Brahma", "Ananta"]
VARGA_NAME = {1: "Rasi", 2: "Hora", 3: "Drekkana", 4: "Chaturthamsa", 7: "Saptamsa", 9: "Navamsa", 10: "Dasamsa",
              12: "Dwadasamsa", 16: "Shodasamsa", 20: "Vimsamsa", 24: "Chaturvimsamsa", 27: "Bhamsa", 30: "Trimsamsa", 40: "Khavedamsa", 45: "Akshavedamsa", 60: "Shashtyamsa"}
VARGAS_SOURCED = [1, 2, 3, 9, 10, 20, 24]
VARGAS_ALL = [1, 2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 40, 45, 60]
AYAN0 = {"lahiri": 23.8570923, "raman": 22.410791, "kp": 23.76024, "fagan-bradley": 24.7403}


def ayanamsa(mode, jdTt):
    T = (jdTt - 2451545) / 36525
    pA = (5028.796195 * T + 1.1054348 * T * T + 0.00007964 * T * T * T - 0.000023857 * T * T * T * T) / 3600
    if mode == "none":
        return 0
    if mode == "true-chitra":
        yrs = (jdTt - J2000) / 365.25; dt = 0.005
        dec1 = -11.1613888889 + -0.028 * yrs / 3600; ra1 = 201.298333333 + (-0.041 * yrs / 3600) / max(1e-9, cosd(-11.1613888889))
        eq = precessEquatorialJ2000ToDate(ra1, dec1, jdTt)
        ecl = eqToEcl(eq["ra"], eq["dec"], meanObliquity(jdTt))
        vE = vscale(vsub(earthHelio(jdTt + dt), earthHelio(jdTt - dt)), 1 / (2 * dt))
        return norm360(vec2sph(vadd(sph2vec(ecl["lon"], ecl["lat"], 1), vscale(vE, LIGHT_TIME_DAYS_PER_AU)))["lon"] - 180)
    return AYAN0[mode] + pA


# ---------------------------------------------------------------- chart helpers (c = {"sg", "dg", "L"})
def occ(c, s):
    n = 0
    for p in range(9):
        if c["sg"][p] == s:
            n += 1
    return n


def rasiAsp(a, b):
    if a == b:
        return False
    ma = a % 3; mb = b % 3
    if ma == 0:
        return mb == 1 and b != (a + 1) % 12
    if ma == 1:
        return mb == 0 and b != (a + 11) % 12
    return mb == 2


def lordsOf(s): return [2, 8] if s == 7 else [6, 7] if s == 10 else [LORD[s]]
def isEx(p, s): return s == EXALT[p]
def isDeb(p, s): return s == (EXALT[p] + 6) % 12
def effDeg(c, p): return 30 - c["dg"][p] if p >= 7 else c["dg"][p]
def exScore(p, s): return 1 if isEx(p, s) else -1 if isDeb(p, s) else 0
def occAsp(c, q, s): return c["sg"][q] == s or rasiAsp(c["sg"][q], s)


def plInfl(c, p):
    st = [4, 3]
    for l in lordsOf(c["sg"][p]):
        if l not in st:
            st.append(l)
    n = 0
    for q in st:
        if q != p and occAsp(c, q, c["sg"][p]):
            n += 1
    return n


def planetTests(c, a, b):
    ca = occ(c, c["sg"][a]) - 1; cb = occ(c, c["sg"][b]) - 1
    if ca != cb:
        return ca - cb
    ia = plInfl(c, a); ib = plInfl(c, b)
    if ia != ib:
        return ia - ib
    ea = exScore(a, c["sg"][a]); eb = exScore(b, c["sg"][b])
    if ea != eb:
        return ea - eb
    return (c["sg"][a] % 3) - (c["sg"][b] % 3)


def periodYears(c, s, L):
    ls = c["sg"][L]
    if ls == s:
        return 12
    n = m12(ls - s) + 1 if ODD_FOOTED[s] else m12(s - ls) + 1
    y = n - 1
    if isEx(L, ls):
        y += 1
    elif isDeb(L, ls):
        y -= 1
    return 0 if y < 0 else 12 if y > 12 else y


def coLord(c, s):
    ls = lordsOf(s)
    if len(ls) == 1:
        return ls[0]
    a = ls[0]; b = ls[1]
    aIn = c["sg"][a] == s; bIn = c["sg"][b] == s
    if aIn and not bIn:
        return b
    if bIn and not aIn:
        return a
    t = planetTests(c, a, b)
    if t != 0:
        return a if t > 0 else b
    ya = periodYears(c, s, a); yb = periodYears(c, s, b)
    if ya != yb:
        return a if ya > yb else b
    return a


def strongerPlanet(c, a, b):
    t = planetTests(c, a, b)
    if t != 0:
        return a if t > 0 else b
    return b if effDeg(c, b) > effDeg(c, a) else a


def signInfl(c, s):
    n = 0
    if occAsp(c, 4, s):
        n += 1
    if occAsp(c, 3, s):
        n += 1
    hit = False
    for l in lordsOf(s):
        if l != 4 and l != 3 and occAsp(c, l, s):
            hit = True
    return n + (1 if hit else 0)


def hasDig(c, s, ex):
    for p in range(9):
        if c["sg"][p] == s and (isEx(p, s) if ex else isDeb(p, s)):
            return True
    return False


def strongerSign(c, x, y):
    nx = occ(c, x); ny = occ(c, y)
    if nx != ny:
        return x if nx > ny else y
    ix = signInfl(c, x); iy = signInfl(c, y)
    if ix != iy:
        return x if ix > iy else y
    ex = hasDig(c, x, True); ey = hasDig(c, y, True)
    if ex != ey:
        return x if ex else y
    dx = hasDig(c, x, False); dy = hasDig(c, y, False)
    if dx != dy:
        return y if dx else x
    if x % 3 != y % 3:
        return x if x % 3 > y % 3 else y
    lx = coLord(c, x); ly = coLord(c, y)
    ox = c["sg"][lx] % 2 != x % 2; oy = c["sg"][ly] % 2 != y % 2
    if ox != oy:
        return x if ox else y
    gx = effDeg(c, lx); gy = effDeg(c, ly)
    if gx != gy:
        return x if gx > gy else y
    return x


def arudhaOf(c, h):
    ls = c["sg"][coLord(c, h)]
    a = m12(ls + m12(ls - h))
    if a == h or a == (h + 6) % 12:
        a = (a + 9) % 12
    return a


def arudhaFrom(h, ls):
    a = m12(ls + m12(ls - h))
    if a == h or a == (h + 6) % 12:
        a = (a + 9) % 12
    return a


# ---------------------------------------------------------------- vargas
def vargaSign(D, lon):
    s = _fl(lon / 30) % 12; d = lon - 30 * _m.floor(lon / 30)
    k = _fl(d * D / 30)
    if k > D - 1:
        k = D - 1
    odd = s % 2 == 0; mod = s % 3
    if D == 1: return s
    if D == 2: return (4 if k == 0 else 3) if odd else (3 if k == 0 else 4)
    if D == 3: return (s + 4 * k) % 12
    if D == 9: return ([0, 9, 6, 3][s % 4] + k) % 12
    if D == 10: return (s + (0 if odd else 8) + k) % 12
    if D == 20: return ([0, 8, 4][mod] + k) % 12
    if D == 24: return ((4 if odd else 3) + k) % 12
    if D == 4: return (s + 3 * k) % 12
    if D == 7: return (s + (0 if odd else 6) + k) % 12
    if D == 12: return (s + k) % 12
    if D == 16: return ([0, 4, 8][mod] + k) % 12
    if D == 27: return ([0, 3, 6, 9][s % 4] + k) % 12
    if D == 30:
        if odd:
            return 0 if d < 5 else 10 if d < 10 else 8 if d < 18 else 2 if d < 25 else 6
        return 1 if d < 5 else 5 if d < 12 else 11 if d < 20 else 9 if d < 25 else 7
    if D == 40: return ((0 if odd else 6) + k) % 12
    if D == 45: return ([0, 4, 8][mod] + k) % 12
    if D == 60: return (s + k) % 12
    return s


def partBounds(D, s, d):
    if D == 30:
        b = [0, 5, 10, 18, 25, 30] if s % 2 == 0 else [0, 5, 12, 20, 25, 30]
        for i in range(5):
            if d < b[i + 1]:
                return b[i], b[i + 1]
        return 25, 30
    k = _fl(d * D / 30)
    if k > D - 1:
        k = D - 1
    return k * 30 / D, (k + 1) * 30 / D


# ---------------------------------------------------------------- the chart
def vedic(jdUt, lat, lonE, o):
    jdTt = ttFromUt(jdUt)
    nut = nutation(jdTt); eps = meanObliquity(jdTt) + nut["deps"]
    ay = ayanamsa(o["ayanamsa"], jdTt)

    def sidAt(lonTrop, tt): return norm360(lonTrop - nutation(tt)["dpsi"] - ayanamsa(o["ayanamsa"], tt))
    lon = []; speed = []
    for b in ["sun", "moon", "mars", "mercury", "jupiter", "venus", "saturn"]:
        p = position(b, jdUt); lon.append(norm360(p["lon"] - nut["dpsi"] - ay)); speed.append(p["speed"])
    nd = position("trueNode" if o["node"] == "true" else "meanNode", jdUt)
    lon.append(norm360(nd["lon"] - nut["dpsi"] - ay)); speed.append(nd["speed"])
    lon.append(norm360(lon[7] + 180)); speed.append(nd["speed"])

    def ascTrop(t):
        tt = ttFromUt(t); n = nutation(tt); e = meanObliquity(tt) + n["deps"]; armc_ = lst(t, lonE)
        a = asc1(armc_ + 90, lat, e)
        if norm180(a - raToEcl(armc_, e)) < 0:
            a = norm360(a + 180)
        return a
    armc = lst(jdUt, lonE)
    ascT = asc1(armc + 90, lat, eps)
    mcT = raToEcl(armc, eps)
    if norm180(ascT - mcT) < 0:
        ascT = norm360(ascT + 180)
    asc = norm360(ascT - nut["dpsi"] - ay); mc = norm360(mcT - nut["dpsi"] - ay)

    def ascSid(t): return norm360(ascTrop(t) - nut["dpsi"] - ay)
    sg = [_fl(x / 30) % 12 for x in lon]; dg = [x - 30 * _m.floor(x / 30) for x in lon]
    dg[8] = dg[7]
    L = _fl(asc / 30) % 12; ascDeg = asc - 30 * L
    C = {"sg": sg, "dg": dg, "L": L}

    def house(p): return m12(sg[p] - L) + 1
    def hl(n): return LORD[(L + n - 1) % 12]
    retro = [p >= 7 or v < 0 for p, v in enumerate(speed)]
    elong = norm360(lon[1] - lon[0])
    malefic = []
    for p in range(9):
        m = p == 0 or p == 2 or p >= 6
        if p == 1:
            m = elong >= 180
        if p == 3:
            m = False
            for q in [0, 2, 6, 7, 8]:
                if sg[q] == sg[3]:
                    m = True
        malefic.append(m)
    RA_ASP = {"koch": [5, 7, 9, 12], "pvr": [2, 5, 7, 9], "trines": [5, 7, 9], "seventh": [7]}
    gAsp = [[7], [7], [4, 7, 8], [7], [5, 7, 9], [7], [3, 7, 10], RA_ASP[o["rahuAspects"]], [5, 7, 9] if o["ketuAspects"] == "trines" else []]

    def aspSigns(p, s): return [(s + h - 1) % 12 for h in gAsp[p]]
    def gAspects(p, s): return s in aspSigns(p, sg[p])

    def linkKinds(a, b):
        k = []
        if sg[a] == sg[b]:
            k.append("conjunction")
        if gAspects(a, sg[b]) and gAspects(b, sg[a]):
            k.append("mutual graha drishti")
        if rasiAsp(sg[a], sg[b]):
            k.append("mutual rasi drishti")
        if a != b and sg[a] in OWN[b] and sg[b] in OWN[a]:
            k.append("parivartana")
        return k
    NODE_DIG = {"pvr": [[10], [5], [7], [11]], "trivedi": [[10, 5], [7], [7, 11], [0]], "web": [[11], [1], [5], [7]]}
    nodeDig = NODE_DIG[o["nodeDignity"]]

    def dignityOf(p, s, d):
        if p <= 6:
            if p == 1 and s == 1:
                return "exalted" if d < 3 else "moolatrikona"
            if p == 3 and s == 5:
                return "exalted" if d < 15 else "moolatrikona" if d < 20 else "own"
            if s == EXALT[p]:
                return "exalted"
            if s == (EXALT[p] + 6) % 12:
                return "debilitated"
            if (p == 0 and s == 4 and d < 20) or (p == 2 and s == 0 and d < 12) or (p == 4 and s == 8 and d < 10) or (p == 5 and s == 6 and d < 15) or (p == 6 and s == 10 and d < 20):
                return "moolatrikona"
            if s in OWN[p]:
                return "own"
            return None
        if s == EXALT[p]:
            return "exalted"
        if s == (EXALT[p] + 6) % 12:
            return "debilitated"
        k = 0 if p == 7 else 2
        if s in nodeDig[k + 1]:
            return "moolatrikona"
        if s in nodeDig[k]:
            return "own"
        return None

    def relation(p, q):
        if p == q:
            return None
        t = m12(sg[q] - sg[p]) + 1
        tmp = 1 if t in (2, 3, 4, 10, 11, 12) else -1
        return REL5[NAT[p][q] + tmp + 2]
    dign = [dignityOf(p, sg[p], dg[p]) for p in range(9)]

    def strong(p): return dign[p] == "exalted" or dign[p] == "moolatrikona" or dign[p] == "own"
    ORB_C = [0, 12, 17, 14, 11, 10, 15]; ORB_D = [0, 15, 8.5, 2, 8.5, 4, 8.5]

    def combust(p):
        if p == 0 or p >= 7:
            return False
        orb = ORB_D[p] if o["combustion"] == "deck" else ORB_C[p]
        if o["combustion"] != "deck" and speed[p] < 0:
            if p == 3:
                orb = 12
            if p == 5:
                orb = 8
        if o["combustion"] == "koch":
            if p == 2:
                return False
            if p == 3 and speed[p] < 0:
                return False
            if p == 5 and speed[p] >= 0:
                return False
        if separation(lon[p], lon[0]) > orb:
            return False
        if o["combustion"] == "pada" and _m.floor(lon[p] * 3 / 10) != _m.floor(lon[0] * 3 / 10):
            return False
        return True
    MKS = [12, 8, 7, o["mksMercury"], 3, 6, 1, 9, 0]

    def nakJson(x, full):
        n = _fl(x * 3 / 40)
        if n > 26:
            n = 26
        off = x - n * 40 / 3
        pada = _fl(off * 3 / 10) + 1
        if pada > 4:
            pada = 4
        out = {"index": n + 1, "name": NAK[n], "pada": pada, "lord": KEYS[V_ORDER[n % 9]], "deity": DEITY[n], "elapsed": r4(off * 3 / 40)}
        if full:
            out["guna"] = GUNAS[int(NK_GUNA[n])]; out["gana"] = GANAS[int(NK_GANA[n])]; out["purushartha"] = AIMS[int(NK_AIM[n])]; out["yoni"] = YONI[n]; out["symbol"] = SYMBOL[n]
        return out

    def posStr(x):
        s = _fl(x / 30) % 12; d = r4(x - 30 * _m.floor(x / 30))
        tm = _fl(d * 60 + 1e-7); deg = tm // 60; mi = tm - deg * 60
        return f"{deg}°{'0' if mi < 10 else ''}{mi}' {SAB[s]}"
    vsg = {}; vL = {}
    needV = [1, 3, 9, 20]
    for D in o["vargas"]:
        if D not in needV:
            needV.append(D)
    for D in needV:
        vsg[D] = [vargaSign(D, x) for x in lon]; vL[D] = vargaSign(D, asc)

    def vch(D): return {"sg": vsg[D], "dg": dg, "L": vL[D]}
    d9 = vsg[9]
    kc = []
    for p in range(8 if o["karakas"] == 8 else 7):
        i = len(kc)
        kc.append(p)
        while i > 0 and effDeg(C, kc[i - 1]) < effDeg(C, p):
            kc[i] = kc[i - 1]; i -= 1
        kc[i] = p
    kNames = KARAKA8 if o["karakas"] == 8 else KARAKA7
    karakaOf = [None] * 9
    for i, p in enumerate(kc):
        karakaOf[p] = kNames[i]
    AK = kc[0]; AmK = kc[1]; BK = kc[2]
    PK = kc[5] if o["karakas"] == 8 else -1; PiK = kc[4]
    AR = []
    for n in range(1, 13):
        AR.append(arudhaOf(C, (L + n - 1) % 12))
    AL = AR[0]; UL = AR[11]
    grahas = []
    for p in range(9):
        x = lon[p]; disp = LORD[sg[p]]
        band = min(4, _fl(dg[p] / 6))
        grahas.append({
            "key": KEYS[p], "name": GRAHA[p], "abbr": ABBR[p], "lon": r4(x), "sign": SIGN[sg[p]], "rasi": RASI[sg[p]], "deg": r4(dg[p]), "pos": posStr(x),
            "speed": r4(speed[p]), "retrograde": retro[p], "house": house(p), "bhava": _fl(norm360(x - asc + 15) / 30) + 1 if o["houses"] == "bhava" else None,
            "nakshatra": nakJson(x, False), "dignity": dign[p], "dispositor": KEYS[disp], "relation": relation(p, disp),
            "combust": combust(p), "sunDistance": None if p == 0 else r4(separation(x, lon[0])), "vargottama": sg[p] == d9[p],
            "gandanta": ((sg[p] == 3 or sg[p] == 7 or sg[p] == 11) and dg[p] >= 80 / 3) or ((sg[p] == 4 or sg[p] == 8 or sg[p] == 0) and dg[p] < 10 / 3),
            "avastha": ["bala", "kumara", "yuva", "vriddha", "mrita"][band if sg[p] % 2 == 0 else 4 - band],
            "mks": MKS[p] > 0 and house(p) == MKS[p], "benefic": not malefic[p], "karaka": karakaOf[p],
        })
    lagnaNak = nakJson(asc, True)
    bs = (L + [10, 8, 6][L % 3]) % 12
    lagna = {
        "lon": r4(asc), "sign": SIGN[L], "rasi": RASI[L], "deg": r4(ascDeg), "pos": posStr(asc), "nakshatra": lagnaNak,
        "ayana": AIMS[lagnaNak["pada"] - 1], "lord": KEYS[LORD[L]], "mc": r4(mc), "mcPos": posStr(mc),
        "pakaLagna": SIGN[sg[LORD[L]]], "badhaka": {"sign": SIGN[bs], "house": [11, 9, 7][L % 3], "lord": KEYS[LORD[bs]]},
    }
    houses = []
    for n in range(1, 13):
        s = (L + n - 1) % 12
        occs = [KEYS[p] for p in range(9) if sg[p] == s]
        ls = lordsOf(s)
        houses.append({"house": n, "sign": SIGN[s], "lord": KEYS[LORD[s]], "lords": [KEYS[q] for q in ls], "strongerLord": KEYS[coLord(C, s)], "occupants": occs, "lordHouse": house(LORD[s]),
                       "bhavaStart": r4(norm360(asc - 15 + 30 * (n - 1))) if o["houses"] == "bhava" else None})
    h0 = -0.8333 if o["sunriseDef"] == "limb" else -0.5667 if o["sunriseDef"] == "refraction" else 0

    def alt(t):
        p = position("sun", t)
        return asind(sind(lat) * sind(p["dec"]) + cosd(lat) * cosd(p["dec"]) * cosd(lst(t, lonE) - p["ra"])) - h0
    sunrise = None
    t0 = jdUt - 1.25; f0 = alt(t0)
    while t0 < jdUt:
        t1 = min(jdUt, t0 + 1 / 24); f1 = alt(t1)
        if f0 < 0 and f1 >= 0:
            sunrise = refine(alt, t0, t1, 1e-11)
        t0 = t1; f0 = f1
    dayBirth = alt(jdUt) > 0
    wd = (_fl(jdUt + 0.5 + lonE / 360) + 1) % 7 if sunrise is None else (_fl(sunrise + 0.5 + lonE / 360) + 1) % 7
    hoursSince = None if sunrise is None else (jdUt - sunrise) * 24
    horaLord = None if hoursSince is None else HORA_SEQ[(HORA_SEQ.index(DAY_LORD[wd]) + _fl(hoursSince)) % 7]
    tn = _fl(elong / 12); tf = elong / 12 - tn
    tp = tn % 15
    tLord = 7 if tn == 29 else tp % 8
    bts = norm360(tf * 360)
    panchanga = {
        "tithi": tn + 1, "tithiName": "Purnima" if tn == 14 else "Amavasya" if tn == 29 else TITHI[tp], "paksha": "shukla" if tn < 15 else "krishna",
        "tithiElapsed": r4(tf), "tithiLord": KEYS[tLord], "bts": {"lon": r4(bts), "sign": SIGN[_fl(bts / 30) % 12], "pos": posStr(bts)},
        "vara": WEEKDAY[wd], "varaLord": KEYS[DAY_LORD[wd]], "sunrise": None if sunrise is None else isoMin(sunrise), "dayBirth": dayBirth,
        "hora": None if hoursSince is None else _fl(hoursSince) + 1, "horaLord": None if horaLord is None else KEYS[horaLord],
        "moonNakshatra": nakJson(lon[1], True), "yoga": None, "karana": None,
    }
    HL = None; GL = None
    if sunrise is not None and hoursSince is not None:
        ss = sidAt(position("sun", sunrise)["lon"], ttFromUt(sunrise))
        HL = norm360(ss + 30 * hoursSince); GL = norm360(ss + 75 * hoursSince)

    def linkedTo(p, s): return p in lordsOf(s) or sg[p] == s or rasiAsp(sg[p], s)
    yogada = []; mahaYogada = []
    if HL is not None and GL is not None:
        gs = _fl(GL / 30) % 12; hs = _fl(HL / 30) % 12
        for p in range(9):
            if linkedTo(p, L) and linkedTo(p, gs):
                yogada.append(KEYS[p])
                if linkedTo(p, hs):
                    mahaYogada.append(KEYS[p])

    def lagnaPt(x): return None if x is None else {"lon": r4(x), "sign": SIGN[_fl(x / 30) % 12], "pos": posStr(x)}
    vargas = []
    for D in o["vargas"]:
        vs = vsg[D]; g = {}
        for p in range(9):
            g[KEYS[p]] = SIGN[vs[p]]
        lo, hi = partBounds(D, L, ascDeg)

        def cross(target):
            t = jdUt
            for i in range(8):
                v = norm180(ascSid(t + 1 / 1440) - ascSid(t - 1 / 1440)) * 720
                if not (v > 0):
                    return None
                t += norm180(target - ascSid(t)) / v
                if abs(t - jdUt) > 1:
                    return None
            return t
        tPrev = cross(30 * L + lo); tNext = cross(30 * L + hi)
        vc = vch(D)
        ar = []
        if D <= 24:
            for n in range(1, 13):
                ar.append(SIGN[arudhaOf(vc, (vL[D] + n - 1) % 12)])
        out = {"division": D, "name": f"D-{D}", "title": VARGA_NAME[D], "unsourced": D not in VARGAS_SOURCED, "lagna": SIGN[vL[D]], "grahas": g,
               "lagnaSinceMin": None if tPrev is None else r2((jdUt - tPrev) * 1440), "lagnaUntilMin": None if tNext is None else r2((tNext - jdUt) * 1440), "arudhas": ar if D <= 24 else None}
        if D == 10:
            dk = {}
            for p in range(9):
                k = min(9, _fl(dg[p] / 3)); dk[KEYS[p]] = DIKPALA[k if sg[p] % 2 == 0 else 9 - k]
            out["deities"] = dk
        vargas.append(out)
    close = []
    for i in range(len(kc) - 1):
        if effDeg(C, kc[i]) - effDeg(C, kc[i + 1]) < 1 / 60:
            close.append([KEYS[kc[i]], KEYS[kc[i + 1]]])

    def signOcc(vs, s): return [KEYS[p] for p in range(9) if vs[p] == s]
    KL = d9[AK]; twelfth = (KL + 11) % 12
    C9 = vch(9)
    ista = -1

    def rank(q): return 2 if isEx(q, twelfth) else 1 if twelfth in OWN[q] else 0
    BEN = [4, 5, 3, 1]
    for p in range(9):
        if d9[p] != twelfth:
            continue
        if ista < 0:
            ista = p; continue
        if rank(p) != rank(ista):
            if rank(p) > rank(ista):
                ista = p
            continue
        if effDeg(C, p) != effDeg(C, ista):
            if effDeg(C, p) > effDeg(C, ista):
                ista = p
            continue
        bp = BEN.index(p) if p in BEN else -1; bi = BEN.index(ista) if ista in BEN else -1
        if bp >= 0 and (bi < 0 or bp < bi):
            ista = p
    istaEmpty = ista < 0
    if istaEmpty:
        ista = coLord(C9, twelfth)

    def aspOf(vs, s): return [KEYS[p] for p in range(9) if rasiAsp(vs[p], s)]
    d20 = vsg[20]; L20 = vL[20]
    karakas = {
        "scheme": o["karakas"], "chara": [{"karaka": kNames[i], "planet": KEYS[p], "deg": r4(effDeg(C, p))} for i, p in enumerate(kc)], "closePairs": close,
        "sthira": {"father": KEYS[strongerPlanet(C, 0, 5)], "mother": KEYS[strongerPlanet(C, 1, 2)], "youngerSiblings": "mars", "maternalRelatives": "mercury", "wife": "venus", "husbandAndChildren": "jupiter", "elderSiblings": "saturn"},
        "karakamsa": SIGN[KL], "istaDevata": {"sign": SIGN[twelfth], "occupants": signOcc(d9, twelfth), "planet": KEYS[ista], "byLord": istaEmpty, "aspecting": aspOf(d9, twelfth)},
        "dharmaDevata": {"sign": SIGN[(KL + 8) % 12], "occupants": signOcc(d9, (KL + 8) % 12)},
        "palanaDevata": {"sign": SIGN[(d9[AmK] + 5) % 12], "occupants": signOcc(d9, (d9[AmK] + 5) % 12)},
        "guruDevata": {"sign": SIGN[d9[BK]], "occupants": signOcc(d9, d9[BK]), "aspecting": aspOf(d9, d9[BK])},
        "kulaDevata": {"sign": SIGN[(L20 + 1) % 12], "occupants": signOcc(d20, (L20 + 1) % 12)},
        "gramaDevata": {"sign": SIGN[(L20 + 3) % 12], "occupants": signOcc(d20, (L20 + 3) % 12)},
    }
    AN = ["AL", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A11", "UL"]
    bhavaAr = []
    for n in range(1, 13):
        h = (L + n - 1) % 12; lord = coLord(C, h); ls = sg[lord]; M = LORD[ls]
        alt_ = None
        if M != lord and sg[M] in OWN[lord]:
            alt_ = SIGN[arudhaFrom(h, sg[M])]
        bhavaAr.append({"name": AN[n - 1], "house": n, "sign": SIGN[AR[n - 1]], "houseFromLagna": m12(AR[n - 1] - L) + 1, "lord": KEYS[lord], "parivartanaAlt": alt_})
    grahaAr = []
    for p in range(9):
        s = strongerSign(C, OWN[p][0], OWN[p][1]) if len(OWN[p]) == 2 else OWN[p][0]
        a = m12(s + m12(s - sg[p]))
        if a == s or a == (s + 6) % 12:
            a = (a + 9) % 12
        grahaAr.append({"planet": KEYS[p], "sign": SIGN[a], "house": m12(a - L) + 1})

    def natOf(ps):
        b = 0; m = 0
        for p in ps:
            if malefic[p]:
                m += 1
            else:
                b += 1
        return "empty" if b + m == 0 else "benefic" if m == 0 else "malefic" if b == 0 else "mixed"

    def occIdx(s): return [p for p in range(9) if sg[p] == s]
    n3 = natOf(occIdx((AL + 2) % 12)); n6 = natOf(occIdx((AL + 5) % 12))
    verdict = ("materialist: bold, finishes" if n3 == "malefic" and n6 == "malefic" else "saintly" if n3 == "benefic" and n6 == "benefic" else
               "initiative without execution" if n3 == "malefic" and n6 == "benefic" else "slow to start, will finish" if n3 == "benefic" and n6 == "malefic" else "judge by the signs, their lords and rasi aspects")
    arudhas = {"bhava": bhavaAr, "graha": grahaAr, "alAttitude": {"third": SIGN[(AL + 2) % 12], "thirdOccupants": n3, "sixth": SIGN[(AL + 5) % 12], "sixthOccupants": n6, "verdict": verdict}}
    drishti = []
    for p in range(9):
        gs = aspSigns(p, sg[p]); gp = []; rp = []
        for q in range(9):
            if q == p:
                continue
            if sg[q] in gs:
                gp.append(KEYS[q])
            if rasiAsp(sg[p], sg[q]):
                rp.append(KEYS[q])
        drishti.append({"planet": KEYS[p], "grahaSigns": [SIGN[s] for s in gs], "grahaPlanets": gp, "rasiSigns": [SIGN[s] for s in range(12) if rasiAsp(sg[p], s)], "rasiPlanets": rp})
    ARG = [[2, 12, 0], [4, 10, 0], [11, 3, 0], [5, 0, 1]] if o["argala"] == "pvr" else [[2, 12, 0], [4, 10, 0], [11, 3, 0], [5, 9, 1], [8, 6, 1], [7, 1, 2]]
    KIND = ["primary", "secondary", "seventh"]
    argala = []
    for n in range(1, 13):
        A = (L + n - 1) % 12

        def at(h):
            r = []
            for p in range(9):
                hp = m12(sg[p] - A) + 1
                if p == 8:
                    hp = 12 if m12(14 - hp) == 0 else m12(14 - hp)
                if hp == h:
                    r.append(p)
            return r
        lst_ = []
        bandhana = False
        for h, ob, kd in ARG:
            ap = at(h)
            if len(ap) == 0:
                continue
            op = at(ob) if ob else []
            status = "stands" if not ob else "stands" if len(ap) > len(op) else "obstructed" if len(ap) < len(op) else "tie"
            ma = 0; mo = 0
            for p in ap:
                if malefic[p]:
                    ma += 1
            for p in op:
                if malefic[p]:
                    mo += 1
            if ma > 0 and ma == mo:
                bandhana = True
            nn = natOf(ap)
            lst_.append({"fromHouse": h, "kind": KIND[kd], "planets": [KEYS[p] for p in ap], "nature": "shubha" if nn == "benefic" else "papa" if nn == "malefic" else "mixed",
                         "obstructedFrom": ob or None, "obstructors": [KEYS[p] for p in op], "status": status})
        m3 = [p for p in at(3) if malefic[p]]
        if (len(m3) >= 2) if o["argala"] == "pvr" else (len(m3) >= 1):
            lst_.append({"fromHouse": 3, "kind": "malefics in the 3rd", "planets": [KEYS[p] for p in m3], "nature": "papa" if o["argala"] == "pvr" else "shubha", "obstructedFrom": None, "obstructors": [], "status": "unobstructable"})
        argala.append({"house": n, "sign": SIGN[A], "argalas": lst_, "bandhana": bandhana})
    # ---- yogas
    Y = []

    def add(name, planets, detail, source): Y.append({"name": name, "planets": [KEYS[p] for p in planets], "detail": detail, "source": source})
    KEN = [1, 4, 7, 10]; TRI = [1, 5, 9]; DUS = [6, 8, 12]

    def owned(p): return [n for n in range(1, 13) if hl(n) == p]
    def kenFrom(a, b): return m12(sg[b] - sg[a]) in (0, 3, 6, 9)
    def TIMING(h): return "youth" if h in (2, 4, 8, 10) else "middle age" if h in (5, 6, 11, 12) else "old age"
    def jn(a, sep): return sep.join(js_str(x) for x in a)
    for a in range(7):
        for b in range(a + 1, 7):
            oa = owned(a); ob = owned(b)
            ka = any(h in KEN for h in oa); ta = any(h in TRI for h in oa); kb = any(h in KEN for h in ob); tb = any(h in TRI for h in ob)
            if not ((ka and tb) or (ta and kb)):
                continue
            lk = linkKinds(a, b)
            if len(lk) == 0:
                continue
            ha = house(a); hb = house(b)
            full = (ha in KEN or ha in TRI) and (hb in KEN or hb in TRI)
            tm = TIMING(ha) if TIMING(ha) == TIMING(hb) else f"{TIMING(ha)} / {TIMING(hb)}"
            add("Raja yoga", [a, b], f"lords of {jn(oa, ',')} and {jn(ob, ',')} by {', '.join(lk)}; {'both in kendras/trikonas' if full else 'partial'}; fructifies in {tm}{'; an 8th lord takes part (weaker)' if 8 in oa or 8 in ob else ''}", "PVR PDF 14, 25; KOCH PDF 198–201")
    for p in range(7):
        ow = owned(p)
        if any(h in (4, 7, 10) for h in ow) and any(h in (5, 9) for h in ow):
            add("Yogakaraka", [p], f"owns houses {jn(ow, ',')}", "PVR PDF 25")
    a = hl(1); b = hl(5)
    if sg[a] == sg[b] or (sg[a] in OWN[b] and sg[b] in OWN[a]):
        add("Maharaja yoga", [a, b], f"lords of 1 and 5 {'conjoined' if sg[a] == sg[b] else 'in parivartana'}{' in the 1st/5th (strongest)' if house(a) in (1, 5) else ''}", "PVR PDF 25; KOCH PDF 64–66")
    if PK >= 0 and house(AK) in (1, 5) and house(PK) in (1, 5):
        add("Maharaja yoga", [AK, PK], "AK and PK in the 1st/5th", "KOCH PDF 64–66")
    a = hl(9); b = hl(10)
    if a != b:
        lk = linkKinds(a, b)
        if len(lk):
            add("Dharma-karmadhipati yoga", [a, b], f"lords of 9 and 10 by {', '.join(lk)}", "PVR PDF 25; KOCH PDF 178")
    l1 = hl(1); l9 = hl(9); v = []
    if l1 != l9 and len(linkKinds(l1, l9)):
        v.append("a: lords of 1 and 9 linked")
    if (house(l9) in KEN or house(l9) in TRI) and (dign[l9] == "own" or dign[l9] == "exalted" or dign[l9] == "moolatrikona") and strong(l1):
        v.append("b: 9th lord strong in a kendra/trikona, strong lagna lord")
    if strong(5) and strong(l9) and (house(5) in KEN or house(5) in TRI) and (house(l9) in KEN or house(l9) in TRI):
        v.append("c: Venus and the 9th lord strong in kendras/trikonas")
    if len(v):
        add("Lakshmi yoga", [l1, l9], "; ".join(v), "KOCH PDF 178–179")
    if kenFrom(1, 4):
        add("Gaja-kesari yoga", [1, 4], "Moon and Jupiter conjoined" if sg[1] == sg[4] else "Jupiter in a kendra from the Moon", "PVR PDF 26; KOCH PDF 184")
    if sg[1] == sg[2] or m12(sg[2] - sg[1]) == 6:
        add("Chandra-mangala yoga", [1, 2], "conjoined" if sg[1] == sg[2] else "mutual 7th", "PVR PDF 37")
    if sg[4] == sg[2] or m12(sg[2] - sg[4]) == 6:
        add("Guru-mangala yoga", [4, 2], "conjoined" if sg[4] == sg[2] else "mutual 7th", "KOCH PDF 184; PVR PDF 81")
    if sg[0] == sg[3]:
        add("Budha-aditya yoga", [0, 3], f"Sun and Mercury {js_str(r2(separation(lon[0], lon[3])))}° apart (closer is stronger)", "PVR PDF 54")
    for p, nm in [[2, "Ruchaka"], [3, "Bhadra"], [4, "Hamsa"], [5, "Malavya"], [6, "Sasa"]]:
        if house(p) in KEN and strong(p):
            add(f"{nm} yoga (maha-purusha)", [p], f"{dign[p]} in house {house(p)}", "PVR PDF 28, 58; KOCH Table 5.1")
    for p in range(7):
        if dign[p] != "debilitated":
            continue
        t = []; d = LORD[sg[p]]
        if house(d) in KEN:
            t.append(f"dispositor {KEYS[d]} in a kendra")
        for q in range(7):
            if EXALT[q] == sg[p] and house(q) in KEN:
                t.append(f"{KEYS[q]} (exalted in this sign) in a kendra")
        if p >= 2 and speed[p] < 0:
            t.append("retrograde")
        if len(t):
            add("Neecha-bhanga", [p], "; ".join(t) + " (partial test set)", "PVR PDF 26, 30")
    for h in DUS:
        p = hl(h)
        if house(p) == h:
            add("Harsha yoga" if h == 6 else "Sarala yoga" if h == 8 else "Vimala yoga", [p], f"lord of {h} in {h}", "PVR PDF 39, 54")
        if house(p) not in DUS:
            continue
        ok = True
        for q in range(7):
            if q != p and sg[q] == sg[p] and not any(x in DUS for x in owned(q)):
                ok = False
        if ok:
            add("Vipareeta raja yoga", [p], f"lord of {h} in house {house(p)}, joined only by dusthana lords", "PVR PDF 27, 35; KOCH PDF 182")
    a = hl(5); b = hl(6)
    if a != b and (sg[a] == sg[b] or (gAspects(a, sg[b]) and gAspects(b, sg[a]))) and strong(hl(1)):
        add("Sankha yoga", [a, b], "lords of 5 and 6 linked, strong lagna lord", "KOCH PDF 179; PVR PDF 85")
    if house(hl(5)) == 9 and house(hl(9)) == 10 and house(hl(10)) == 5:
        add("Siva yoga", [hl(5), hl(9), hl(10)], "5L in 9, 9L in 10, 10L in 5", "KOCH PDF 180")
    n9 = LORD[d9[hl(9)]]
    if house(hl(9)) == 2 and house(hl(10)) == 2 and house(n9) == 2:
        add("Vishnu yoga", [hl(9), hl(10), n9], "9L, 10L and the 9L's navamsa dispositor in the 2nd", "KOCH PDF 180")
    n10 = LORD[d9[hl(10)]]
    if isEx(n10, sg[n10]) and house(n10) == 10 and house(hl(1)) == 10:
        add("Gouri yoga", [n10, hl(1)], "10L's navamsa dispositor exalted with the lagna lord in the 10th", "KOCH PDF 179")
    if kenFrom(hl(9), 4) and kenFrom(hl(11), 5) and (kenFrom(hl(1), 3) or kenFrom(hl(10), 3)):
        add("Brahma yoga (b)", [4, 5, 3], "Ju in a kendra from 9L, Ve from 11L, Me from 1L or 10L", "KOCH PDF 181")
    vs = []
    for D in [1, 9, 20]:
        ok = all((m12(vsg[D][p] - vL[D]) + 1) in (1, 2, 4, 5, 7, 9, 10) for p in [4, 5, 3])
        if ok:
            vs.append(f"D-{D}")
    if len(vs):
        add("Sarasvati yoga", [4, 5, 3], f"Ju, Ve, Me in kendras, trikonas or the 2nd in {', '.join(vs)}", "KOCH PDF 183")
    if kenFrom(hl(1), 4) and kenFrom(hl(1), 5) and strong(hl(9)):
        add("Bheri yoga", [4, 5], "Ju and Ve in kendras from the lagna lord, strong 9L", "KOCH PDF 183")
    skar = any(h in (4, 7, 10) for h in owned(6)) and any(h in (5, 9) for h in owned(6))
    if kenFrom(6, 4) and kenFrom(6, 5) and (skar or dign[6] == "exalted"):
        add("Amsavatara yoga", [4, 5, 6], f"Ju and Ve in kendras from Saturn ({'yogakaraka' if skar else 'exalted'})", "KOCH PDF 183")
    if house(4) in (2, 5) and all(sg[p] == sg[4] or gAspects(p, sg[4]) for p in [5, 3]):
        add("Kalanidhi yoga", [4, 5, 3], f"Jupiter in the {'2nd' if house(4) == 2 else '5th'} with or aspected by Ve and Me", "KOCH PDF 183")
    l9 = hl(9); v = []
    for h in [2, 5]:
        nd_ = LORD[d9[hl(h)]]
        if nd_ != l9 and sg[nd_] == sg[l9]:
            v.append(h)
    if len(v):
        add("Bharati yoga", [l9], f"navamsa dispositor of the {jn(v, ' and ')} lord joins the 9L", "KOCH PDF 184")
    l1 = hl(1); dd = LORD[sg[LORD[sg[l1]]]]; nd_ = LORD[d9[l1]]; dn = LORD[d9[nd_]]; C9L = vL[9]
    kt1 = house(dd) in KEN or house(dd) in TRI; og1 = strong(dd)
    h9 = m12(d9[dn] - C9L) + 1; kt2 = h9 in KEN or h9 in TRI; og2 = isEx(dn, d9[dn]) or d9[dn] in OWN[dn]
    v = []
    if kt1 or og1:
        v.append(f"D-1: {KEYS[dd]} {'in a kendra/trikona and own/exalted (maximum)' if kt1 and og1 else 'in a kendra/trikona' if kt1 else 'own/exalted'}")
    if kt2 or og2:
        v.append(f"D-9: {KEYS[dn]} {'in a kendra/trikona and own/exalted (maximum)' if kt2 and og2 else 'in a kendra/trikona' if kt2 else 'own/exalted'}")
    if len(v):
        add("Parijata yoga", [dd, dn], "; ".join(v), "KOCH PDF 185")
    refs = [["lagna", L], ["AL", AL], ["AK", sg[AK]], ["paka lagna", sg[hl(1)]]]
    v = []
    for nm, R in refs:
        l1_ = LORD[R]; l3 = LORD[(R + 2) % 12]; l6 = LORD[(R + 5) % 12]; l5 = LORD[(R + 4) % 12]

        def hr(p, R=R): return m12(sg[p] - R) + 1
        if hr(l1_) in (3, 6) or (l1_ != l3 and sg[l1_] == sg[l3]) or (l1_ != l6 and sg[l1_] == sg[l6]) or hr(l3) == 1 or hr(l6) == 1 or (l5 != l3 and sg[l5] == sg[l3]) or (l5 != l6 and sg[l5] == sg[l6]):
            v.append(nm)
    if len(v):
        add("Dhimantah yoga", [], f"from {', '.join(v)}", "KOCH PDF 187–190")
    if _fl(dg[1] / 10) == sg[1] % 3 and kenFrom(1, 3):
        add("Sarada yoga", [1, 3], f"Moon in drekkana {_fl(dg[1] / 10) + 1} of a {['movable', 'fixed', 'dual'][sg[1] % 3]} sign, Mercury in a kendra from it", "KOCH PDF 190")
    if dign[hl(10)] == "exalted" and dign[hl(6)] == "debilitated" and dign[hl(1)] != "debilitated":
        add("Jaya yoga", [hl(10), hl(6)], "10L exalted, 6L debilitated (lagna lord's strength not graded)", "PVR PDF 37, 71, 76")
    np_ = 9 if o["malika"] == "nodes" else 7
    occ1 = []
    for s in range(12):
        f = False
        for p in range(np_):
            if sg[p] == s:
                f = True
        occ1.append(f)
    for s in range(12):
        if not occ1[s] or occ1[(s + 11) % 12]:
            continue
        n = 0
        while n < 12 and occ1[(s + n) % 12]:
            n += 1
        if n >= 4:
            ps = []
            for k in range(n):
                for p in range(np_):
                    if sg[p] == (s + k) % 12:
                        ps.append(p)
            add("Graha-malika yoga", ps, f"{n} consecutive signs from house {m12(s - L) + 1} to {m12(s + n - 1 - L) + 1}{' (nodes counted)' if o['malika'] == 'nodes' else ''}", "PVR PDF 23, 54")
    mk = 0; bk = 0
    for p in range(9):
        if house(p) in KEN:
            if p == 0 or p == 2 or p >= 6:
                mk += 1
            if p == 3 or p == 4 or p == 5:
                bk += 1
    if mk >= 3:
        add("Sarpa yoga", [], f"{mk} malefics in kendras", "PVR PDF 54")
    if bk >= 3:
        add("Mala yoga", [3, 4, 5], "Me, Ju and Ve in kendras", "PVR PDF 54")
    toRa = 0; toKe = 0; conj = 0; juKe = False; other = False
    arc = norm360(lon[7] - lon[8])
    for p in range(7):
        if sg[p] == sg[7] or sg[p] == sg[8]:
            conj += 1
            if p == 4 and sg[p] == sg[8]:
                juKe = True
            else:
                other = True
            continue
        if norm360(lon[p] - lon[8]) < arc:
            toRa += 1
        else:
            toKe += 1
    lag = norm360(asc - lon[8]) < arc
    if toKe == 0 and toRa > 0:
        add("Kala-sarpa yoga (broken)" if conj else "Kala-sarpa yoga", [7, 8], f"all planets between Ketu and Rahu, moving toward Rahu; lagna {'inside' if lag else 'outside (weaker)'}{'; broken by a planet with a node: acts to about 45' if conj else ''}", "KOCH PDF 196–197; PVR PDF 54")
    if toRa == 0 and toKe > 0:
        add("Maha-padma yoga" if juKe and not other else "Kala-amrita yoga (broken)" if conj else "Kala-amrita yoga", [7, 8],
            f"all planets between Rahu and Ketu, moving toward Ketu; lagna {'inside' if not lag else 'outside (weaker)'}{'; Jupiter alone with Ketu: spiritual acceleration from 46' if juKe and not other else '; broken by a planet with a node: acts to about 46' if conj else ''}", "KOCH PDF 196–197; PVR PDF 54")
    for x in [7, 8]:
        h = house(x); w = []
        for n in (TRI if h in KEN else []):
            if sg[hl(n)] == sg[x] and hl(n) not in w:
                w.append(hl(n))
        for n in (KEN if h in (5, 9) else []):
            if sg[hl(n)] == sg[x] and hl(n) not in w:
                w.append(hl(n))
        if len(w):
            add("Chaya-graha raja yoga", [x] + w, f"{KEYS[x]} in house {h} with a {'trikona' if h in KEN else 'kendra'} lord", "KOCH PDF 198")
    if sg[4] == sg[7]:
        dj = dignityOf(4, d9[4], 0)
        add("Guru-chandala yoga", [4, 7], f"Jupiter with Rahu; Jupiter {dj if dj is not None else 'neither strong nor debilitated'} in D-9", "KOCH PDF 185; PVR PDF 60")
    if gAspects(6, sg[4]) and gAspects(2, sg[4]):
        add("Guru-sapa (Brahma-sapa)", [6, 2, 4], "Saturn and Mars both aspect Jupiter", "KOCH PDF 185–186")
    if gAspects(7, sg[4]) and gAspects(2, sg[4]):
        add("Sarpa-sapa", [7, 2, 4], "Rahu and Mars both aspect Jupiter", "KOCH PDF 186")

    def aff(s, x):
        for q in [2, 6, 7, 8]:
            if q != x and (sg[q] == s or gAspects(q, s)):
                return True
        return False
    for nm, k, h in [["wife", 5, 7], ["mother", 1, 4], ["father", 0, 9], ["maternal uncle", 3, 6]]:
        hs_ = (L + h - 1) % 12; l = hl(h)
        if aff(sg[k], k) and aff(hs_, -1) and aff(sg[l], l):
            add(f"Curse of the {nm} (sapa)", [k, l], f"karaka, house {h} and its lord afflicted by Ma/Sa/Ra/Ke", "PVR PDF 16, 46 (flag)")
    kr = 0
    for q in [0, 2, 6, 7]:
        if gAspects(q, sg[4]):
            kr += 1
    if kr >= 2:
        add("Curse of a Brahmana (sapa)", [4], f"{kr} malefics aspect Jupiter", "PVR PDF 16, 46 (flag)")
    vs = []

    def tok(a, b): return a == b or m12(a - b) in (4, 6, 8) or rasiAsp(a, b)
    for D in [1, 9, 3, 20]:
        w = vsg[D]
        if tok(w[5], w[6]) and tok(w[5], w[8]) and tok(w[6], w[8]):
            vs.append(f"D-{D}")
    if len(vs):
        add("Tapasvi yoga", [5, 6, 8], f"Ve, Sa, Ke mutually linked in {', '.join(vs)}{' (full)' if 'D-1' in vs and 'D-9' in vs else ''}", "KOCH PDF 172–173; PVR PDF 26")
    v = []; ml = LORD[sg[1]]
    only = gAspects(6, sg[ml]) and ml != 6
    for q in range(9):
        if q != 6 and q != ml and gAspects(q, sg[ml]):
            only = False
    if only:
        v.append("a: Moon-sign lord aspected only by Saturn")
    if (d9[1] == 0 or d9[1] == 7) and gAspects(6, sg[1]):
        v.append("b: Moon in a Mars navamsa aspected by Saturn")
    if (vsg[3][1] == 0 or vsg[3][1] == 7) and gAspects(6, sg[1]) and gAspects(2, sg[1]):
        v.append("b: Moon in a Mars drekkana aspected by Ma and Sa")
    for D in [1, 9, 3, 20]:
        vc = vch(D); al = arudhaOf(vc, vL[D])
        if vc["sg"][1] == vc["sg"][6] and (vc["sg"][1] == al or rasiAsp(vc["sg"][1], al)):
            v.append(f"c: Moon and Saturn together on the AL in D-{D}")
    if all(gAspects(q, sg[1]) for q in [0, 2, 3, 4, 5, 6]):
        v.append("d: all planets aspect the Moon")

    def bySa(s): return sg[6] == s or gAspects(6, s)
    if house(4) == 9 and bySa(sg[1]) and bySa(sg[4]) and bySa(L):
        v.append("e: Jupiter in the 9th, Moon, Jupiter and lagna under Saturn")
    if (sg[1] == 9 or sg[1] == 10) and sg[6] == 3:
        v.append("f: Moon in Saturn's sign in exchange with Saturn")
    if (d9[1] == 9 or d9[1] == 10) and d9[6] == 3:
        v.append("f: Moon in Saturn's navamsa in exchange with Saturn (D-9)")
    if ml == 6 and LORD[sg[6]] != 6 and len(linkKinds(6, LORD[sg[6]])):
        v.append("g: Saturn as Moon-sign lord linked to its dispositor")
    if house(hl(10)) in KEN and occ(C, sg[hl(10)]) >= 5:
        v.append("i: 10L with four other planets in a kendra")
    if len(v):
        add("Parivraja yoga", [], "; ".join(v), "KOCH PDF 171–172")
    ok = True; cov3 = False; cov6 = False
    for p in range(9):
        for s, k in [[(AL + 2) % 12, 3], [(AL + 5) % 12, 6]]:
            if sg[p] == s and malefic[p]:
                ok = False
            if not malefic[p] and (sg[p] == s or rasiAsp(sg[p], s)):
                if k == 3:
                    cov3 = True
                else:
                    cov6 = True
    if ok and cov3 and cov6:
        add("Sadhu yoga", [], "benefics in or aspecting the 3rd and 6th from AL, no malefic there", "KOCH PDF 175; PVR PDF 31")
    la = coLord(C, AL); lu = coLord(C, UL)
    if AL == UL or (la != lu and sg[la] == sg[lu]):
        add("Raja-brashta yoga", [la, lu], "AL and UL in the same sign" if AL == UL else "AL lord with UL lord", "KOCH PDF 159")
    if AR[5] == L and AR[7] == L:
        add("A6 and A8 in the lagna", [], "shortened life or disease (flag)", "KOCH PDF 159")
    for D in [1, 9]:
        w = vsg[D]
        if PK >= 0 and w[AK] == w[PK]:
            add("AK and PK together", [AK, PK], f"in D-{D}{', in the 1st/5th' if (m12(w[AK] - vL[D]) + 1) in (1, 5) else ''}", "PVR PDF 42; KOCH PDF 64")
        if w[AK] == w[PiK]:
            add("AK and PiK together", [AK, PiK], f"in D-{D}", "PVR PDF 42")
    if (AmK != hl(10) and sg[AmK] == sg[hl(10)]) or (AmK <= 6 and sg[AmK] in OWN[AmK]):
        add("Raja-sambandha yoga", [AmK, hl(10)], "AmK with the 10th lord" if sg[AmK] == sg[hl(10)] and AmK != hl(10) else "AmK in its own sign", "PVR PDF 81")
    if house(AK) in (1, 3, 7, 9):
        add("Viparita-ayur yoga", [AK], f"AK in house {house(AK)}{'; nullified: Jupiter on the lagna' if sg[4] == L or gAspects(4, L) else ''}", "KOCH PDF 199–200")
    # ---- conditional dashas
    d2L = vargaSign(2, asc); shukla = tn < 15
    cond = [{"name": nm, "years": yrs, "applies": ap, "condition": cd} for nm, yrs, ap, cd in [
        ["Dwisaptati-sama", 72, house(hl(7)) == 1 or house(hl(1)) == 7, "7th lord in the lagna or lagna lord in the 7th"],
        ["Shashti-hayani", 60, house(0) == 1, "Sun in the lagna"],
        ["Satabdika", 100, vL[9] == L, "lagna vargottama"],
        ["Shat-trimsa-sama", 36, d2L == 4 if dayBirth else d2L == 3, "day birth in the Sun's hora or night birth in the Moon's hora (D-2 lagna)"],
        ["Ashtottari", 108, (dayBirth != shukla) and house(7) in (1, 4, 5, 7, 9, 10), "day birth in krishna or night birth in shukla paksha, Rahu in a kendra/trikona from the lagna"],
        ["Dwadashottari", 116, vL[9] == 1 or vL[9] == 6, "lagna in a Venus navamsa"],
        ["Chaturaseeti-sama", 84, house(hl(10)) == 10, "10th lord in the 10th"],
        ["Shodashottari", None, d2L == 4 if shukla else d2L == 3, "lagna in the Moon's hora in krishna or the Sun's hora in shukla paksha"],
        ["Panchottari", None, None, "lagna Cancer in D-1 and D-12 (needs D-12: not computed)"],
    ]]
    # ---- dasas
    window = [o["from"], o["to"]] if o["from"] is not None and o["to"] is not None else None
    daysOf = 0 if o["yearLength"] == "sun" else float(o["yearLength"])
    sun0 = lon[0]

    def sunYearJd(y):
        t = jdUt + y * 365.256363
        target = norm360(sun0 + 360 * (y - _m.floor(y)))
        for i in range(6):
            tt = ttFromUt(t); t += norm180(target - sidAt(lonAt("sun", tt), tt)) / 0.9856091
        return t

    def vJd(y): return jdUt + y * daysOf if daysOf else sunYearJd(y)
    def rJd(y): return sunYearJd(y) if o["rasiYearLength"] == "sun" else jdUt + y * 365.25
    def overlaps(a, b): return window is None or (a < window[1] and b > window[0])
    seedLon = lon[1]
    if o["seed"] == "lagna":
        seedLon = asc
    elif o["seed"] == "sun":
        seedLon = lon[0]
    elif o["seed"] == "utpanna":
        seedLon = norm360(lon[1] + 160 / 3)
    sn = _fl(seedLon * 3 / 40)
    if sn > 26:
        sn = 26
    sf = js_round((seedLon - sn * 40 / 3) * 3 / 40 * 1e9) / 1e9; l0 = V_ORDER[sn % 9]

    def subs(lord, start, ln0):
        r = []; s = start; i0 = V_ORDER.index(lord)
        for k in range(9):
            l = V_ORDER[(i0 + k) % 9]; ln = ln0 * V_YEARS[l] / 120
            r.append({"lord": l, "start": s, "len": ln, "sub": []}); s += ln
        return r

    def build(nd0, depth):
        if depth < o["levels"]:
            nd0["sub"] = subs(nd0["lord"], nd0["start"], nd0["len"])
            for q in nd0["sub"]:
                build(q, depth + 1)
        return nd0
    MDs = []
    s = -V_YEARS[l0] * sf; i0 = V_ORDER.index(l0)
    for k in range(9):
        l = V_ORDER[(i0 + k) % 9]; MDs.append(build({"lord": l, "start": s, "len": V_YEARS[l], "sub": []}, 1)); s += V_YEARS[l]

    def arName(s): return [AN[n] for n in range(12) if AR[n] == s]

    def vJson(nd2, depth, parent):
        a = vJd(nd2["start"]); b = vJd(nd2["start"] + nd2["len"])
        if not overlaps(a, b):
            return None
        out = {"lord": KEYS[nd2["lord"]], "start": isoMin(a), "end": isoMin(b), "years": r4(nd2["len"])}
        if depth == 2:
            bh = m12(sg[nd2["lord"]] + m12(sg[nd2["lord"]] - sg[parent]))
            out["bhoga"] = {"sign": SIGN[bh], "house": m12(bh - L) + 1}
            out["lordWithArudhas"] = arName(sg[nd2["lord"]])
        if len(nd2["sub"]):
            ss = []
            for c in nd2["sub"]:
                j = vJson(c, depth + 1, nd2["lord"])
                if j:
                    ss.append(j)
            out["sub"] = ss
        return out
    exch = []
    for s in range(12):
        ps = occIdx(s)
        if len(ps) >= 3:
            exch.append({"sign": SIGN[s], "planets": [KEYS[p] for p in ps]})
    vims = None
    if "vimshottari" in o["dasas"]:
        vims = {"seed": o["seed"], "seedNakshatra": NAK[sn], "lord": KEYS[l0], "elapsed": r4(sf), "balanceYears": r4(V_YEARS[l0] * (1 - sf)), "yearLength": o["yearLength"], "levels": o["levels"],
                "periods": [x for x in (vJson(m, 1, -1) for m in MDs) if x is not None], "resultExchange": exch,
                "resultExchangeNote": "signs with 3+ planets: the most benefic gives the most malefic's results and vice versa (PVR PDF 51, 57, 100); dates unchanged"}
    comp = o["lifespan"] / 120

    def saKe(s, fwd):
        sat = sg[6] == s; ket = sg[8] == s
        if sat and ket:
            return (True if dg[6] > 30 - dg[8] else not fwd) if o["saKe"] == "degrees" else (True if s % 2 == 1 else fwd)
        if sat:
            return True
        if ket:
            return not fwd
        return fwd

    def adOrder(s):
        st = strongerSign(C, s, (s + 6) % 12); a0 = sg[coLord(C, st)]
        return a0, saKe(st, a0 % 2 == 0)

    def rasiSeq(signs):
        out = []; y = 0
        for cy in (1, 2):
            for s in signs:
                p1 = periodYears(C, s, coLord(C, s)); yy = (p1 if cy == 1 else 12 - p1) * comp
                out.append({"sign": s, "years": yy, "cycle": cy, "start": y}); y += yy
        return out

    def rasiJson(seq, kind, s0):
        res = []
        for d in seq:
            a = rJd(d["start"]); b = rJd(d["start"] + d["years"])
            if not overlaps(a, b):
                continue
            lordP = coLord(C, d["sign"]); aoS, aoF = adOrder(d["sign"])
            sev = occ(C, (d["sign"] + 6) % 12) > occ(C, d["sign"])
            out = {"sign": SIGN[d["sign"]], "house": m12(d["sign"] - L) + 1, "years": r4(d["years"]), "cycle": d["cycle"], "start": isoMin(a), "end": isoMin(b),
                   "lord": KEYS[lordP], "paka": SIGN[sg[lordP]], "bhoga": SIGN[arudhaOf(C, d["sign"])], "jiva": SIGN[m12(d["sign"] + d["sign"] - L)], "readFrom7th": sev,
                   "arudhasHere": arName(d["sign"]), "antardasaStart": SIGN[aoS], "antardasaForward": aoF}
            if kind == "narayana":
                out["progressedLagna"] = SIGN[d["sign"] if s0 == L else (d["sign"] + 6) % 12]
                slot = ["", "", ""]; ls = sg[lordP]
                slot[0 if RISING[d["sign"]] == 0 else 2 if RISING[d["sign"]] == 2 else 1] = "sign"
                if RISING[ls] == 2:
                    for k in (2, 1, 0):
                        if not slot[k]:
                            slot[k] = "lord"; break
                else:
                    for k in (0, 1, 2):
                        if not slot[k]:
                            slot[k] = "lord"; break
                for k in range(3):
                    if not slot[k]:
                        slot[k] = "associations"
                asn = []
                for p in range(9):
                    if sg[p] == d["sign"] or rasiAsp(sg[p], d["sign"]):
                        i = len(asn); asn.append(p)
                        while i > 0 and effDeg(C, asn[i - 1]) < effDeg(C, p):
                            asn[i] = asn[i - 1]; i -= 1
                        asn[i] = p
                out["thirds"] = [{"part": nm, "start": isoMin(rJd(d["start"] + d["years"] * k / 3)), "planets": [KEYS[p] for p in asn] if nm == "associations" else None} for k, nm in enumerate(slot)]
            if o["levels"] >= 2 and d["years"] > 0:
                ads = []
                for k in range(12):
                    s = m12(aoS + (k if aoF else -k)); aa = rJd(d["start"] + d["years"] * k / 12); bb = rJd(d["start"] + d["years"] * (k + 1) / 12)
                    if overlaps(aa, bb):
                        ads.append({"sign": SIGN[s], "start": isoMin(aa), "end": isoMin(bb)})
                out["antardasas"] = ads
            res.append(out)
        return res
    narayana = None; drig = None
    nSeq = []; dSeq = []; s0 = L
    if "narayana" in o["dasas"]:
        s0 = strongerSign(C, L, (L + 6) % 12)
        STEPS = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7], [0, 4, 8, 9, 1, 5, 6, 10, 2, 3, 7, 11]][s0 % 3]
        fwd = saKe(s0, ODD_FOOTED[(s0 + 8) % 12] == 1)
        nSeq = rasiSeq([m12(s0 + (k if fwd else -k)) for k in STEPS])
        narayana = {"start": SIGN[s0], "forward": fwd, "yearLength": o["rasiYearLength"], "periods": rasiJson(nSeq, "narayana", s0),
                    "note": "antardasa order provisional (KOCH's Drig rule; Rath, Narayana Dasa, not in the library)"}
    if "drig" in o["dasas"]:
        starts = [8, 7, 6] if L % 3 == 2 else [8, 9, 10]; signs = []
        for h in starts:
            st = (L + h) % 12; fwd = saKe(st, ODD_FOOTED[st] == 1)
            signs.append(st)
            for k in range(1, 12):
                s = m12(st + (k if fwd else -k))
                if rasiAsp(s, st):
                    signs.append(s)
        dSeq = rasiSeq(signs)
        drig = {"starts": [h + 1 for h in starts], "yearLength": o["rasiYearLength"], "periods": rasiJson(dSeq, "drig", L)}
    current = None; transits = None
    if o["at"] is not None:
        at = o["at"]; chain = []
        lst2 = MDs
        for lv in range(6):
            hit = None
            for nd2 in lst2:
                if vJd(nd2["start"]) <= at and at < vJd(nd2["start"] + nd2["len"]):
                    hit = nd2
            if hit is None:
                break
            chain.append({"level": LEVEL[lv], "lord": KEYS[hit["lord"]], "start": isoMin(vJd(hit["start"])), "end": isoMin(vJd(hit["start"] + hit["len"]))})
            lst2 = hit["sub"] if len(hit["sub"]) else subs(hit["lord"], hit["start"], hit["len"])

        def rcur(seq):
            for d in seq:
                a = rJd(d["start"]); b = rJd(d["start"] + d["years"])
                if not (a <= at and at < b):
                    continue
                aoS, aoF = adOrder(d["sign"])
                k = 11
                for j in range(11, -1, -1):
                    if rJd(d["start"] + d["years"] * j / 12) <= at:
                        k = j; break
                return {"sign": SIGN[d["sign"]], "start": isoMin(a), "end": isoMin(b), "antardasa": SIGN[m12(aoS + (k if aoF else -k))],
                        "antardasaStart": isoMin(rJd(d["start"] + d["years"] * k / 12)), "antardasaEnd": isoMin(rJd(d["start"] + d["years"] * (k + 1) / 12))}
            return None
        current = {"at": isoFromJd(at), "vimshottari": chain if vims else None, "narayana": rcur(nSeq) if narayana else None, "drig": rcur(dSeq) if drig else None}
        tt = ttFromUt(at); ny = nutation(tt)["dpsi"]; aa = ayanamsa(o["ayanamsa"], tt); tl = []
        for b in ["sun", "moon", "mars", "mercury", "jupiter", "venus", "saturn"]:
            tl.append(norm360(position(b, at)["lon"] - ny - aa))
        tl.append(norm360(position("trueNode" if o["node"] == "true" else "meanNode", at)["lon"] - ny - aa)); tl.append(norm360(tl[7] + 180))
        MURTHI = ["swarna", "rajata", "tamra", "loha", "rajata", "swarna", "tamra", "loha", "rajata", "tamra", "swarna", "loha"]
        transits = []
        for p, x in enumerate(tl):
            s = _fl(x / 30) % 12; hm = m12(s - sg[1]) + 1
            good = None
            if p == 4:
                good = hm in (2, 5, 7, 9, 11)
            elif p == 0 or p == 2 or p >= 6:
                good = hm in (3, 6, 11)
            elif p == 5 and hm == 12:
                good = True
            transits.append({"planet": KEYS[p], "lon": r4(x), "sign": SIGN[s], "pos": posStr(x), "fromMoon": hm, "fromLagna": m12(s - L) + 1, "fromAL": m12(s - AL) + 1, "murthi": MURTHI[hm - 1], "goodFromMoon": good,
                             "sadeSati": ("rising" if hm == 12 else "peak" if hm == 1 else "setting" if hm == 2 else None) if p == 6 else None})
    return {
        "input": {"jdUt": r6(jdUt), "utc": isoFromJd(jdUt), "lat": lat, "lon": lonE},
        "meta": {
            "ayanamsa": o["ayanamsa"], "ayanamsaValue": r6(ay), "node": o["node"], "houses": o["houses"], "karakas": o["karakas"], "seed": o["seed"], "yearLength": o["yearLength"],
            "rasiYearLength": o["rasiYearLength"], "rahuAspects": o["rahuAspects"], "ketuAspects": o["ketuAspects"], "nodeDignity": o["nodeDignity"], "combustion": o["combustion"],
            "argala": o["argala"], "mksMercury": o["mksMercury"], "malika": o["malika"], "saKe": o["saKe"], "sunriseDef": o["sunriseDef"], "lifespan": o["lifespan"],
            "conventions": [
                "sidereal = apparent tropical longitude - nutation - ayanamsa (spec 3.2); Lahiri/Raman/KP/Fagan-Bradley = J2000 value + IAU 2006 general precession, constants from Swiss Ephemeris (validation oracle); true-chitra = Spica's apparent longitude at 180 deg",
                "whole-sign houses (PVR PDF 15); bhava = equal houses with the ascendant in the middle of the 1st, for sandhi only (KOCH PDF 55)",
                "house lords for yogas: classical (Mars Scorpio, Saturn Aquarius); arudhas and rasi dasas use the stronger co-lord (KOCH PDF 226-227)",
                "dignity degrees: web course p.20 and Ahmed p.78-79 (BPHS pending); natural relationships PVR PDF 13",
                "varga rules D-1/2/3/9/10/20/24 from PVR and KOCH; D-4/7/12/16/27/30/40/45/60 are BPHS rules not in the library (unsourced)",
                "Vimshottari: balance = years x (1 - elapsed fraction); 365.25-day years reproduce PVR, WEB, NADI and TRIVEDI dates",
                "Narayana and Drig dasa: KOCH PDF 224-228 periods; Sun-based years reproduce KOCH Table 6.2",
                "hora and ghati lagna: Sun at sunrise + 30 / 75 deg per hour (PVR PDF 69); books differ by up to 2 deg",
            ],
            "naturalAges": {"moon": "0-1", "mars": "1-3", "mercury": "3-12", "venus": "12-32", "jupiter": "32-50", "sun": "50-70", "saturn": "70-120"},
        },
        "grahas": grahas, "lagna": lagna, "houses": houses, "panchanga": panchanga, "vargas": vargas, "karakas": karakas, "arudhas": arudhas,
        "specialLagnas": {"hora": lagnaPt(HL), "ghati": lagnaPt(GL), "yogada": yogada, "mahaYogada": mahaYogada, "note": "HL/GL: plain rule; book values differ by up to 2 deg (spec 4.1). Sri lagna, pranapada, gulika: no formula in the library"},
        "drishti": drishti, "argala": argala, "yogas": Y,
        "notComputed": [
            "Hari, Hara, Brahma (a) and Vasumati yogas: the book's wording is ambiguous (and/or, 'many')",
            "Parivraja (h): 'end of a sign' not defined",
            "ashtakavarga, shadbala, vimshopaka, avasthas beyond the baladi ends: contribution rules not in the library",
            "panchanga yoga and karana, Sri lagna, pranapada, gulika/mandi, sahamas: no formula in the library",
            "Kendradi, Sudasa, AK-Kendradi, Kalachakra, Yogini and the conditional dashas' periods: years and sequences not given",
            "divisional Narayana dasas and D-60 deities: not given; D-10 deities of even signs are reversed (BPHS), matching PVR's one example",
        ],
        "dasas": {"vimshottari": vims, "narayana": narayana, "drig": drig}, "conditionalDasas": cond, "current": current, "transits": transits,
    }


# ---------------------------------------------------------------- text form
def f2(x):
    n = int(js_round(x * 100)); a = abs(n)
    return ("-" if n < 0 else "") + str(a // 100) + "." + str(a % 100).rjust(2, "0")


def sab(name): return SAB[SIGN.index(name)]
def pab(key): return ABBR[KEYS.index(key)]


def vedicText(c):
    L = []
    i = c["input"]; m = c["meta"]; g = c["lagna"]
    L.append(f"Vedic chart {i['utc']} lat {f2(i['lat'])} lon {f2(i['lon'])} | ayanamsa {m['ayanamsa']} {f2(m['ayanamsaValue'])} | node {m['node']} | houses {m['houses']}")
    L.append(f"Lagna {g['pos']} ({g['rasi']}) | {g['nakshatra']['name']} {js_str(g['nakshatra']['pada'])} ({pab(g['nakshatra']['lord'])}) | lord {pab(g['lord'])} | paka {sab(g['pakaLagna'])} | badhaka {sab(g['badhaka']['sign'])} ({pab(g['badhaka']['lord'])})")
    p = c["panchanga"]
    L.append(f"Tithi {js_str(p['tithi'])} {p['paksha']} {p['tithiName']} ({f2(p['tithiElapsed'] * 100)}% elapsed, lord {pab(p['tithiLord'])}) | BTS {p['bts']['pos']} | vara {p['vara']} | hora {'-' if p['hora'] is None else js_str(p['hora'])} {pab(p['horaLord']) if p['horaLord'] else '-'} | {'day' if p['dayBirth'] else 'night'} birth")
    L.append("")
    L.append("Graha | position | nakshatra | house | dignity | relation | flags | karaka")
    for x in c["grahas"]:
        fl = []
        if x["retrograde"] and x["key"] != "rahu" and x["key"] != "ketu":
            fl.append("R")
        if x["combust"]:
            fl.append("combust")
        if x["vargottama"]:
            fl.append("vargottama")
        if x["gandanta"]:
            fl.append("gandanta")
        if x["mks"]:
            fl.append("MKS")
        fl.append(x["avastha"])
        bh = f" (bhava {js_str(x['bhava'])})" if x["bhava"] is not None else ""
        L.append(f"{x['abbr']} | {x['pos']} | {x['nakshatra']['name']} {js_str(x['nakshatra']['pada'])} ({pab(x['nakshatra']['lord'])}) | {js_str(x['house'])}{bh} | {x['dignity'] if x['dignity'] is not None else '-'} | {x['relation'] if x['relation'] is not None else '-'} | {' '.join(fl)} | {x['karaka'] if x['karaka'] is not None else '-'}")
    L.append("")
    L.append("House | sign | lord | occupants")
    for h in c["houses"]:
        lords = f" ({'/'.join(pab(q) for q in h['lords'])})" if len(h["lords"]) > 1 else ""
        L.append(f"{js_str(h['house'])} | {h['sign']} | {pab(h['strongerLord'])}{lords} in {js_str(h['lordHouse'])} | {' '.join(pab(q) for q in h['occupants']) or '-'}")
    L.append("")
    for v in c["vargas"]:
        L.append(f"{v['name']} {v['title']}{' (unsourced)' if v['unsourced'] else ''}: Asc {sab(v['lagna'])}; " + " ".join(f"{pab(k)} {sab(v['grahas'][k])}" for k in v["grahas"]) +
                 f" | lagna for {'-' if v['lagnaSinceMin'] is None else f2(v['lagnaSinceMin'])} min, changes in {'-' if v['lagnaUntilMin'] is None else f2(v['lagnaUntilMin'])} min")
    L.append("")
    k = c["karakas"]
    L.append("Chara karakas: " + " ".join(f"{x['karaka']} {pab(x['planet'])}" for x in k["chara"]) + (f" | within 1': {', '.join('-'.join(pab(z) for z in q) for q in k['closePairs'])}" if len(k["closePairs"]) else ""))
    L.append(f"Karakamsa {sab(k['karakamsa'])} | ista-devata {pab(k['istaDevata']['planet'])} ({sab(k['istaDevata']['sign'])}{', by lord' if k['istaDevata']['byLord'] else ''}) | sthira: father {pab(k['sthira']['father'])}, mother {pab(k['sthira']['mother'])}")
    L.append("Arudhas: " + " ".join(f"{x['name']} {sab(x['sign'])}" for x in c["arudhas"]["bhava"]) + f" | 3rd/6th from AL: {c['arudhas']['alAttitude']['verdict']}")
    L.append("Graha arudhas: " + " ".join(f"{pab(x['planet'])} {sab(x['sign'])}" for x in c["arudhas"]["graha"]))
    s = c["specialLagnas"]
    L.append(f"HL {s['hora']['pos'] if s['hora'] else '-'} | GL {s['ghati']['pos'] if s['ghati'] else '-'} | yogada {' '.join(pab(q) for q in s['yogada']) or '-'} | maha-yogada {' '.join(pab(q) for q in s['mahaYogada']) or '-'}")
    L.append("")
    L.append("Graha drishti: " + (" ".join(f"{pab(x['planet'])}->{','.join(pab(q) for q in x['grahaPlanets'])}" for x in c["drishti"] if len(x["grahaPlanets"])) or "-"))
    L.append("Argala: " + " ".join(f"{js_str(a['house'])}:" + (",".join(f"{js_str(x['fromHouse'])}{x['nature'][0]}" for x in a["argalas"] if x["status"] != "obstructed") or "-") + ("(bandhana)" if a["bandhana"] else "") for a in c["argala"]))
    L.append("")
    L.append("Yogas:")
    for y in c["yogas"]:
        L.append(f"- {y['name']}{' (' + ' '.join(pab(q) for q in y['planets']) + ')' if len(y['planets']) else ''}: {y['detail']}")
    L.append("Conditional dashas applying: " + (", ".join(x["name"] for x in c["conditionalDasas"] if x["applies"]) or "none"))
    d = c["dasas"]

    def day(x): return x[:10]
    if d["vimshottari"]:
        v = d["vimshottari"]
        L.append("")
        L.append(f"Vimshottari ({v['seed']}, {v['seedNakshatra']}, balance {pab(v['lord'])} {f2(v['balanceYears'])} y, {v['yearLength']}-day years):")

        def walk(n, dep):
            L.append(f"{'  ' * dep}{pab(n['lord'])} {day(n['start'])} - {day(n['end'])}{' bhoga ' + sab(n['bhoga']['sign']) if n.get('bhoga') else ''}")
            if "sub" in n:
                for q in n["sub"]:
                    walk(q, dep + 1)
        for n in v["periods"]:
            walk(n, 0)
    for nm, r in [["Narayana", d["narayana"]], ["Drig", d["drig"]]]:
        if not r:
            continue
        L.append("")
        head = f" from {sab(r['start'])} ({'forward' if r['forward'] else 'backward'})" if nm == "Narayana" else f" (sets from houses {','.join(js_str(h) for h in r['starts'])})"
        L.append(f"{nm} dasa{head}, {r['yearLength']} years:")
        for x in r["periods"]:
            L.append(f"{sab(x['sign'])} {f2(x['years'])} y {day(x['start'])} - {day(x['end'])} | lord {pab(x['lord'])} paka {sab(x['paka'])} bhoga {sab(x['bhoga'])}" + (f" | AD {' '.join(sab(a['sign']) for a in x['antardasas'])}" if "antardasas" in x else ""))
    if c["current"]:
        q = c["current"]
        L.append("")
        L.append(f"At {q['at']}: " + ("-".join(pab(x["lord"]) for x in q["vimshottari"]) if q["vimshottari"] else "") + (f" | Narayana {sab(q['narayana']['sign'])}/{sab(q['narayana']['antardasa'])}" if q["narayana"] else "") + (f" | Drig {sab(q['drig']['sign'])}/{sab(q['drig']['antardasa'])}" if q["drig"] else ""))
        L.append("Transits: " + " ".join(f"{pab(x['planet'])} {x['pos']} ({js_str(x['fromMoon'])} from Mo)" for x in c["transits"]) + (f" | sade-sati {c['transits'][6]['sadeSati']}" if c["transits"][6]["sadeSati"] else ""))
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- mundane new-year moments (annual-and-mundane.md §4; ts: vedicNewYear)
AMANTA = ["Vaisakha", "Jyeshtha", "Ashadha", "Shravana", "Bhadrapada", "Ashvin", "Kartika", "Margashirsha", "Pausha", "Magha", "Phalguna", "Chaitra"]


def vedicNewYear(Y, mode):
    """The moments of a Gregorian year's mundane charts (PVR L5 #19-22, L36); times only, the chart is cast with vedic --utc."""
    def sid(tt): return norm360(lonAt("sun", tt) - nutation(tt)["dpsi"] - ayanamsa(mode, tt))

    def elong(tt): return lonAt("moon", tt) - lonAt("sun", tt)
    t0, t1 = ttFromUt(julianDay(Y, 1, 1)), ttFromUt(julianDay(Y + 1, 1, 1))
    rows = []

    def add(key, name, use, tt, extra=None):
        r = {"key": key, "name": name, "utc": isoFromJd(utFromTt(tt)), "jdUt": r6(utFromTt(tt)), "sunSidereal": r4(sid(tt)), "use": use}
        if extra:
            r.update(extra)
        rows.append(r)
    for key, target, name, use in (("makara", 270, "Makara sankranti: the Sun enters sidereal Capricorn", "the masses (Kali yuga)"),
                                   ("mesha", 0, "Mesha sankranti: the Sun enters sidereal Aries", "high-level politics"),
                                   ("ardra", 66 + 2 / 3, "the Sun enters the nakshatra Ardra (6°40' sidereal Gemini)", "rain")):
        c = angleCrossings(sid, target, t0, t1, 1)
        if c:
            add(key, name, use, c[0])
    nm, fm = angleCrossings(elong, 0, t0 - 31, t1, 1), angleCrossings(elong, 180, t0 - 31, t1 + 31, 1)

    def named(m): return [t for t in nm if t >= t0 and t < t1 and AMANTA[_m.floor(sid(t) / 30)] == m]
    for m, key, name, use in (("Chaitra", "chaitra", "Chaitra sukla pratipada: the new moon with the Sun in sidereal Pisces", "the year in general"),
                              ("Kartika", "kartika", "Kartika sukla pratipada: the new moon with the Sun in sidereal Libra", "finance (Diwali)")):
        t = named(m)
        for i, x in enumerate(t):
            add(key, name, use, x, {"adhika": f"two new moons with the Sun in one sign: an adhika month (this is new moon {i + 1} of 2); PVR calls the first nija and the second adhika, classical usage puts the adhika month first (annual-and-mundane.md §2)"} if len(t) > 1 else None)
    va = named("Vaisakha")
    for i, x in enumerate(va):
        f = next((t for t in fm if t > x), None)
        if f is not None:
            add("vaisakha-purnima", "Vaisakha purnima: the full moon of the month Vaisakha", "dharma", f, {"adhika": f"month {i + 1} of 2 named Vaisakha (an adhika month)"} if len(va) > 1 else None)
    rows.sort(key=lambda r: r["jdUt"])
    return {"year": Y, "ayanamsa": mode, "moments": rows,
            "notes": ["cast each chart with `vedic --utc <utc> --lat <lat> --lon <lon>` for the country's capital (or the user's place); the moments are the same everywhere",
                      "sidereal = apparent tropical longitude - nutation - ayanamsa, as in the chart; amanta months (from the new moon), named by the Sun's sidereal sign at the new moon (PVR L5 #36-38: Chaitra when Sun and Moon conjoin in Pisces)"],
            "source": "PVR L5 #19-22, L36 #11-21, #47-56 (annual-and-mundane.md §4)"}
