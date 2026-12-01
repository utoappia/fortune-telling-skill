# 太乙神數: 年計, 月計, 日計, 時計 plates and the computable 命法 parts. Port of ts/src/taiyi.ts (same identifiers, JSON keys, order and
# messages). Book (統宗) = 《太乙神數》 (此書係《太乙數統宗大全》原版), 罹軒 點校, 中州古籍 1993, cited by PDF page.
import math
import re

from western.core.time import julianDay, isoFromJd, calendarFromJd
from western.jscompat import js_str
from .calendar import STEMS, BRANCHES, gz, sunAtLon, fourPillars, lunarFromDay, cnyDay
from .meihua_text import ZHOUYI
from .ziwei import nayinElement


def M(n, m):
    return n % m


def mod1(n, m):
    return M(n - 1, m) + 1


def ceil_div(a, b):
    return -(-a // b)


# ------------------------------------------------------------------ the plate (統宗 PDF 20-21, 25-26, 32)
RING = ["子", "丑", "艮", "寅", "卯", "辰", "巽", "巳", "午", "未", "坤", "申", "酉", "戌", "乾", "亥"]
SHEN = ["地主", "陽德", "和德", "呂申", "高叢", "太陽", "大炅", "大神", "大威", "天道", "大武", "武德", "太簇", "陰主", "陰德", "大義"]
RING_PAL = [8, 0, 3, 0, 4, 0, 9, 0, 2, 0, 7, 0, 6, 0, 1, 0]
PAL_RING = [-1, 14, 8, 2, 4, -1, 12, 10, 0, 6]
PAL_TRI = ["", "乾", "離", "艮", "震", "中", "兌", "坤", "坎", "巽"]
PAL_ZHOU = ["", "冀州", "荊州", "青州", "徐州", "豫州", "雍州", "梁州", "兗州", "揚州"]
OPP = [0, 9, 8, 7, 6, 5, 4, 3, 2, 1]
BR_RING = [0, 1, 3, 4, 5, 7, 8, 9, 11, 12, 13, 15]
WC = [[11, 12, 13, 14, 14, 15, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10], [3, 4, 5, 6, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0, 1, 2, 2]]
TAIYI = [[1, 2, 3, 4, 6, 7, 8, 9], [9, 8, 7, 6, 4, 3, 2, 1]]
YANG_PAL = [3, 4, 8, 9]
KAOZHI = ["理天", "理地", "理人"]
DUN = ["陽遁", "陰遁"]
YUAN = ["甲子元", "丙子元", "戊子元", "庚子元", "壬子元"]
JI_NAME = ["第一紀", "第二紀", "第三紀", "第四紀", "第五紀", "第六紀"]


def palClass(p):
    return "絕陽" if p == 1 else "絕陰" if p == 9 else "絕氣" if p in (4, 6) else "易氣" if p in (2, 8) else ""


def heshen(b):
    return M(13 - b, 12)


def da(s):
    return s % 10 if s % 10 != 0 else (9 if s % 9 == 0 else s % 9)


def can(d):
    return (3 * d) % 10


def suanOf(start, taiyi):
    T = PAL_RING[taiyi]
    s = RING_PAL[start] or 1
    if start == T:
        return s
    p = (start + 1) % 16
    while p != T:
        s += RING_PAL[p]
        p = (p + 1) % 16
    return s


def tyCore(ju, yin, br):
    taiyi = TAIYI[yin][((ju - 1) % 24) // 3]
    wc = WC[yin][(ju - 1) % 18]
    js = M((8 if yin else 2) - ((ju - 1) % 12), 12)
    sj = M(wc + 2 - BR_RING[js], 16)
    dm = M(wc + BR_RING[br] - BR_RING[heshen(br)], 16)
    return {"ju": ju, "yin": yin, "br": br, "taiyi": taiyi, "wc": wc, "js": js, "sj": sj, "dm": dm, "zhu": suanOf(wc, taiyi), "ke": suanOf(sj, taiyi), "ding": suanOf(dm, taiyi)}


def eyeJson(x):
    return {"at": RING[x], "shen": SHEN[x], "name": SHEN[x] + RING[x], "palace": RING_PAL[x]}


# ------------------------------------------------------------------ 算 qualities (PDF 33-36, 43-44, 198); 統宗 (金鏡) 上和: 14, 18 and, in one passage, 12 (PDF 33)
# "統宗 (金鏡)" = the lists the 統宗 quotes as 金鏡's; "金鏡 (四庫)" = 王希明's own lists (《太乙金鏡式經》 卷二 推隂陽和不和; 上和 "三十三" dropped as a slip)
LISTS = [
    ["統宗 (金鏡) 上和", [12, 14, 18]], ["統宗 (金鏡) 次和", [23, 29, 32, 36]], ["統宗 (金鏡) 下和", [12, 16, 21, 27, 34, 38]], ["統宗 (金鏡) 重陽", [13, 17, 19, 31, 33, 37, 39]],
    ["統宗 (金鏡) 重陰", [22, 24, 26, 28]], ["統宗 (金鏡) 杂重陽", [13, 19, 29, 36, 39]], ["統宗 (金鏡) 陰中重陽", [12, 17]], ["統宗 (金鏡) 陽中重陰", [24, 28]],
    ["金鏡 (四庫) 上和", [14, 18]], ["金鏡 (四庫) 次和", [23, 29, 32]], ["金鏡 (四庫) 下和", [12, 16, 27, 34, 38]], ["金鏡 (四庫) 重陽", [33, 39]], ["金鏡 (四庫) 重陰", [22, 26]],
    ["金鏡 (四庫) 雜陽", [13, 19, 31, 37]], ["金鏡 (四庫) 雜陰", [24, 28]],
    ["命法 上和", [14]], ["命法 中和", [23, 29, 32, 36]], ["命法 下和", [12, 16, 21, 27, 34, 38]], ["命法 杂重陽", [13, 19, 30]], ["命法 杂重陰", [24, 28]],
    ["命法 陰中重陽", [11, 17]], ["命法 純陽", [33, 39]], ["命法 純陰", [21, 26]]]
YIN5 = ["角", "宮", "宮", "徵", "徵", "羽", "羽", "商", "商", "角"]


def suanJson(s, eye, taiyi):
    u, odd, yangGong = s % 10, s % 2 == 1, taiyi in YANG_PAL
    he = (not odd) if yangGong else odd
    tian, di, ren = s >= 10, u >= 5, s % 5 >= 1
    miss = [x for x in ["" if tian else "無天", "" if di else "無地", "" if ren else "無人"] if x]
    d = da(s)
    grade = "上和" if s == 14 else "中和" if s in (23, 29, 32, 36) else "下和" if s in (12, 16, 21, 27, 34, 38) else ""
    return {
        "value": s, "da": d, "can": can(d), "he": "和" if he else "不和", "heKind": "" if he else "重陽" if yangGong else "重陰",
        "length": "長" if s >= 16 else "短" if s <= 11 else "中", "sancai": ", ".join(miss) if miss else "三才具足",
        "danGu": "單陽" if s in (1, 3, 7, 9) else "單陰" if s in (2, 4, 6, 8) else "孤陽" if s in (10, 30) else "孤陰" if s in (20, 40) else "",
        "yin": ("" if u % 2 == 1 else "比") + YIN5[u], "du": u == 5,
        "seat": ("重陽" if odd else "") if RING_PAL[eye] else ("" if odd else "重陰"), "grade": grade, "labels": [k for k, v in LISTS if s in v],
    }


# ------------------------------------------------------------------ conditions (PDF 37-42, 47, 199-200)
def conditions(c, yanRule):
    out, ding = [], []
    T, opp = PAL_RING[c["taiyi"]], OPP[c["taiyi"]]

    def rel(x):
        return "太乙宮" if x == T else "外辰" if x == M(T + 1, 16) else "內辰" if x == M(T - 1, 16) else "外宮" if x == M(T + 2, 16) else "內宮" if x == M(T - 2, 16) else ""

    def pr(p):
        return -1 if p == 5 else PAL_RING[p]

    def C(name, who, where):
        return {"name": name, "who": who, "where": where}
    zd = da(c["zhu"])
    zc = can(zd)
    kd = da(c["ke"])
    kc = can(kd)
    dd = da(c["ding"])
    dc = can(dd)
    gens = [["主大", zd], ["主參", zc], ["客大", kd], ["客參", kc]]
    if c["sj"] == T:
        out.append(C("掩", "始擊", "太乙宮"))
    if c["wc"] == T:
        if yanRule == "wenchang":
            out.append(C("掩", "文昌", "太乙宮"))
        out.append(C("關", "文昌", "太乙宮"))
    for w, p in gens:
        if p == c["taiyi"]:
            out.append(C("囚", w, "太乙宮"))
    side = []
    for w, x, nm in [["文昌", c["wc"], "迫"], ["始擊", c["sj"], "擊"]]:
        r = rel(x)
        if r and r != "太乙宮":
            out.append(C(nm, w, r))
            side.append([w, r])
    for w, p in gens:
        r = "" if pr(p) < 0 else rel(pr(p))
        if r in ("外宮", "內宮"):
            out.append(C("迫", w, r))
            side.append([w, r])
    if c["sj"] == PAL_RING[opp]:
        out.append(C("格", "始擊", "對宮"))
    for w, p in gens[2:]:
        if p == opp:
            out.append(C("格", w, "對宮"))
    if c["wc"] == PAL_RING[opp]:
        out.append(C("對", "文昌", "對宮"))
    for w, p in gens[:2]:
        if p == opp:
            out.append(C("對", w, "對宮"))
    for w1, r1 in side:
        if r1.startswith("外"):
            for w2, r2 in side:
                if r2.startswith("內"):
                    out.append(C("挾", f"{w1}+{w2}", f"{r1}/{r2}"))
    guan = False
    for w1, p1 in gens[:2]:
        for w2, p2 in gens[2:]:
            if p1 == p2 and p1 != 5:
                out.append(C("關", f"{w1}+{w2}", f"{p1}宮"))
                guan = True
    wcp, sjp = RING_PAL[c["wc"]], RING_PAL[c["sj"]]
    for w, p in gens[2:]:
        if wcp and p == wcp:
            out.append(C("關主", w, f"{p}宮"))
    for w, p in gens[:2]:
        if sjp and p == sjp:
            out.append(C("關客", w, f"{p}宮"))
    for w, s in [["主算", c["zhu"]], ["客算", c["ke"]], ["定算", c["ding"]]]:
        if s % 10 == 5:
            out.append(C("杜", w, "中五"))
    if c["wc"] == c["sj"]:
        out.append(C("二目相關", "文昌+始擊", f"{wcp}宮 ({'主勝' if wcp in (1, 8, 3, 7) else '客勝'})" if wcp else f"{RING[c['wc']]} (間辰)"))

    def has(n):
        return any(x["name"] == n for x in out)
    if (c["wc"] == T and zd == zc and zd != 5) or guan:
        out.append(C("四郭固", "文昌+主大+主參" if c["wc"] == T and zd == zc and zd != 5 else "主將+客將", ""))
    if ((wcp and kc == wcp) or (zc == kd and zc != 5)) and (has("掩") or has("迫") or has("擊") or has("關") or has("格")):
        out.append(C("四郭杜", "客參+文昌" if wcp and kc == wcp else "主參+客大", ""))
    fa = not (has("掩") or has("迫") or has("擊") or has("格") or has("關") or has("關主") or has("關客") or has("囚"))
    for w, p in [["定大", dd], ["定參", dc]]:
        if p == c["taiyi"]:
            ding.append(C("囚", w, "太乙宮"))
        else:
            r = "" if pr(p) < 0 else rel(pr(p))
            if r in ("外宮", "內宮"):
                ding.append(C("迫", w, r))
        if p == opp:
            ding.append(C("格", w, "對宮"))
    r = rel(c["dm"])
    if r:
        ding.append(C("掩" if r == "太乙宮" else "迫", "定目", r))
    if c["dm"] == PAL_RING[opp]:
        ding.append(C("格", "定目", "對宮"))
    return {"list": out, "ding": ding, "jiangFa": fa}


def plateJson(c, yanRule):
    zd, kd, dd = da(c["zhu"]), da(c["ke"]), da(c["ding"])
    gens = [["主大", zd], ["主參", can(zd)], ["客大", kd], ["客參", can(kd)], ["定大", dd], ["定參", can(dd)]]
    board = []
    for x in range(16):
        here = []
        if x == PAL_RING[c["taiyi"]]:
            here.append("太乙")
        if x == c["wc"]:
            here.append("文昌")
        if x == c["sj"]:
            here.append("始擊")
        if x == c["dm"]:
            here.append("定目")
        if x == BR_RING[c["js"]]:
            here.append("計神")
        for w, p in gens:
            if p != 5 and PAL_RING[p] == x:
                here.append(w)
        board.append({"at": RING[x], "shen": SHEN[x], "palace": RING_PAL[x], "here": here})
    board.append({"at": "中", "shen": "", "palace": 5, "here": [w for w, p in gens if p == 5]})
    cd = conditions(c, yanRule)
    ty = c["taiyi"]
    dm = eyeJson(c["dm"])
    dm["heshen"] = BRANCHES[heshen(c["br"])]
    return {
        "ju": c["ju"], "dun": DUN[c["yin"]], "branch": BRANCHES[c["br"]],
        "taiyi": {"palace": ty, "trigram": PAL_TRI[ty], "zhou": PAL_ZHOU[ty], "class": palClass(ty), "side": "內 (helps 主)" if ty in (1, 8, 3, 4) else "外 (helps 客)", "kaozhi": KAOZHI[(c["ju"] - 1) % 3]},
        "wenchang": eyeJson(c["wc"]), "jishen": BRANCHES[c["js"]], "shiji": eyeJson(c["sj"]), "dingmu": dm,
        "suan": {"zhu": suanJson(c["zhu"], c["wc"], ty), "ke": suanJson(c["ke"], c["sj"], ty), "ding": suanJson(c["ding"], c["dm"], ty)},
        "board": board, "conditions": cd["list"], "dingConditions": cd["ding"], "jiangFa": cd["jiangFa"],
    }


# ------------------------------------------------------------------ the counts (PDF 15-16, 19-21)
TY_EPOCH = {"tongzong": 10153917, "qianyan": 10157917, "taojin": 10153977}
EPOCH_TEXT = {"tongzong": "統宗: 積年 = Y + 10153917 (PDF 15, 36; inclusive)",
              "qianyan": "前言 (統宗 PDF 11): Y + 10157917, the figure the 前言 attributes to 金鏡; it is not in the 四庫 金鏡, whose 724 (1,937,281) and 1034 (10,154,950) agree with tongzong",
              "taojin": "淘金歌 (per the 前言, PDF 11; probably a misprint of 10153917): Y + 10153977"}


def countJson(kind, unit, acc, r, ju, yin, br, gzi, formula):
    j = ceil_div(r, 60)
    return {"kind": kind, "unit": unit, "accumulated": acc, "formula": formula, "cycle": r, "ji": j, "jiName": JI_NAME[j - 1], "yuan": YUAN[ceil_div(r, 72) - 1], "ju": ju,
            "dun": DUN[yin], "branch": BRANCHES[br], "ganzhi": gz(gzi)}


# ------------------------------------------------------------------ year-moving 神 (卷二, PDF 54-60, 73-77, 87-88; 21-22, 50-53)
def PAL12(s):
    return [x + "宮" if re.match(r"^\d$", x) else x for x in s.split(" ")]


def BR_FROM(b, d):
    return [BRANCHES[M(b + d * i, 12)] for i in range(12)]


DYTM = ["未", "坤", "坤", "申", "酉", "戌", "乾", "乾", "亥", "子", "丑", "艮", "寅", "卯", "辰", "巽", "巳", "午"]
MOVING = [
    ["君基", 250, 360, 30, BR_FROM(6, 1), "PDF 55; 714 午 / 744 未 checked"],
    ["臣基", 250, 36, 3, BR_FROM(6, 1), "PDF 55; 642 午 checked"],
    ["民基", 250, 12, 1, BR_FROM(10, 1), "PDF 55; 627 未 checked"],
    ["五福", 115, 225, 45, ["乾 (1宮)", "艮 (3宮)", "巽 (9宮)", "坤 (7宮)", "中 (5宮)"], "PDF 56-57 (printed 盈差 250); 盈差 115 from 金鏡 卷五's 甲寅 上元: 624 中 (統宗) and 724 艮 11th year (金鏡) checked"],
    ["天乙", 0, 36, 3, PAL12("6 7 8 9 絳宮 明堂 玉堂 1 2 3 4 5"), "PDF 57; 622 玉堂 checked"],
    ["地乙", 0, 36, 3, PAL12("9 絳宮 明堂 玉堂 1 2 3 4 5 6 7 8"), "PDF 57; 934 明堂 checked"],
    ["值符", 0, 36, 3, PAL12("5 6 7 8 9 絳宮 明堂 玉堂 1 2 3 4"), "PDF 58-59 (推四神太乙立成曆)"],
    ["四神", 0, 36, 3, PAL12("1 2 3 4 5 6 7 8 9 絳宮 明堂 玉堂"), "PDF 58; 907 6宮 checked"],
    ["大游", 34, 288, 36, PAL12("7 8 9 1 2 3 4 6"), "PDF 59; 930 7宮 checked"],
    ["大游天目", 16, 18, 1, DYTM, "PDF 59-60; 盈差 16 from 金鏡 卷五's 甲寅 上元 (the printed 216 is ≡ 0 mod 18); OPEN: a yearly step (統宗; 金鏡's procedure) or 12 years (金鏡's 天目周率 216: the next entry); no book example"],
    ["大游天目 12年", 106, 216, 12, DYTM, "OPEN alternative to the yearly 大游天目: 12 years per position (金鏡 卷五 天目周率 216 = 12 × 18; 盈差 106 on the same 甲寅 上元); no book example"],
    ["太陰黑旗", 15, 36, 3, BR_FROM(11, -1), "PDF 88; untested (no book example)"],
    ["八門值事", 0, 240, 30, ["開門", "休門", "生門", "傷門", "杜門", "景門", "死門", "驚門"], "PDF 21-22 (no 盈差); 24 book years checked"],
    ["九星值符", 0, 90, 10, ["天蓬", "天芮", "天衝", "天輔", "天禽", "天心", "天柱", "天任", "天英"], "PDF 23, 50-53; 1634 天禽 checked"],
    ["文昌九宮", 0, 270, 30, ["1宮 文昌", "2宮 玄鳳", "3宮 明維", "4宮 陰德", "5宮 招搖", "6宮 華明", "7宮 玄武", "8宮 玄冥", "9宮 雄明"], "PDF 53"],
    ["陽九", 130, 4560, 456, [f"小元 {i + 1}" for i in range(10)], "PDF 73-74; 邦 (金鏡 卷七): 寅 順, 38 years each (printed 十三年移一邦; 456 / 12 = 38)"],
    ["百六", 2050, 4320, 288, [f"小限 {i + 1}" for i in range(15)], "PDF 73-74; 邦 (金鏡 卷七): 寅 順, 24 years each"],
]
# 絳宮 = 交州 (金鏡 卷八 九宮分野 and the 統宗's 分野 text, PDF 64-68; the 統宗's 年神 text, PDF 57, says 并州)
ZHOU_EXTRA = {"絳宮": "交州", "明堂": "益州", "玉堂": "幽州"}
# the 陽九 / 百六 邦 (金鏡 卷七): 12 邦 from 寅, 38 / 24 years each within the 小元 / 小限
BANG = {"陽九": 38, "百六": 24}


def movingJson(N, c):
    out = []
    for name, yc, cyc, step, seq, note in MOVING:
        r = mod1(N + yc, cyc)
        at = seq[(r - 1) // step]
        pm = re.match(r"^(\d)宮", at)
        e = {"name": name, "at": at, "zhou": PAL_ZHOU[int(pm.group(1))] if pm else ZHOU_EXTRA.get(at, ""), "remainder": r, "yearsIn": ((r - 1) % step) + 1, "of": step, "note": note}
        if name in BANG:
            e["bang"] = BRANCHES[(2 + ((r - 1) % step) // BANG[name]) % 12]
        out.append(e)
    out.insert(9, {"name": "小游", "at": f"{c['taiyi']}宮", "zhou": PAL_ZHOU[c["taiyi"]], "remainder": mod1(N, 24), "yearsIn": ((c["ju"] - 1) % 3) + 1, "of": 3, "note": "= the 年計 太乙 (PDF 60)"})
    return out


# ------------------------------------------------------------------ hexagrams (PDF 70-72, 97-99, 203-205)
TRI_BITS = {"乾": "111", "兌": "110", "離": "101", "震": "100", "巽": "011", "坎": "010", "艮": "001", "坤": "000"}


def hexBits(kw):
    return TRI_BITS[ZHOUYI[kw - 1][4]] + TRI_BITS[ZHOUYI[kw - 1][3]]


def kwOfBits(b):
    for r in ZHOUYI:
        if TRI_BITS[r[4]] + TRI_BITS[r[3]] == b:
            return r[0]
    raise ValueError("internal: hexagram")


def kwOfName(n):
    return next(r for r in ZHOUYI if r[1] == n)[0]


def kwOfTris(up, lo):
    return next(r for r in ZHOUYI if r[3] == up and r[4] == lo)[0]


def lineLabel(bits, i):
    yy = "九" if bits[i] == "1" else "六"
    return "初" + yy if i == 0 else "上" + yy if i == 5 else yy + "二三四五"[i - 1]


def hexJson(kw):
    return {"kw": kw, "name": ZHOUYI[kw - 1][1], "longName": ZHOUYI[kw - 1][2], "lines": hexBits(kw)}


def flip(b, i):
    return b[:i] + ("0" if b[i] == "1" else "1") + b[i + 1:]


def movingLineOf(bits, b):
    yang = b % 2 == 0
    want = "1" if yang else "0"
    idx = []
    for i in range(6):
        j = i if yang else 5 - i
        if bits[j] == want:
            idx.append(j)
    if not idx:
        return {"line": b % 6 if yang else 5 - (b % 6), "fallback": True}
    return {"line": idx[b % len(idx)], "fallback": False}


YUN_ORDER = ["乾", "坤", "否", "泰", "震", "巽", "恆", "益", "坎", "離", "既濟", "未濟", "艮", "兌", "損", "咸", "大壯", "无妄", "需", "訟", "大畜", "遯", "觀", "升", "晉",
             "明夷", "萃", "臨", "豫", "復", "比", "師", "剝", "謙", "小畜", "姤", "同人", "大有", "夬", "履", "解", "屯", "小過", "頤", "家人", "鼎", "中孚", "大過", "豐", "噬嗑", "歸妹",
             "隨", "節", "困", "渙", "井", "漸", "蠱", "旅", "賁", "蹇", "蒙", "睽", "革"]
YUN_GROUP = [["天地否泰", 4], ["男女交親", 12], ["陽晶守政", 6], ["陰毳權衡", 6], ["資育還原", 6], ["造化行天", 6], ["剛中健至", 4], ["群愚位賢", 4],
             ["德義順命", 6], ["姤盛留天", 6], ["寡陽相搏", 2], ["物極元終", 2]]
YUN_LINE = ["建功立德之限", "時之正旺", "內極 (災)", "", "時之已過 (君弱臣強)", "外極 (亡)"]


def yunGua(Y):
    pos = M(Y + 1196, 11520)
    cyc = pos + 1
    for i in range(64):
        kw = kwOfName(YUN_ORDER[i])
        b = hexBits(kw)
        hexStart = Y - pos
        ln = sum(36 if b[k] == "1" else 24 for k in range(6))
        if pos >= ln:
            pos -= ln
            continue
        g, acc = 0, 0
        while acc + YUN_GROUP[g][1] <= i:
            acc += YUN_GROUP[g][1]
            g += 1
        for k in range(6):
            d = 36 if b[k] == "1" else 24
            if pos < d:
                return {"cycleYear": cyc, "order": i + 1, "group": YUN_GROUP[g][0], "hexagram": hexJson(kw), "line": lineLabel(b, k), "lineYears": [Y - pos, Y - pos + d - 1],
                        "yearInLine": pos + 1, "hexYears": [hexStart, hexStart + ln - 1], "lineNote": YUN_LINE[k]}
            pos -= d
    raise ValueError("internal: 運卦")


def liunianGua(N, yb):
    kw = mod1(N, 64)
    b = hexBits(kw)
    mv = movingLineOf(b, yb)
    zb = flip(b, mv["line"])
    zkw = kwOfBits(zb)
    months = []
    for m in range(12):
        onZhi, i = m >= 6, (mv["line"] + (m % 6)) % 6
        months.append({"month": m + 1, "branch": BRANCHES[m], "hexagram": ZHOUYI[zkw - 1][1] if onZhi else ZHOUYI[kw - 1][1], "line": lineLabel(zb if onZhi else b, i)})
    return {"number": kw, "hexagram": hexJson(kw), "movingLine": lineLabel(b, mv["line"]), "countFallback": mv["fallback"], "zhiGua": hexJson(zkw), "months": months}


ORDER8 = ["乾", "離", "艮", "震", "兌", "坤", "坎", "巽"]


def xiaoyouGua(N):
    lo, up, line = ORDER8[M(N - 1, 192) // 24], ORDER8[M(N - 1, 24) // 3], M(N - 1, 24) // 4
    kw = kwOfTris(up, lo)
    return {"inner": lo, "outer": up, "hexagram": hexJson(kw), "movingLine": lineLabel(hexBits(kw), line)}


def dayouGua(N):
    r = mod1(N + 44, 288)
    lo = PAL_TRI[[7, 8, 9, 1, 2, 3, 4, 6][(r - 1) // 36]]
    up = ["坤", "坎", "巽", "乾", "離", "艮", "震", "兌"][(mod1(N + 60, 80) - 1) // 10]
    line = ((r - 1) % 36) // 6
    kw = kwOfTris(up, lo)
    return {"inner": lo, "outer": up, "hexagram": hexJson(kw), "movingLine": lineLabel(hexBits(kw), line)}


# ------------------------------------------------------------------ calendar boundaries
def taiyiYear(jdUt, localDay, rule):
    c = calendarFromJd(jdUt)["year"]
    if rule == "daxue":
        return c + 1 if jdUt >= sunAtLon(255, julianDay(c, 12, 7)) else c
    if rule == "dongzhi":
        return c + 1 if jdUt >= sunAtLon(270, julianDay(c, 12, 21)) else c
    if rule == "lichun":
        return c if jdUt >= sunAtLon(315, julianDay(c, 2, 4)) else c - 1
    ly = calendarFromJd(localDay)["year"]
    return ly if localDay >= cnyDay(ly) else ly - 1


def lastSolstice(jdUt):
    c = calendarFromJd(jdUt)["year"]
    dz = sunAtLon(270, julianDay(c, 12, 21))
    if jdUt >= dz:
        return [dz, 0]
    xz = sunAtLon(90, julianDay(c, 6, 21))
    if jdUt >= xz:
        return [xz, 1]
    return [sunAtLon(270, julianDay(c - 1, 12, 21)), 0]


def ymdOfDay(D):
    c = calendarFromJd(D)
    return f"{js_str(c['year'])}-{c['month']:02d}-{c['day']:02d}"


# ------------------------------------------------------------------ 命法 (卷六, PDF 198-205)
EL_IDX = {"木": 0, "火": 1, "土": 2, "金": 3, "水": 4}
EL_NAME = ["木", "火", "土", "金", "水"]
SHENGCHENG = [11, 9, 15, 13, 7]
STEM_EL = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
BR_EL = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
HUAQI = [["土", 5, 6], ["金", 4, 5], ["水", 1, 8], ["木", 3, 11], ["火", 2, 2]]
MING_PAL = ["命宮", "兄弟宮", "妻妾宮", "子孫宮", "財帛宮", "田宅宮", "官祿宮", "奴僕宮", "疾厄宮", "福祿宮", "相貌宮", "父母宮"]


def scOf(gzi):
    s, b, ny = gzi % 10, gzi % 12, EL_IDX[nayinElement(gzi)]
    return {"ganzhi": gz(gzi), "stem": SHENGCHENG[STEM_EL[s]], "branch": SHENGCHENG[BR_EL[b]], "nayin": SHENGCHENG[ny], "nayinElement": EL_NAME[ny],
            "sum": SHENGCHENG[STEM_EL[s]] + SHENGCHENG[BR_EL[b]] + SHENGCHENG[ny]}


def xianList(stem, d):
    el, n, st = HUAQI[stem % 5]
    lst = [{"branch": BRANCHES[M(st + d * i, 12)], "ages": [1, n] if i == 0 else [n + 1 + 10 * (i - 1), n + 10 * i]} for i in range(12)]
    return {"stem": STEMS[stem], "huaqi": el, "number": n, "start": BRANCHES[st], "daxian": lst}


def xianAt(n, st, d, age):
    return M(st + d * (0 if age <= n else 1 + (age - n - 1) // 10), 12)


def guaPeriods(kw, mvLine):
    b = hexBits(kw)
    zb = flip(b, mvLine)
    zkw = kwOfBits(zb)
    out, age = [], 1
    for h, bits in [[kw, b], [zkw, zb]]:
        for k in range(6):
            i = (mvLine + k) % 6
            d = 9 if bits[i] == "1" else 6
            out.append({"hexagram": ZHOUYI[h - 1][1], "line": lineLabel(bits, i), "ages": [age, age + d - 1]})
            age += d
    return out


# ------------------------------------------------------------------ the command
TY_OPTIONS = [
    ["epoch", "epoch", ["tongzong", "qianyan", "taojin", "jinjing"]], ["year-start", "yearStart", ["daxue", "dongzhi", "lichun", "cny"]], ["month-basis", "monthBasis", ["jie", "lunar"]],
    ["day-anchor", "dayAnchor", ["zhengde", "shangyuan"]], ["hour-count", "hourCount", ["jiazi", "solstice"]], ["day-dun", "dayDun", ["yang", "solstice"]],
    ["yan-rule", "yanRule", ["shiji", "wenchang"]], ["yangjiu-stem", "yangjiuStem", ["month", "shouqi"]], ["hour-doors", "hourDoors", ["tongzong", "jinjing"]]]


def tyOpt(a, k, vals):
    v = vals[0] if k not in a else "" if a[k] is True else js_str(a[k])
    if v not in vals:
        raise ValueError(f"--{k} {'|'.join(vals)}")
    return v


MOMENT_KEYS = ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar"]
TY_SOURCES = {
    "book": "統宗 = 《太乙神數》(此書係《太乙數統宗大全》原版), 罹軒 點校, 中州古籍出版社 1993; cited by PDF page (two printed pages per PDF page)",
    "count": "積年 PDF 15, 19-20 (inclusive count; 1666 = 局55, PDF 155); 積月 PDF 16, 20; 積日 PDF 16, 20 (正德五年正月初七 甲子 = 上元第一紀); 積時 PDF 20",
    "plate": "太乙 PDF 20; 文昌 PDF 20-21 (陰局 from 寅: 立成 PDF 153-154); 計神 PDF 21; 始擊 PDF 25-26 (第五); 算 PDF 26 (第七); 大將/參將 PDF 26 (第八); 定目 PDF 26 (第九), 24-25",
    "table": "太乙七十二局立成曆 PDF 151-154 (both tables reproduced; misprints in tests/oracles/check_taiyi_books.ts)",
    "conditions": "掩 迫 擊 關 囚 格 對 挾 四郭固 四郭杜 PDF 37-41; 將發 PDF 42; 二目相關 PDF 47; 命法 restatement PDF 199-200. 四郭固/四郭杜 and 將發 follow loose book definitions",
    "suan": "和/不和 PDF 33; 統宗 (金鏡) and 命法 label lists PDF 33-34, 198 (they overlap and contradict; printed as given); 金鏡 (四庫) lists: 金鏡 卷二 推隂陽和不和; 長短 PDF 43; 單孤 PDF 44; 三才 PDF 35, 44; 五音 PDF 35-36",
    "moving": "三基 五福 PDF 55-57; 天乙 地乙 值符 四神 PDF 57-59; 大游 小游 PDF 59-60; 太陰 PDF 88; 八門 PDF 21-22; 九星 PDF 50-53; 文昌九宮 PDF 53; 陽九 百六 PDF 73-74; 五福 and 大游天目 盈差, 陽九/百六 邦, 絳宮 交州: 金鏡 卷五, 卷七, 卷八",
    "hexagrams": "運卦 PDF 97-98 (爻 36/24 years); 流年太歲值卦 PDF 99; 小游卦 PDF 71-72 and 大游卦 PDF 70-71 (numbers partly unsure)",
    "ming": "命宮/身宮 PDF 201; 陽九限 PDF 202; 百六限 PDF 203; 卦限, 流年卦, 月卦 PDF 203-205; stars in the 12 palaces not computable (the book does not say which 計)",
}


def yearBlock(Y, epoch, o):
    N = Y + epoch
    ju, r, yb = mod1(N, 72), mod1(N, 360), M(Y - 4, 12)
    c = tyCore(ju, 0, yb)
    count = countJson("年計", "積年", N, r, ju, 0, yb, M(Y - 4, 60), f"積年 = Y + {epoch}; 局 = 積年 mod 72 (1-72), 紀 = ⌈(積年 mod 360)/60⌉, 元 = ⌈(積年 mod 360)/72⌉")
    plate = plateJson(c, o["yanRule"])
    ti = c["taiyi"]
    suiGe = (ti == 3 and yb in (7, 8)) or (ti == 4 and yb == 9) or (ti == 8 and yb == 6) or (ti == 9 and yb in (10, 11))
    return {"N": N, "c": c, "count": count, "plate": plate,
            "year": {"taiyiYear": Y, "ganzhi": gz(M(Y - 4, 60)), "taisui": BRANCHES[yb], "taiyin": BRANCHES[M(yb - 2, 12)], "suiGeTaiyi": suiGe}}


def summary(count, p):
    def s(x):
        return f"{x['value']} (大{x['da']} 參{x['can']}; {x['he']}{' ' + x['heKind'] if x['heKind'] else ''}, {x['length']}, {x['sancai']}{', 杜' if x['du'] else ''})"
    conds = [f"{x['name']} {x['who']}{' ' + x['where'] if x['where'] else ''}" for x in p["conditions"]]
    t = p["taiyi"]
    return [
        f"{count['kind']} {count['ganzhi']}: {count['unit']} {count['accumulated']}, {count['jiName']} {count['yuan']} 第{count['ju']}局 {count['dun']}",
        f"太乙 {t['palace']}宮 ({t['trigram']}, {t['zhou']}) {t['kaozhi']}; 文昌 {p['wenchang']['name']}; 計神 {p['jishen']}; 始擊 {p['shiji']['name']}; 定目 {p['dingmu']['name']}",
        f"主算 {s(p['suan']['zhu'])}; 客算 {s(p['suan']['ke'])}; 定算 {s(p['suan']['ding'])}",
        f"{'; '.join(conds) if conds else 'no 掩 迫 關 囚 擊 格 對'}; {'將發' if p['jiangFa'] else '將不發'}",
    ]


YEAR_RULE = {"daxue": "the 太乙 year starts at 大雪 (the 子 month; 明太乙歲本論建子為正術, PDF 100)", "dongzhi": "the 太乙 year starts at 冬至 (--year-start dongzhi)",
             "lichun": "the year starts at 立春 (--year-start lichun; modern software)", "cny": "the year starts at 正月初一 (--year-start cny)"}
DOORS = ["開門", "休門", "生門", "傷門", "杜門", "景門", "死門", "驚門"]
# 時計 doors of 金鏡 (卷一 推八門用法, 張良): 陽 開 生 驚 休, 陰 杜 死 傷 景, 30 時 each (indexes into DOORS)
JJ_DOORS = [[0, 2, 7, 1], [4, 6, 3, 5]]
JJ_DOOR_NOTE = "--hour-doors jinjing: the 值事門 by 金鏡 卷一 (張良: 陽遁 開 生 驚 休, 陰遁 杜 死 傷 景, 30 時 each), put on 太乙; 金鏡 does not lay out the other doors, so they run in the eight-door order"
CLOCKWISE = [1, 8, 3, 4, 9, 2, 7, 6]


def doorsJson(door, taiyi):
    k = CLOCKWISE.index(taiyi)
    return {"zhishi": DOORS[door], "byPalace": [{"palace": p, "door": DOORS[M(door + j - k, 8)]} for j, p in enumerate(CLOCKWISE)]}


def taiyiText(d):
    """--text: the printed layout, built from the JSON only (so the three ports print the same)"""
    L = list(d["summary"])
    if "plate" in d:
        L.append("盤 " + "; ".join(f"{b['at']}{b['palace'] or ''}: {' '.join(b['here'])}" for b in d["plate"]["board"] if b["here"]))
    if "moving" in d:
        L.append("神 " + "; ".join(f"{m['name']} {m['at']}" for m in d["moving"]))
    if "doors" in d:
        L.append(f"門 值事 {d['doors']['zhishi']}: " + " ".join(f"{x['palace']}{x['door']}" for x in d["doors"]["byPalace"]))
    if "hexagrams" in d:
        h = d["hexagrams"]
        y = h["yunGua"]
        L.append(f"卦 運卦 {y['hexagram']['longName']} {y['line']} {y['lineYears'][0]}..{y['lineYears'][1]}; 流年 {h['liunian']['hexagram']['longName']} {h['liunian']['movingLine']} → "
                 f"{h['liunian']['zhiGua']['longName']}; 小游 {h['xiaoyou']['hexagram']['longName']} {h['xiaoyou']['movingLine']}; 大游 {h['dayou']['hexagram']['longName']} {h['dayou']['movingLine']}")
    if "ming" in d:
        m = d["ming"]
        b, j, g = m["baiLiu"], m["yangJiu"], m["guaXian"]
        L.append("宮 " + " ".join(x["name"] + x["branch"] for x in m["palaces"]))
        L.append(f"限 百六 {b['huaqi']}{b['number']} 起{b['start']}; 陽九 {j['huaqi']}{j['number']} 起{j['start']}; 卦限 "
                 + ", ".join(f"{x['hexagram']}{x['line']} {x['ages'][0]}-{x['ages'][1]}" for x in g["periods"]))
        if "target" in m:
            t = m["target"]
            gx = t["guaXian"]["hexagram"] + t["guaXian"]["line"] if t["guaXian"] else "—"
            L.append(f"{t['year']}: {t['age']}歲 {t['stage']}; 百六 大限 {t['baiLiuDaxian']} 小限 {t['baiLiuXiaoxian']}; 陽九 {t['yangJiuDaxian']}; 卦限 {gx}; "
                     f"流年卦 {t['liunianGua']['hexagram']['longName']} {t['liunianGua']['movingLine']}")
    for n in d["notes"]:
        L.append("note: " + n)
    return "\n".join(L) + "\n"


def taiyiCmd(a, cx):
    o = {}
    for k, n, v in TY_OPTIONS:
        o[n] = tyOpt(a, k, v)
    lateZi = bool(a.get("late-zi"))
    ji = tyOpt(a, "ji", ["year", "month", "day", "hour"])
    hasMoment = any(k in a for k in MOMENT_KEYS)
    epochAlias = o["epoch"] == "jinjing"
    if epochAlias:
        o["epoch"] = "qianyan"
    epoch = TY_EPOCH[o["epoch"]]
    options = {**o, "lateZi": lateZi}
    notes = []
    if o["epoch"] != "tongzong":
        notes.append(f"NON-DEFAULT epoch {EPOCH_TEXT[o['epoch']]}: 紀/局 shift against the book's own examples")
    if epochAlias:
        notes.append("--epoch jinjing is the old name of --epoch qianyan (金鏡 itself uses the tongzong count)")
    if "ju" in a or "dun" in a or "branch" in a:
        if "ju" not in a:
            raise ValueError("--dun/--branch go with --ju")
        if "year" in a or "ji" in a or "ming" in a or hasMoment:
            raise ValueError("--ju N [--dun yang|yin] [--branch 子…亥] gives one 局 of the 立成 tables: not with --year, --ji, --ming or a moment")
        js = js_str(a["ju"])
        if not re.fullmatch(r"[0-9]{1,2}", js) or int(js) < 1 or int(js) > 72:
            raise ValueError("--ju 1-72")
        dun = tyOpt(a, "dun", ["yang", "yin"])
        yin = 1 if dun == "yin" else 0
        bs = "" if "branch" not in a else js_str(a["branch"])
        br = (int(js) - 1) % 12 if "branch" not in a else (BRANCHES.index(bs) if bs in BRANCHES else -1)
        if br < 0:
            raise ValueError("--branch 子|丑|寅|卯|辰|巳|午|未|申|酉|戌|亥 (the branch of the 計, for 定目; default the 局's own year branch)")
        c = tyCore(int(js), yin, br)
        plate = plateJson(c, o["yanRule"])
        return {"input": {"mode": "ju", "ju": int(js), "dun": dun, "branch": BRANCHES[br], "options": options}, "plate": plate,
                "summary": summary({"kind": "立成", "ganzhi": BRANCHES[br], "unit": "局", "accumulated": int(js), "jiName": "", "yuan": "", "ju": int(js), "dun": DUN[yin]}, plate)[1:],
                "notes": notes, "sources": TY_SOURCES}
    Yin = None
    if "year" in a:
        ys = js_str(a["year"])
        if not re.fullmatch(r"-?[0-9]{1,4}", ys):
            raise ValueError("--year Y: a whole year -9999..9999 (astronomical: 1 BC = 0)")
        Yin = int(ys)
    if "ming" in a:
        if a["ming"] is not True:
            raise ValueError("--ming takes no value (it uses the moment flags as the birth)")
        if "ji" in a:
            raise ValueError("--ming does not take --ji (the birth's 年/日/時計 are all given)")
        if "date" not in a and "utc" not in a and "jd" not in a:
            raise ValueError("--ming needs the birth: --date YYYY-MM-DD --time HH:MM --tz Z (or --utc / --jd)")
        if "sex" not in a:
            raise ValueError("--ming needs --sex m|f")
        return mingCmd(a, cx, o, options, lateZi, epoch, Yin, notes)
    if "sex" in a:
        raise ValueError("--sex goes with --ming")
    if Yin is not None:
        if ji != "year":
            raise ValueError("--year gives the 年計; --ji month|day|hour need a moment (--date/--time/--tz)")
        if hasMoment:
            raise ValueError("give either --year Y or a moment (--date/--time/--tz), not both")
    if ji == "year":
        t, Y = None, Yin
        if Yin is None:
            t = cx["moment"](a)
            Y = taiyiYear(t["jdUt"], t["localDay"], o["yearStart"])
        yb = yearBlock(Y, epoch, o)
        inp = {"mode": "year", "year": Y, "options": options}
        if t:
            inp["moment"] = cx["inputEcho"](t)
            inp["yearRule"] = YEAR_RULE[o["yearStart"]]
        N = yb["N"]
        return {"input": inp, "count": yb["count"], "year": yb["year"], "plate": yb["plate"], "moving": movingJson(N, yb["c"]), "doors": doorsJson(M(N - 1, 240) // 30, yb["c"]["taiyi"]),
                "hexagrams": {"yunGua": yunGua(Y), "liunian": liunianGua(N, M(Y - 4, 12)), "xiaoyou": xiaoyouGua(N), "dayou": dayouGua(N),
                              "note": "運卦 and 流年卦 follow the book's examples; 小游卦 and 大游卦 are EXPERIMENTAL (the printed 盈差 and trigram orders are partly unsure)"},
                "summary": summary(yb["count"], yb["plate"]), "notes": notes, "sources": TY_SOURCES}
    t = cx["moment"](a)
    blk = subYear(ji, t, o, lateZi, epoch, notes)
    if ji == "hour" and o["hourDoors"] == "jinjing":
        notes.append(JJ_DOOR_NOTE)
    out = {"input": {"mode": ji, "options": options, "moment": cx["inputEcho"](t)}, "calendar": blk["calendar"], "count": blk["count"], **blk["extra"], "plate": blk["plate"]}
    if blk.get("doors"):
        out["doors"] = blk["doors"]
    out["summary"] = summary(blk["count"], blk["plate"])
    out["notes"] = notes
    out["sources"] = TY_SOURCES
    return out


def subYear(ji, t, o, lateZi, epoch, notes):
    p = fourPillars(t["jdUt"], t["localDay"], t["hours"], lateZi)
    J = t["localDay"] + (1 if t["hours"] >= 23 and not lateZi else 0)
    hb = math.floor((t["hours"] + 1) / 2) % 12
    calendar = {"date": ymdOfDay(t["localDay"]), "pillars": {"year": p["year"], "month": p["month"], "day": p["day"], "hour": p["hour"]}, "shichen": BRANCHES[hb] + "時"}
    if ji == "month":
        if o["monthBasis"] == "jie":
            k = p["monthIdx"] % 12
            Y = taiyiYear(t["jdUt"], t["localDay"], "daxue")
            basis = "month by 節 (the month pillar); the 子 month opens the 太乙 year"
        else:
            lu = lunarFromDay(J)
            k = M(lu["month"] + 1, 12)
            Y = lu["year"] + 1 if lu["month"] >= 11 else lu["year"]
            basis = f"lunar month {'閏' if lu['leap'] else ''}{lu['month']} (天正十一月 = k 0{'; a leap month counts as its own number' if lu['leap'] else ''})"
        N = Y + epoch
        Mm = (N - 1) * 12 + k
        ju, r = M(Mm, 72) + 1, M(Mm, 360) + 1
        c = tyCore(ju, 0, k)
        count = countJson("月計", "積月", Mm, r, ju, 0, k, M((Y + 10153917 - 1) * 12 + k, 60), "積月 = (積年 - 1) × 12 + k (k = 0 for the 子 month); 局 = 積月 mod 72 + 1")
        return {"calendar": calendar, "count": count, "plate": plateJson(c, o["yanRule"]), "extra": {"month": {"taiyiYear": Y, "accumulatedYears": N, "k": k, "basis": basis}}}
    if ji == "day":
        anchor = 2272631 if o["dayAnchor"] == "zhengde" else 2272391
        D = J - anchor
        dayIdx = M(J + 49, 60)
        yin = 0
        if o["dayDun"] == "solstice":
            yin = lastSolstice(t["jdUt"])[1]
            notes.append("NON-BOOK --day-dun solstice: 陰遁 after 夏至 for the 日計 (the book uses 陰遁 for the 時計 only, PDF 20-21)")
        ju, r = M(D, 72) + 1, M(D, 360) + 1
        c = tyCore(ju, yin, dayIdx % 12)
        count = countJson("日計", "積日", D, r, ju, yin, dayIdx % 12, dayIdx,
                          "積日 = JDN - 2272631 (正德五年正月初七 甲子 = 上元第一紀 局1, PDF 20); 局 = 積日 mod 72 + 1" if o["dayAnchor"] == "zhengde" else
                          "積日 = JDN - 2272391 (the book's 上元 積日 constants, 盈差 240 days, PDF 16, 20); 局 = 積日 mod 72 + 1")
        return {"calendar": calendar, "count": count, "plate": plateJson(c, o["yanRule"]), "extra": {"day": {"jdn": J, "date": ymdOfDay(J), "anchor": o["dayAnchor"]}}}
    sj, sk = lastSolstice(t["jdUt"])
    h = hb + 1
    Jh = t["localDay"] + (1 if t["hours"] >= 23 else 0)
    dayIdx = M(Jh + 49, 60)
    offDays = t["localDay"] - 0.5 + t["hours"] / 24 - t["jdUt"]
    sl = sj + offDays + 0.5
    sday = math.floor(sl)
    if (sl - sday) * 24 >= 23:
        sday += 1
    d = Jh - sday + 1
    T = (d - 1) * 12 + h if o["hourCount"] == "solstice" else dayIdx * 12 + h
    ju, r = mod1(T, 72), mod1(T, 360)
    c = tyCore(ju, sk, hb)
    count = countJson("時計", "積時", T, r, ju, sk, hb, M(dayIdx * 12 + hb, 60),
                      "積時 = (days from the solstice day, that day = 1, - 1) × 12 + the hour (子 = 1) (--hour-count solstice: the 統宗's sentence, PDF 20, which drops 金鏡's 二至時數 term); 局 = 積時 mod 72 (1-72)" if o["hourCount"] == "solstice" else
                      "積時 = (days since the last 甲子 day) × 12 + the hour (子 = 1): continuous 甲子 hours (張良's rule, 金鏡 卷一; fits every worked hour plate of 金鏡 and the 統宗); 局 = 積時 mod 72 (1-72)")
    q = M(T - 1, 120) // 30
    door = JJ_DOORS[sk][q] if o["hourDoors"] == "jinjing" else (0 if sk == 0 else 4) + q
    return {"calendar": calendar, "count": count, "plate": plateJson(c, o["yanRule"]), "doors": doorsJson(door, c["taiyi"]),
            "extra": {"hour": {"solstice": "冬至" if sk == 0 else "夏至", "solsticeUtc": isoFromJd(sj), "solsticeDay": ymdOfDay(sday), "dayCount": d, "hourNumber": h,
                               "rule": "陽遁 after 冬至" if sk == 0 else "陰遁 after 夏至 (PDF 20-21)"}}}


def mingCmd(a, cx, o, options, lateZi, epoch, Yin, notes):
    male = cx["sexOf"](a)
    t = cx["moment"](a)
    p = fourPillars(t["jdUt"], t["localDay"], t["hours"], lateZi)
    ys, yb, mb, db, hb = p["yearIdx"] % 10, p["yearIdx"] % 12, p["monthIdx"] % 12, p["dayIdx"] % 12, p["hourIdx"] % 12
    yangYear = ys % 2 == 0
    fwd = male == yangYear
    dr = 1 if fwd else -1
    ming, shen = M(yb + dr * (hb - mb), 12), M(yb + dr * (db - mb), 12)
    sy = calendarFromJd(t["jdUt"])["year"]
    birthYear = sy if M(sy - 4, 60) == p["yearIdx"] else sy - 1
    scD, scH, scY, scM = scOf(p["dayIdx"]), scOf(p["hourIdx"]), scOf(p["yearIdx"]), scOf(p["monthIdx"])
    blSum = scD["sum"] + scH["sum"]
    n = mod1(blSum + 55, 60)
    sq = M(p["dayIdx"] - (n - 1), 60)
    sqStem, mdir = sq % 10, 1 if male else -1
    bai = xianList(sqStem, mdir)
    _, bn, bst = HUAQI[sqStem % 5]
    yjStem = p["monthIdx"] % 10 if o["yangjiuStem"] == "month" else sqStem
    yj = xianList(yjStem, mdir)
    _, yn, yst = HUAQI[yjStem % 5]
    gSum = scY["sum"] + scM["sum"] + scD["sum"] + scH["sum"]
    gkw = mod1(gSum + 55, 64)
    gmv = movingLineOf(hexBits(gkw), sq % 12)
    res = {
        "birth": {"pillars": {"year": p["year"], "month": p["month"], "day": p["day"], "hour": p["hour"]}, "sex": "男" if male else "女",
                  "kind": ("陽" if yangYear else "陰") + ("男" if male else "女"), "birthYear": birthYear},
        "mingGong": BRANCHES[ming], "shenGong": BRANCHES[shen], "direction": "順 (陽男陰女)" if fwd else "逆 (陰男陽女)",
        "palaces": [{"name": nm, "branch": BRANCHES[M(ming + dr * i, 12)]} for i, nm in enumerate(MING_PAL)],
        "shengcheng": {"year": scY, "month": scM, "day": scD, "hour": scH},
        "baiLiu": {"sum": blSum, "plus55": blSum + 55, "remainder": n, "shouqi": gz(sq), **bai,
                   "xiaoxianRule": f"小限 1 year per branch, {'男逆' if male else '女順'}, from {BRANCHES[bst]} at age {bn}"},
        "yangJiu": {"basis": "the birth month's stem (「取當起之月」, PDF 202)" if o["yangjiuStem"] == "month" else "the 受氣 stem (--yangjiu-stem shouqi)", **yj},
        "guaXian": {"sum": gSum, "plus55": gSum + 55, "number": gkw, "hexagram": hexJson(gkw), "movingLine": lineLabel(hexBits(gkw), gmv["line"]), "countFallback": gmv["fallback"],
                    "periods": guaPeriods(gkw, gmv["line"])},
    }
    if Yin is not None:
        age = Yin - birthYear + 1
        if age < 1:
            raise ValueError("--year is before the birth year")
        bl, xx, yjx = xianAt(bn, bst, mdir, age), M(bst - mdir * (age - bn), 12), xianAt(yn, yst, mdir, age)
        per = next((x for x in res["guaXian"]["periods"] if x["ages"][0] <= age <= x["ages"][1]), None)
        ln = mod1(gkw + age, 64)
        lb = hexBits(ln)
        lmv = movingLineOf(lb, bl)
        months = []
        for m in range(12):
            kw = mod1(ln + 2 + m + 1, 64)
            mv = movingLineOf(hexBits(kw), (m + 2) % 12)
            months.append({"month": m + 1, "branch": BRANCHES[(m + 2) % 12], "number": kw, "hexagram": ZHOUYI[kw - 1][1], "movingLine": lineLabel(hexBits(kw), mv["line"])})
        res["target"] = {"year": Yin, "age": age, "ageRule": "虛歲: 1 in the birth year (立春 year), +1 each year", "baiLiuDaxian": BRANCHES[bl], "baiLiuXiaoxian": BRANCHES[xx],
                         "yangJiuDaxian": BRANCHES[yjx],
                         "stage": "初限 (1-25)" if age <= 25 else "中限 (26-50)" if age <= 50 else "末限 (51-75)" if age <= 75 else "",
                         "guaXian": per, "liunianGua": {"number": ln, "hexagram": hexJson(ln), "movingLine": lineLabel(lb, lmv["line"]), "countFallback": lmv["fallback"],
                                                        "rule": "出身卦 + age (mod 64); 動爻 from the 百六 大限 branch"},
                         "monthGua": months}
        if age < bn:
            notes.append(f"age {age} is before the first 百六 限 ends ({bn}): the 小限 is counted back from {BRANCHES[bst]} (the book starts it at age {bn})")
    yb2 = yearBlock(taiyiYear(t["jdUt"], t["localDay"], o["yearStart"]), epoch, o)
    dayB = subYear("day", t, o, lateZi, epoch, notes)
    hourB = subYear("hour", t, o, lateZi, epoch, notes)
    res["plates"] = {"year": {"count": yb2["count"], "plate": yb2["plate"]}, "day": {"count": dayB["count"], "plate": dayB["plate"]}, "hour": {"count": hourB["count"], "plate": hourB["plate"]}}
    notes.append("命法: the stars in the 12 palaces are not placed (the book does not say which 計 they come from nor how a palace becomes a branch); 日卦 (月卦 + the day's 干支 number) is left to the reader; 飛祿/飛馬 not computed")
    notes.append("命宮/身宮 use the month pillar's branch (by 節); the book's example writes 正月 = 寅")
    inp = {"mode": "ming", "options": options, "moment": cx["inputEcho"](t)}
    if Yin is not None:
        inp["year"] = Yin
    return {"input": inp, "ming": res,
            "summary": [f"命宮 {BRANCHES[ming]}, 身宮 {BRANCHES[shen]} ({'順' if fwd else '逆'}); 受氣 {gz(sq)}; 百六 {bai['huaqi']}{bai['number']} 起{bai['start']}; 出身卦 {ZHOUYI[gkw - 1][2]} {lineLabel(hexBits(gkw), gmv['line'])}"],
            "notes": notes, "sources": TY_SOURCES}
