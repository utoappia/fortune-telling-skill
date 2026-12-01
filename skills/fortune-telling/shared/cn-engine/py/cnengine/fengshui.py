"""風水: 玄空飛星 (下卦 charts, formations, annual/monthly stars) and 八宅 (命卦, 遊星, 宅卦). Python port of ts/src/fengshui.ts
(same tables, identifiers and order; the book sources are cited there)."""
import math
import re

MOUNTAINS = ["壬", "子", "癸", "丑", "艮", "寅", "甲", "卯", "乙", "辰", "巽", "巳", "丙", "午", "丁", "未", "坤", "申", "庚", "酉", "辛", "戌", "乾", "亥"]
MT_PAL = [1, 8, 3, 4, 9, 2, 7, 6]
PAL_TRI = ["", "坎", "坤", "震", "巽", "中", "乾", "兌", "艮", "離"]
PAL_DIR = ["", "N", "SW", "E", "SE", "C", "NW", "W", "NE", "S"]
PAL_DIR_ZH = ["", "北", "西南", "東", "東南", "中", "西北", "西", "東北", "南"]
PATH = [5, 6, 7, 8, 9, 1, 2, 3, 4]
YUAN_LONG = ["地元", "天元", "人元"]
PAL_CODE = ["", "N", "SW", "E", "SE", "", "NW", "W", "NE", "S"]


def MT_TYPE(i):
    m = MOUNTAINS[i]
    return "trigram" if m in "乾坤艮巽" else "branch" if m in "子丑寅卯辰巳午未申酉戌亥" else "stem"


def mtSign(i):
    h, j = MT_PAL[i // 3], i % 3
    return [1, -1, -1][j] if h in (1, 3, 7, 9) else [-1, 1, 1][j]


def mtPalace(i):
    return MT_PAL[i // 3]


def mtRange(i):
    f = (337.5 + 15 * i) % 360
    return [f, (f + 15) % 360]


def mountainTable():
    out = []
    for i, m in enumerate(MOUNTAINS):
        h, r = mtPalace(i), mtRange(i)
        out.append({"n": i + 1, "name": m, "palace": PAL_TRI[h], "direction": PAL_DIR[h], "from": r[0], "to": r[1], "yuanLong": YUAN_LONG[i % 3],
                    "yinYang": "陽" if mtSign(i) > 0 else "陰", "type": MT_TYPE(i), "code": PAL_CODE[h] + str(i % 3 + 1)})
    return out


STAR_NAME = ["", "一白貪狼", "二黑巨門", "三碧祿存", "四綠文曲", "五黃廉貞", "六白武曲", "七赤破軍", "八白左輔", "九紫右弼"]
STAR_EL = ["", "水", "土", "木", "木", "土", "金", "金", "土", "火"]


def fly(c, fwd):
    out = [0] * 10
    for i in range(9):
        out[PATH[i]] = (c - 1 + (i if fwd else -i)) % 9 + 1
    return out


PERIOD_TRI = ["", "坎", "坤", "震", "巽", "—", "乾", "兌", "艮", "離"]


def yuanOf(p):
    return "上元" if p <= 3 else "中元" if p <= 6 else "下元"


def periodOfYear(y):
    k = (y - 1864) % 180
    return {"period": k // 20 + 1, "cycleStart": y - k}


def annualStar(y):
    return (2017 - y) % 9 + 1


def monthStar(y, m):
    yb = (y - 4) % 12
    start = 8 if yb % 3 == 0 else 5 if yb % 3 == 1 else 2
    return (start - 1 - m) % 9 + 1


def liStatus(p, s):
    return "當令" if s == p else "未來" if s == p % 9 + 1 or s == (p + 1) % 9 + 1 else "失令"


def myStatus(p, s):
    return ("ruling" if s == p else "retiring" if s == (p + 7) % 9 + 1 else "future" if s == p % 9 + 1 else "apprentice" if s == (p + 1) % 9 + 1 else "dead")


def sangNature(s):
    return "enhancer" if s == 9 else "favourable" if s in (1, 4, 6, 8) else "unfavourable"


def _r2(x):
    return math.floor(x * 100 + 0.5) / 100


_DEG_RE = re.compile(r"[0-9]{1,3}(\.[0-9]+)?", re.ASCII)


def parseBearing(s, want):
    """degrees 0-360, a mountain, "子山午向" / "坐子向午", or Han's code N1 … NW3 -> {mt, deg, offset, input, by} or None."""
    if _DEG_RE.fullmatch(s):
        v = float(s)
        if v > 360:
            return None
        d = _r2(v)
        if d >= 360:
            d -= 360
        t = d - 337.5
        if t < 0:
            t += 360
        if t == 0:
            i, off = 23, 15
        else:
            i = math.ceil(t / 15) - 1
            off = _r2(t - 15 * i)
        return {"mt": i, "deg": d, "offset": off, "input": s, "by": "degrees"}
    if s in MOUNTAINS:
        return {"mt": MOUNTAINS.index(s), "deg": None, "offset": None, "input": s, "by": "mountain"}
    m = re.fullmatch(r"(.)山(.)向", s) or re.fullmatch(r"坐(.)向(.)", s)
    if m:
        a = MOUNTAINS.index(m[1]) if m[1] in MOUNTAINS else -1
        b = MOUNTAINS.index(m[2]) if m[2] in MOUNTAINS else -1
        if a < 0 or b < 0 or (a + 12) % 24 != b:
            return None
        return {"mt": b if want == "facing" else a, "deg": None, "offset": None, "input": s, "by": "pair"}
    c = re.fullmatch(r"(N|NE|E|SE|S|SW|W|NW)([123])", s.upper())
    if c:
        h = PAL_CODE.index(c[1])
        g = MT_PAL.index(h)
        return {"mt": g * 3 + int(c[2]) - 1, "deg": None, "offset": None, "input": s, "by": "code"}
    return None


def bearingPosition(b):
    if b["offset"] is None:
        return {"position": "by name", "towards": None, "note": "given by name: the degrees, and so 兼向 / 出卦, were not checked"}
    o, mt = b["offset"], b["mt"]
    if o == 15:
        nx = MOUNTAINS[(mt + 1) % 24]
        if mt % 3 == 2:
            return {"position": "出卦", "towards": nx, "note": f"exactly on the {MOUNTAINS[mt]}/{nx} line between two trigrams (出卦, 李 p.83); the chart is drawn for {MOUNTAINS[mt]}"}
        return {"position": "出線", "towards": nx, "note": f"exactly on the {MOUNTAINS[mt]}/{nx} line between two mountains of one trigram (騎縫出線, 李 p.86); the chart is drawn for {MOUNTAINS[mt]}"}
    if o < 3 or o > 12:
        nb = MOUNTAINS[(mt + (23 if o < 3 else 1)) % 24]
        return {"position": "兼向", "towards": nb, "note": f"within 3° of the {MOUNTAINS[mt]}/{nb} boundary (兼{nb}): 李 pp.86-87 says the outer 3° of a mountain (兼山兼向) use another flying method (替卦), which is not in the library; the 下卦 chart below may differ"}
    return {"position": "正向", "towards": None, "note": "in the middle 9° of the mountain (正山正向, 李 p.87): the 下卦 chart applies"}


def chart(period, faceMt):
    sitMt = (faceMt + 12) % 24
    sp, fp, j = mtPalace(sitMt), mtPalace(faceMt), faceMt % 3
    yun = fly(period, True)

    def star(n, mt):
        home = mtPalace(mt) if n == 5 else n
        hm = MT_PAL.index(home) * 3 + j
        sign = mtSign(mt) if n == 5 else mtSign(hm)
        return {"centre": n, "fwd": sign > 0, "home": home, "homeMt": hm, "sign": sign}

    s, f = star(yun[sp], sitMt), star(yun[fp], faceMt)
    return {"period": period, "sitMt": sitMt, "faceMt": faceMt, "sp": sp, "fp": fp, "yun": yun, "s": s, "f": f, "shan": fly(s["centre"], s["fwd"]), "xiang": fly(f["centre"], f["fwd"])}


SETS3 = ["147", "258", "369"]


def _sorted3(a, b, c):
    return "".join(str(x) for x in sorted([a, b, c]))


def _lianZhu(a, b, c):
    for k in range(9):
        v = sorted((n - 1 - k + 9) % 9 for n in (a, b, c))
        if v == [0, 1, 2]:
            return True
    return False


def formations(c, heShi):
    p = c["period"]
    out = []

    def at(h):
        return f"{PAL_TRI[h]} ({PAL_DIR[h]})"

    def where(arr):
        h = next(x for x in PATH if arr[x] == p)
        return "the sitting palace" if h == c["sp"] else "the facing palace" if h == c["fp"] else at(h)

    shan, xiang, yun, sp, fp = c["shan"], c["xiang"], c["yun"], c["sp"], c["fp"]
    wsw = shan[sp] == p and xiang[fp] == p
    ssx = shan[fp] == p and xiang[sp] == p
    sdx = shan[fp] == p and xiang[fp] == p
    sdz = shan[sp] == p and xiang[sp] == p
    det = f"山星 {p} in {where(shan)}, 向星 {p} in {where(xiang)}"
    out.append({"name": "旺山旺向", "present": wsw, "detail": det, "rule": f"山星 {p} (the period star) in the sitting palace and 向星 {p} in the facing palace (到山到向): people and money", "source": "李 pp.13-14, 78-79; 白鶴鳴 case 43 (P7 list); Diamond pp.173-187"})
    out.append({"name": "上山下水", "present": ssx, "detail": det, "rule": f"山星 {p} in the facing palace and 向星 {p} in the sitting palace (倒山倒向)", "source": "李 pp.79-80, 136; 白鶴鳴 case 90"})
    out.append({"name": "雙星到向", "present": sdx, "detail": det, "rule": f"山星 {p} and 向星 {p} both in the facing palace: money; 李 warns about health", "source": "李 pp.80-81, 144-145; Diamond pp.178-183 (double facing)"})
    out.append({"name": "雙星到坐", "present": sdz, "detail": det, "rule": f"山星 {p} and 向星 {p} both in the sitting palace: health and people; money needs water or openness behind", "source": "李 pp.80, 124-125; Diamond pp.178-183 (double sitting)"})
    fy, fa = [], []
    if c["s"]["centre"] == 5:
        (fy if c["s"]["fwd"] else fa).append("山星")
    if c["f"]["centre"] == 5:
        (fy if c["f"]["fwd"] else fa).append("向星")
    out.append({"name": "伏吟", "present": len(fy) > 0, "detail": ", ".join(fy) + " chart: 5 in the centre flown forward = the 元旦盤" if fy else "no 山星 / 向星 chart with 5 flown forward",
                "rule": "the 山星 or 向星 chart has 5 in the centre and flies forward (identical to the 元旦盤)", "source": "李 pp.135-136, 141"})
    out.append({"name": "反吟", "present": len(fa) > 0, "detail": ", ".join(fa) + " chart: 5 in the centre flown backward" if fa else "no 山星 / 向星 chart with 5 flown backward",
                "rule": "the 山星 or 向星 chart has 5 in the centre and flies backward (李 calls it 反伏)", "source": "李 p.136"})
    hsY = all(yun[h] + shan[h] == 10 for h in PATH)
    hxY = all(yun[h] + xiang[h] == 10 for h in PATH)
    hp = all(shan[h] + xiang[h] == 10 for h in PATH)
    yunDet = "運星 + 山星 and 運星 + 向星" if hsY and hxY else "運星 + 山星 = 10 in every palace" if hsY else "運星 + 向星 = 10 in every palace" if hxY else "no"
    yunRule = {"rule": "運星 + 山星 = 10 (or 運星 + 向星 = 10) in all nine palaces", "source": "李 pp.141-142 (7運 子山午向, 丁山癸向); Diamond p.183 (P8 丑山未向 'Combination 10')", "present": hsY or hxY, "detail": yunDet}
    pairRule = {"rule": "山星 + 向星 = 10 in all nine palaces", "source": "not in the library (a common modern definition; Han4 pp.140-143 uses 合十 for XKDG number pairs only)", "present": hp,
                "detail": "山星 + 向星 = 10 in every palace" if hp else "no"}
    use, alt = (pairRule, yunRule) if heShi == "pair" else (yunRule, pairRule)
    out.append({"name": "合十", "present": use["present"], "detail": use["detail"], "rule": use["rule"], "source": use["source"], "variant": {"rule": alt["rule"], "present": alt["present"], "source": alt["source"]}})
    fm = all(_sorted3(yun[h], shan[h], xiang[h]) in SETS3 for h in PATH)
    out.append({"name": "父母三般卦", "present": fm, "detail": "every palace holds 1-4-7, 2-5-8 or 3-6-9" if fm else "no", "rule": "運星, 山星 and 向星 of every palace form 1-4-7, 2-5-8 or 3-6-9 (rescues 上山下水)", "source": "李 pp.143-144 (8運 坤山艮向)"})
    lz = all(len({yun[h], shan[h], xiang[h]}) == 3 and _lianZhu(yun[h], shan[h], xiang[h]) for h in PATH)
    out.append({"name": "連珠三般卦", "present": lz, "detail": "every palace holds three consecutive stars (9-1 continues)" if lz else "no",
                "rule": "運星, 山星 and 向星 of every palace are three consecutive numbers, counting on from 9 to 1 (as in 李's 7運 巽山乾向)", "source": "李 p.144 (7運 巽山乾向); Diamond p.186 (P8 辰山戌向 'String of Pearls')"})
    return out


BZ_STARS = ["生氣", "天醫", "延年", "伏位", "禍害", "六煞", "五鬼", "絕命"]
BZ_DIFF = ["100", "011", "111", "000", "001", "101", "110", "010"]
BZ_NINE = ["貪狼", "巨門", "武曲", "輔弼", "祿存", "文曲", "廉貞", "破軍"]
BZ_EL = ["木", "土", "金", "木", "土", "水", "火", "金"]
BZ_SCORE = [90, 80, 70, 60, -60, -80, -70, -90]
BZ_LETTER = ["A", "B", "C", "D", "E", "F", "G", "H"]
TRI_BITS = ["", "010", "000", "001", "110", "", "111", "011", "100", "101"]
TRI_EL = ["", "水", "土", "木", "木", "", "金", "金", "土", "火"]
EAST = [1, 3, 4, 9]


def groupOf(h):
    return "東四" if h in EAST else "西四"


def _xor3(a, b):
    return "".join("0" if a[i] == b[i] else "1" for i in range(3))


def _num(x):
    """String(x) of a degree value (x.5 or a whole number)."""
    return str(int(x)) if float(x).is_integer() else repr(float(x))


def bazhaiDirs(h):
    out = []
    for k, st in enumerate(BZ_STARS):
        t = next(x for x in (1, 2, 3, 4, 6, 7, 8, 9) if _xor3(TRI_BITS[h], TRI_BITS[x]) == BZ_DIFF[k])
        g = MT_PAL.index(t)
        lo = (337.5 + 45 * g) % 360
        out.append({"star": st, "direction": PAL_DIR[t], "directionZh": PAL_DIR_ZH[t], "trigram": PAL_TRI[t], "mountains": "".join(MOUNTAINS[g * 3:g * 3 + 3]),
                    "degrees": f"{_num(lo)}–{_num((lo + 45) % 360)}", "nineStar": BZ_NINE[k], "element": BZ_EL[k], "good": k < 4, "score": BZ_SCORE[k], "letter": BZ_LETTER[k]})
    return out


def kuaOf(y, male):
    ds = sum(int(c) for c in str(y))
    r = (ds - 1) % 9 + 1
    raw0 = 11 - r if male else r + 4
    raw = raw0 - 9 if raw0 > 9 else raw0
    k = (2 if male else 8) if raw == 5 else raw
    formula = (f"digit sum {'+'.join(str(y))} = {ds}{(' → ' + str(r)) if ds > 9 else ''}; "
               + (f"man: 11 − {r} = {raw0}" if male else f"woman: {r} + 4 = {raw0}")
               + ((" → " + str(raw)) if raw0 > 9 else "")
               + ((" → 5 is " + ("坤 2 for a man" if male else "艮 8 for a woman")) if raw == 5 else ""))
    return {"number": k, "raw": raw, "formula": formula}


RANKINGS = [
    {"order": "生氣 > 天醫 > 延年 > 伏位; 禍害 > 五鬼 > 六煞 > 絕命 (scores +90 +80 +70 +60 / −60 −70 −80 −90)", "source": "Han1 pp.207-210 (Yap Cheng Hai scores); Erl pp.203-213"},
    {"order": "生氣 > 天醫 > 延年 > 伏位; 禍害 > 六煞 > 五鬼 > 絕命 (letters A-D / E-H)", "source": "Sang pp.86-93"},
    {"order": "生氣 > 延年 > 天醫 > 伏位; 禍害 > 六煞 > 五鬼 > 絕命", "source": "MY p.94"},
    {"order": "生氣 > 天醫 ≈ 延年 > 伏位; 禍害 > 六煞 > 五鬼 > 絕命", "source": "Yu p.24"},
]


def sanSha(yb):
    k = yb % 4
    return [{"direction": "S", "branches": "巳午未"}, {"direction": "E", "branches": "寅卯辰"}, {"direction": "N", "branches": "亥子丑"}, {"direction": "W", "branches": "申酉戌"}][k]


FS_SOURCES = {
    "李": "李居明《風水改運學》 (file 风水学入门, re-issued under 王黛林; PDF pages)",
    "Han1": "Master Han, Feng Shui Disciple Course Module 1 (Wu Ji Academy; slide pages)",
    "Han4": "Master Han, Feng Shui Practitioner Course Module 4 (slide pages)",
    "MY": "Elizabeth Moran, Joseph Yu, Val Biktashev, The Complete Idiot's Guide to Feng Shui (printed pages)",
    "Sang": "Larry Sang, The Principles of Feng Shui, 6th ed. 2004 (PDF pages)",
    "Diamond": "Kartar Diamond, The Feng Shui Matrix, 2006 (printed pages)",
    "Erl": "Michael Erlewine, The Art of Feng Shui (printed pages)",
    "白鶴鳴": "白鶴鳴《圖解風水100例》 (case numbers)",
    "Lu": "Su-Ju Lu, Dialogue with Feng Shui (PhD thesis 2002; PDF pages), after 若冠道人《八宅明鏡》",
    "Yu": "Joseph Yu, Feng Shui 101 (pages)",
    "VIP": "Feng Shui VIP Tips (3000-character chunks c1 …)",
    "Wiki": "Wikipedia, Flying Star Feng Shui (print of 2020-06-18; cross-check only)",
}
