# 紫微斗數 chart construction (安星). Default rules = 紫微斗數全書 / common modern practice; variants are options.
# See ziwei-doushu/references/anxing-rules.md for the rule text and sources.  Port of ts/src/ziwei.ts.
import math
from .calendar import STEMS, BRANCHES, gz, gzIndex
from western.jscompat import UNDEF

PALACE_NAMES = ["命宮", "兄弟", "夫妻", "子女", "財帛", "疾厄", "遷移", "交友", "官祿", "田宅", "福德", "父母"]


def MOD(n, m=12):
    return n % m


BRIGHT = ["廟", "旺", "得", "利", "平", "不", "陷"]

# 納音 element of a sexagenary index -> 五行局 number (水2 木3 金4 土5 火6).
NAYIN = "金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
JU = {"水": [2, "水二局"], "木": [3, "木三局"], "金": [4, "金四局"], "土": [5, "土五局"], "火": [6, "火六局"]}


def nayinElement(n):
    return NAYIN[math.floor(MOD(n, 60) / 2)]


def B(s):
    return ["" if c == " " else c for c in s]


def Z(s):
    return s.split(" ")


BRIGHTNESS = {
    # order: 子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥
    "紫微": B("平廟旺旺得旺廟廟旺旺得旺"),
    "天機": B("廟陷得旺利平廟陷得旺利平"),
    "太陽": B("陷不旺廟旺旺旺得得平不陷"),
    "武曲": B("旺廟得利廟平旺廟得利廟平"),
    "天同": B("旺不利平平廟陷不旺平平廟"),
    "廉貞": B("平利廟平利陷平利廟平利陷"),
    "天府": B("廟廟廟得廟得旺廟得旺廟得"),
    "太陰": B("廟廟旺陷陷陷不不利旺旺廟"),
    "貪狼": B("旺廟平利廟陷旺廟平利廟陷"),
    "巨門": B("旺不廟廟陷旺旺不廟廟陷旺"),
    "天相": B("廟廟廟陷得得廟得廟陷得得"),
    "天梁": B("廟旺廟廟廟陷廟旺陷得廟陷"),
    "七殺": B("旺廟廟旺廟平旺廟廟旺廟平"),
    "破軍": B("廟旺得陷旺平廟旺得陷旺平"),
    "文昌": B("得廟陷利得廟陷利得廟陷利"),
    "文曲": B("得廟平旺得廟陷旺得廟陷旺"),
    "火星": B("陷得廟利陷得廟利陷得廟利"),
    "鈴星": B("陷得廟利陷得廟利陷得廟利"),
    "擎羊": B("陷廟 陷廟 陷廟 陷廟 "),
    "陀羅": B(" 廟陷 廟陷 廟陷 廟陷"),
}

BRIGHTNESS_QUANSHU = {
    "紫微": Z("平 廟 廟 旺 得 旺 廟 廟 旺 旺 得 旺"), "天機": Z("廟 陷 得 旺 利 平 廟 — 得 廟 利 平"), "太陽": Z("陷 不 旺 廟 旺 — 旺 得 得 平 不 陷"),
    "武曲": Z("旺 廟 得 利 廟 平 旺 廟 得 利 廟 平"), "天同": Z("旺 不 利 廟 平 廟 陷 不 旺 平 平 廟"), "廉貞": Z("平 利 平 平 利 陷 平 利 廟 平 利 陷"),
    "天府": Z("廟 廟 廟 得 廟 得 旺 廟 得 旺 廟 得"), "太陰": Z("廟 廟 陷 陷 陷 陷 不 得 利 旺 旺 廟"), "貪狼": Z("旺 利 平 得 廟 陷 旺 廟 平 利 廟 陷"),
    "巨門": Z("旺 不 廟 廟 平 — 旺 平 廟 廟 平 旺"), "天相": Z("廟 廟 廟 陷 平 得 得 得 廟 陷 得 得"), "天梁": Z("廟 旺 廟 廟 廟 平 廟 旺 陷 得 廟 陷"),
    "七殺": Z("— 廟 廟 旺 得 平 旺 — 廟 旺 廟 平"), "破軍": Z("廟 旺 得 陷 旺 平 廟 廟/旺 — 陷 旺 平"),
    "文昌": Z("得 廟 陷 旺 得 廟 陷 利 得 廟 陷 利"), "文曲": Z("廟 — 平 利 得 廟 陷 旺 得 廟 陷 旺"),
    "擎羊": Z("旺 廟 - 陷 廟 - 陷 廟 - 旺 廟 -"), "陀羅": Z("- — 不 - — 陷 - 廟 平 - 廟 —"),
    "火星": Z("陷 得 — 利 — — — — — — — —"), "鈴星": Z("陷 — — 廟 — — — — — — 廟 —"),
    "祿存": Z("廟 - 廟/得 廟 - 得 廟 - — — - 得"), "天馬": Z("- - 廟 - - — - - — - - —"),
}
BRIGHTNESS_LABEL = {
    "default": "全書 十二宮廟旺落陷圖 family (573本 pp.100–101) with modern fills in ~22 cells and a regular 火鈴 row (= iztro; anxing-rules §11.4)",
    "zhongzhou": "中州 (安星便檢表)", "quanshu": "全書 十二宮廟旺落陷圖 as printed (573本 pp.100–101; — = not listed in the book)",
}

BRIGHTNESS_ZHONGZHOU = {
    "紫微": Z("平 廟 廟 旺 陷? 旺 廟 廟 旺 平 閑 旺"), "天機": Z("廟 陷 旺 旺 廟 平 廟 陷 平 旺 廟 平"), "太陽": Z("陷 陷 旺 廟 旺 旺 廟 平 閑 閑 陷 陷"),
    "武曲": Z("旺 廟 閑 陷 廟 平 旺 廟 平 旺 廟 平"), "天同": Z("旺 陷 閑 廟 平 廟 陷 陷 旺 平 平 廟"), "廉貞": Z("平 旺 廟 閑 旺 陷 平 廟 廟 平 旺 陷"),
    "天府": Z("廟 廟 廟 平 廟 平 旺 廟 平 陷 廟 旺"), "太陰": Z("廟 廟 閑 陷 閑 陷 陷 平 平 旺 旺 廟"), "貪狼": Z("旺 廟 平 地 廟 陷 旺 廟 平 平 廟 陷"),
    "巨門": Z("旺 旺 廟 廟 平 平 旺 陷 廟 廟 旺 旺"), "天相": Z("廟 廟 廟 陷 旺 平 旺 閑 廟 陷 閑 平"), "天梁": Z("廟 旺 廟 廟 旺 陷 廟 旺 陷 地 旺 陷"),
    "七殺": Z("旺 廟 廟 陷 旺 平 旺 旺 廟 閑 廟 平"), "破軍": Z("廟 旺 陷 旺 旺 閑 廟 廟 陷 陷 旺 平"),
    "左輔": Z("旺 廟 廟 陷 廟 平 旺 廟 平 陷 廟 閑"), "右弼": Z("廟 廟 旺 陷 廟 平 旺 廟 閑 陷 廟 平"), "文昌": Z("旺 廟 陷 平 旺 廟 陷 平 旺 廟 陷 旺"),
    "文曲": Z("廟 廟 平 旺 廟 廟 陷 旺 平 廟 陷 旺"), "擎羊": Z("陷 廟 - 陷 廟 - 平 廟 - 陷 廟 -"), "陀羅": Z("- 廟 陷 - 廟 陷 - 廟 陷 - 廟 陷"),
    "火星": Z("平 旺 廟 平 閑 旺 廟 閑 陷 陷 廟 平"), "鈴星": Z("陷 陷 廟 廟 旺 旺 廟 旺 旺 陷 廟 廟"), "地空": Z("平 陷 陷 平 陷 廟 廟 平 廟 廟 陷 陷"),
    "地劫": Z("陷 陷 平 平 陷 閑 廟 平 廟 平 平 旺"), "祿存": Z("旺 - 廟 旺 - 廟 旺 - 廟 旺 - 廟"), "天馬": Z("- - 旺 - - 平 - - 旺 - - 平"),
}

# 四化 by year stem: [祿, 權, 科, 忌]. Variants keyed by school.
SIHUA_DEFAULT = [
    ["廉貞", "破軍", "武曲", "太陽"], ["天機", "天梁", "紫微", "太陰"], ["天同", "天機", "文昌", "廉貞"], ["太陰", "天同", "天機", "巨門"],
    ["貪狼", "太陰", "右弼", "天機"], ["武曲", "貪狼", "天梁", "文曲"], ["太陽", "武曲", "太陰", "天同"], ["巨門", "太陽", "文曲", "文昌"],
    ["天梁", "紫微", "左輔", "武曲"], ["破軍", "巨門", "太陰", "貪狼"],
]
SIHUA_VARIANTS = {
    # 中州派 (王亭之): 庚 = 太陽 武曲 天府 天同; 壬 = 天梁 紫微 天府 武曲 ; 戊 = 貪狼 太陰 太陽 天機
    "zhongzhou": {6: ["太陽", "武曲", "天府", "天同"], 8: ["天梁", "紫微", "天府", "武曲"], 4: ["貪狼", "太陰", "太陽", "天機"]},
    # 全書 陳希夷本: 庚 = 太陽 武曲 天同 太陰
    "quanshu": {6: ["太陽", "武曲", "天同", "太陰"]},
}
SIHUA_NAMES = ["祿", "權", "科", "忌"]


def sihuaFor(stem, school="default"):
    if school is None or school is UNDEF:
        school = "default"
    v = SIHUA_VARIANTS.get(school)
    if v is not None and stem in v:
        return v[stem]
    return SIHUA_DEFAULT[stem]


ZIWEI_VARIANTS = {
    "school": ["default", "zhongzhou"], "sihua": ["default", "zhongzhou", "quanshu"], "leap-rule": ["split15", "same", "next"],
    "brightness": ["default", "zhongzhou", "quanshu"], "month-basis": ["lunar", "jie"], "plate": ["tian", "di", "ren"], "twin": ["elder", "younger"],
}

_TIANMA = {0: 2, 4: 2, 8: 2, 3: 5, 7: 5, 11: 5, 2: 8, 6: 8, 10: 8, 1: 11, 5: 11, 9: 11}
_HUO = {2: 1, 6: 1, 10: 1, 8: 2, 0: 2, 4: 2, 5: 3, 9: 3, 1: 3, 11: 9, 3: 9, 7: 9}
_LING = {2: 3, 6: 3, 10: 3, 8: 10, 0: 10, 4: 10, 5: 10, 9: 10, 1: 10, 11: 10, 3: 10, 7: 10}
_CS_START = {2: 8, 5: 8, 3: 11, 4: 5, 6: 2}


def ziweiChart(inp):
    """inp: dict with lunarYear, lunarMonth, lunarDay, leap, hourBranch, gender and the optional leapRule, sihua, school,
    brightness, jieMonth, plate, twin (absent or None = default)."""
    g = lambda k: inp.get(k)
    yearIdx = MOD(inp["lunarYear"] - 4, 60)
    ys, yb = yearIdx % 10, yearIdx % 12
    yangYear = ys % 2 == 0
    forward = (yangYear and inp["gender"] == "male") or (not yangYear and inp["gender"] == "female")
    month = inp["lunarMonth"]
    rule = g("leapRule") or "split15"
    if g("jieMonth"):
        month = inp["jieMonth"]
    elif inp["leap"] and (rule == "next" or (rule == "split15" and inp["lunarDay"] > 15)):
        month = 1 if month == 12 else month + 1
    h, d = inp["hourBranch"], inp["lunarDay"]
    ming, shen = MOD(2 + (month - 1) - h), MOD(2 + (month - 1) + h)
    yinStem = (ys % 5) * 2 + 2  # 五虎遁: stem of the 寅 palace
    stemOf = lambda b: MOD(yinStem + MOD(b - 2), 10)
    ju0 = JU[nayinElement(gzIndex(stemOf(ming), ming))][0]  # 天盤 局 (the 長生 cycle keeps it under a recast)
    # 天/地/人盤: the recast 命 and its 局 (王亭之 初級 pp.112–113); the twin rule only relabels (局 unchanged)
    plate = g("plate") or "tian"
    twin = g("twin") == "younger"
    castMing = shen if plate == "di" else MOD(ming + 2) if plate == "ren" else ming
    ju, juName = JU[nayinElement(gzIndex(stemOf(castMing), castMing))]
    label = MOD(ming - 1) if twin else castMing  # palace read as 命宮
    # 紫微
    x = 0
    while (d + x) % ju != 0:
        x += 1
    q = (d + x) // ju
    zw = MOD(2 + q - 1 + (-x if x % 2 else x))
    tf = MOD(4 - zw)
    pos = {
        "紫微": zw, "天機": MOD(zw - 1), "太陽": MOD(zw - 3), "武曲": MOD(zw - 4), "天同": MOD(zw - 5), "廉貞": MOD(zw - 8),
        "天府": tf, "太陰": MOD(tf + 1), "貪狼": MOD(tf + 2), "巨門": MOD(tf + 3), "天相": MOD(tf + 4), "天梁": MOD(tf + 5), "七殺": MOD(tf + 6), "破軍": MOD(tf + 10),
    }
    major = list(pos.keys())
    # 六吉 六煞 祿馬
    KUI, YUE = [1, 0, 11, 11, 1, 0, 1, 6, 3, 3], [7, 8, 9, 9, 7, 8, 7, 2, 5, 5]
    LU = [2, 3, 5, 6, 5, 6, 8, 9, 11, 0]
    tianma = _TIANMA[yb]
    huoStart = _HUO[yb]
    lingStart = _LING[yb]
    minor = {
        "左輔": MOD(4 + month - 1), "右弼": MOD(10 - (month - 1)), "文昌": MOD(10 - h), "文曲": MOD(4 + h),
        "天魁": KUI[ys], "天鉞": YUE[ys], "祿存": LU[ys], "擎羊": MOD(LU[ys] + 1), "陀羅": MOD(LU[ys] - 1),
        "火星": MOD(huoStart + h), "鈴星": MOD(lingStart + h), "地空": MOD(11 - h), "地劫": MOD(11 + h), "天馬": tianma,
    }
    # 雜曜
    TIANGUAN, TIANFU, TIANCHU = [7, 4, 5, 2, 3, 9, 11, 9, 10, 6], [9, 8, 0, 11, 3, 2, 6, 5, 6, 5], [5, 6, 0, 5, 6, 8, 2, 6, 9, 11]
    FEILIAN = [8, 9, 10, 5, 6, 7, 2, 3, 4, 11, 0, 1]
    guchen, guasu = [2, 2, 5, 5, 5, 8, 8, 8, 11, 11, 11, 2][yb], [10, 10, 1, 1, 1, 4, 4, 4, 7, 7, 7, 10][yb]
    posui = [5, 1, 9, 5, 1, 9, 5, 1, 9, 5, 1, 9][yb]
    huagai, xianchi = [4, 1, 10, 7, 4, 1, 10, 7, 4, 1, 10, 7][yb], [9, 6, 3, 0, 9, 6, 3, 0, 9, 6, 3, 0][yb]
    TIANWU, TIANYUE, YINSHA = [5, 8, 2, 11], [10, 5, 4, 2, 7, 3, 11, 7, 2, 6, 10, 2], [2, 0, 10, 8, 6, 4]
    JIESHEN = [8, 8, 10, 10, 0, 0, 2, 2, 4, 4, 6, 6]
    JIELU = [[8, 9], [6, 7], [4, 5], [2, 3], [0, 1]][ys % 5]
    xun = math.floor(yearIdx / 10)
    voidPair = [MOD(10 - 2 * xun), MOD(11 - 2 * xun)]  # 旬空 of the year pillar
    adj = {
        "紅鸞": MOD(3 - yb), "天喜": MOD(9 - yb), "天刑": MOD(9 + month - 1), "天姚": MOD(1 + month - 1), "天官": TIANGUAN[ys], "天福": TIANFU[ys], "天廚": TIANCHU[ys],
        "天哭": MOD(6 - yb), "天虛": MOD(6 + yb), "龍池": MOD(4 + yb), "鳳閣": MOD(10 - yb), "孤辰": guchen, "寡宿": guasu, "蜚廉": FEILIAN[yb], "破碎": posui,
        "華蓋": huagai, "咸池": xianchi, "天德": MOD(9 + yb), "月德": MOD(5 + yb),
        "三台": MOD(minor["左輔"] + d - 1), "八座": MOD(minor["右弼"] - (d - 1)), "恩光": MOD(minor["文昌"] + d - 2), "天貴": MOD(minor["文曲"] + d - 2),
        "台輔": MOD(minor["文曲"] + 2), "封誥": MOD(minor["文曲"] - 2), "天才": MOD(ming + yb), "天壽": MOD(shen + yb),
        "天巫": TIANWU[(month - 1) % 4], "天月": TIANYUE[month - 1], "陰煞": YINSHA[(month - 1) % 6], "解神": JIESHEN[month - 1], "年解": MOD(10 - yb),
        "天空": MOD(yb + 1), "截路": JIELU[0], "空亡": JIELU[1], "旬空": next(b for b in voidPair if b % 2 == ys % 2),
        "天傷": MOD(ming - 7), "天使": MOD(ming - 5),
    }
    zz = g("school") == "zhongzhou"
    sihuaSchool = inp["sihua"] if g("sihua") and inp["sihua"] != "default" else "zhongzhou" if zz else "default"
    sihua = sihuaFor(ys, sihuaSchool)
    if zz and not forward:  # 中州: 陰男陽女 swap 天傷/天使
        t = adj["天傷"]
        adj["天傷"] = adj["天使"]
        adj["天使"] = t
    brKey = g("brightness") if g("brightness") is not None else ("zhongzhou" if zz else "default")
    BR = BRIGHTNESS_ZHONGZHOU if brKey == "zhongzhou" else BRIGHTNESS_QUANSHU if brKey == "quanshu" else BRIGHTNESS
    # cycles
    CS = ["長生", "沐浴", "冠帶", "臨官", "帝旺", "衰", "病", "死", "墓", "絕", "胎", "養"]
    csStart = _CS_START[ju0]
    BS = ["博士", "力士", "青龍", "小耗", "將軍", "奏書", "飛廉", "喜神", "病符", "大耗", "伏兵", "官府"]
    SQ = ["歲建", "晦氣", "喪門", "貫索", "官符", "小耗", "大耗", "龍德", "白虎", "天德", "弔客", "病符"]
    JQ = ["將星", "攀鞍", "歲驛", "息神", "華蓋", "劫煞", "災煞", "天煞", "指背", "咸池", "月煞", "亡神"]
    jqStart = [0, 9, 6, 3, 0, 9, 6, 3, 0, 9, 6, 3][yb]
    dir_ = 1 if forward else -1
    xxStart = [10, 7, 4, 1, 10, 7, 4, 1, 10, 7, 4, 1][yb]  # 小限
    palaces = []
    for b in range(12):
        k = MOD(label - b)  # palace order runs counter-clockwise from 命宮
        stars = []

        def mk(name, type_):
            st = {"name": name, "type": type_}
            row = BR.get(name)
            bv = row[b] if row is not None else None
            if bv and bv != "-":
                st["brightness"] = bv
            if name in sihua:
                st["sihua"] = SIHUA_NAMES[sihua.index(name)]
            stars.append(st)
        for n in major:
            if pos[n] == b:
                mk(n, "major")
        for n in minor:
            if minor[n] == b:
                mk(n, "minor")
        for n in adj:
            if adj[n] == b:
                mk(n, "adjective")
        step = MOD((b - label) * dir_)  # decades advance in the 大限 direction
        ages = []
        sg = 1 if inp["gender"] == "male" else -1
        for a in range(1, 121):
            if MOD(xxStart + sg * (a - 1)) == b:
                ages.append(a)
        palaces.append({
            "index": b, "branch": BRANCHES[b], "stem": STEMS[stemOf(b)], "name": PALACE_NAMES[k], "isBody": b == shen, "stars": stars,
            "changsheng": CS[MOD((b - csStart) * dir_)], "boshi": BS[MOD((b - minor["祿存"]) * dir_)], "suiqian": SQ[MOD(b - yb)], "jiangqian": JQ[MOD(b - jqStart)],
            "decadal": [ju + 10 * step, ju + 10 * step + 9], "ages": ages,
            "sanfang": {"triad": [BRANCHES[MOD(b + 4)], BRANCHES[MOD(b + 8)]], "opposite": BRANCHES[MOD(b + 6)]},
        })
    # 借星安宮: a palace without major stars borrows the majors of the opposite palace
    for p in palaces:
        if not any(x["type"] == "major" for x in p["stars"]):
            p["borrowedMajors"] = [x["name"] for x in palaces[MOD(p["index"] + 6)]["stars"] if x["type"] == "major"]
    MINGZHU = ["貪狼", "巨門", "祿存", "文曲", "廉貞", "武曲", "破軍", "武曲", "廉貞", "文曲", "祿存", "巨門"]
    SHENZHU = ["火星", "天相", "天梁", "天同", "文昌", "天機", "火星", "天相", "天梁", "天同", "文昌", "天機"]
    # 金鎖鐵蛇關 (全書 論安命金鎖鐵蛇關): 戌 = 子年, count the year 順, the month 逆, the day 順, the hour 逆
    js = MOD(10 + yb - (month - 1) + (d - 1) - h)
    jsResult = "丑/未: 病有救 (illness, survived)" if js == 1 or js == 7 else "辰/戌: 死 (the 全書's childhood-death verdict)" if js == 4 or js == 10 else "no verdict (only 丑未 and 辰戌 carry one)"
    out = {
        "lunar": {"year": inp["lunarYear"], "month": inp["lunarMonth"], "day": inp["lunarDay"], "leap": inp["leap"], "monthUsed": month},
        "yearPillar": gz(yearIdx), "hour": BRANCHES[h] + "時", "gender": inp["gender"], "yinYang": ("陽" if yangYear else "陰") + ("男" if inp["gender"] == "male" else "女"),
        "fiveElementsClass": juName, "juNumber": ju, "mingPalace": BRANCHES[label], "bodyPalace": BRANCHES[shen],
        "mingZhu": MINGZHU[yb] if zz else MINGZHU[label], "mingZhuRule": "by birth-year branch (中州)" if zz else "by 命宮 branch (全書)", "shenZhu": SHENZHU[yb],
        "school": "中州派 (王亭之)" if zz else "default (common modern practice; matches iztro)", "brightnessTable": BRIGHTNESS_LABEL[brKey], "decadeDirection": "順行 (clockwise)" if forward else "逆行 (counter-clockwise)",
        "sihua": {"化" + n: sihua[i] for i, n in enumerate(SIHUA_NAMES)}, "sihuaSchool": sihuaSchool,
    }
    if g("jieMonth"):
        out["monthBasis"] = f"透派: month by 節 (month pillar branch {BRANCHES[MOD(month + 1)]} = month {month}; 王亭之 rejects it)"
    if plate != "tian":
        out["recast"] = {"plate": "地盤 (身宮 as 命)" if plate == "di" else "人盤 (天盤 福德宮 as 命; 地盤之人盤)", "tianMingPalace": BRANCHES[ming], "tianJu": JU[nayinElement(gzIndex(stemOf(ming), ming))][1],
                         "rule": "王亭之 初級 pp.112–113: 局 from the new 命宮's 干支, 紫微/天府 and the 14 主星 re-placed; every other star (and the 長生 cycle) stays"}
    if twin:
        out["twin"] = {"rule": "younger twin: 兄弟宮 read as 命宮, 大限 counted from it (紫雲 論兄弟 pp.86–88); stars and 局 unchanged", "elderMingPalace": BRANCHES[ming],
                       "note": "school convention; 紫雲's case confirms only the first 大限"}
    out["yuanShen"] = {"palace": BRANCHES[yb], "name": PALACE_NAMES[MOD(label - yb)], "rule": "元神位 = the birth-year-branch palace (河洛 止觀錄 p.102; 欽天 p.52)"}
    out["jinSuoTieShe"] = {"palace": BRANCHES[js], "result": jsResult, "rule": "全書 論安命金鎖鐵蛇關: 戌 as 子年, year 順 → month 逆 → day 順 → hour 逆; 「小兒壽夭可先知」",
                           "note": "classical childhood rule, for reference only; health questions belong with a doctor"}
    out["palaces"] = palaces
    return out


# 流曜 for a layer stem/branch (王亭之 中州 table; ziwei-doushu/references/timing.md §2.11).
LU_T, KUI_T, YUE_T = [2, 3, 5, 6, 5, 6, 8, 9, 11, 0], [1, 0, 11, 11, 1, 0, 1, 6, 3, 3], [7, 8, 9, 9, 7, 8, 7, 2, 5, 5]
CHANG_T, QU_T, MA_T = [5, 6, 8, 9, 8, 9, 11, 0, 2, 3], [9, 8, 6, 5, 6, 5, 3, 2, 0, 11], [2, 11, 8, 5, 2, 11, 8, 5, 2, 11, 8, 5]


def movingStars(stem, branch):
    return {"流祿": BRANCHES[LU_T[stem]], "流羊": BRANCHES[MOD(LU_T[stem] + 1)], "流陀": BRANCHES[MOD(LU_T[stem] - 1)], "流魁": BRANCHES[KUI_T[stem]],
            "流鉞": BRANCHES[YUE_T[stem]], "流昌": BRANCHES[CHANG_T[stem]], "流曲": BRANCHES[QU_T[stem]], "流馬": BRANCHES[MA_T[branch]]}


def ziweiHoroscope(chart, targetLunarYear, targetLunarMonth, hourBranch, birthLunarMonth, sihuaSchool=None, targetLeap=False, targetDay=1):
    """Horoscope layers for a target date: 大限, 小限, 流年 (with 流年四化), 流月 by 斗君. nominalAge = 虛歲."""
    nominalAge = targetLunarYear - chart["lunar"]["year"] + 1
    # leap target month: split at the 15th (王亭之)
    if targetLeap and targetDay > 15:
        targetLunarMonth = 1 if targetLunarMonth == 12 else targetLunarMonth + 1
    dec = next((p for p in chart["palaces"] if p["decadal"][0] <= nominalAge <= p["decadal"][1]), None)
    childLimit = False
    if not dec and 1 <= nominalAge < chart["juNumber"]:
        # 童限: 一命二財三疾厄，四妻五福六官祿
        name = ["命宮", "財帛", "疾厄", "夫妻", "福德", "官祿"][nominalAge - 1]
        dec = next((p for p in chart["palaces"] if p["name"] == name), None)
        childLimit = True
    xx = next((p for p in chart["palaces"] if nominalAge in p["ages"]), None)
    tyIdx = MOD(targetLunarYear - 4, 60)
    tyb, tys = tyIdx % 12, tyIdx % 10
    liunian = chart["palaces"][tyb]
    doujun = MOD(tyb - (birthLunarMonth - 1) + hourBranch)
    liuyue = MOD(doujun + targetLunarMonth - 1)
    decStem = STEMS.index(dec["stem"]) if dec else -1
    layer = lambda start: {n: BRANCHES[MOD(start - k)] for k, n in enumerate(PALACE_NAMES)}
    decadal = None
    if dec:
        decadal = {"movingStars": movingStars(decStem, dec["index"]), "palace": dec["branch"], "natalPalace": dec["name"],
                   "range": [nominalAge, nominalAge] if childLimit else dec["decadal"]}
        if childLimit:
            decadal["childLimit"] = "童限 (before the first 大限)"
        decadal["stem"] = dec["stem"]
        decadal["sihua"] = {"化" + n: sihuaFor(decStem, sihuaSchool)[i] for i, n in enumerate(SIHUA_NAMES)}
        decadal["palaces"] = layer(dec["index"])
    ms = movingStars(tys, tyb)
    ms["流紅鸞"] = BRANCHES[MOD(3 - tyb)]
    ms["流天喜"] = BRANCHES[MOD(9 - tyb)]
    mstem = MOD((tys % 5) * 2 + 2 + targetLunarMonth - 1, 10)
    return {
        "nominalAge": nominalAge, "targetYear": gz(tyIdx),
        "decadal": decadal,
        "minorLimit": {"palace": xx["branch"], "natalPalace": xx["name"]} if xx else None,
        "yearly": {"movingStars": ms, "palace": liunian["branch"], "natalPalace": liunian["name"],
                   "sihua": {"化" + n: sihuaFor(tys, sihuaSchool)[i] for i, n in enumerate(SIHUA_NAMES)}, "palaces": layer(tyb)},
        "monthly": {"doujun": BRANCHES[doujun], "month": targetLunarMonth, "palace": BRANCHES[liuyue], "natalPalace": chart["palaces"][liuyue]["name"],
                    "stem": STEMS[mstem], "sihua": {"化" + n: sihuaFor(mstem, sihuaSchool)[i] for i, n in enumerate(SIHUA_NAMES)}},
    }


# ------------------------------------------------------------------ 流日 / 流時 and the day scan
DAILY_RULES = ["books", "iztro"]
DAILY_RULE_TEXT = {
    "books": "王亭之 初級 p.112 / 安星法 (timing.md §2.8-2.9, anxing-rules.md §12.5): 流日 = the 流月 palace as 初一, counted 順 one palace per day; in a leap month days 1-15 continue the previous month's count and from the 16th the count restarts at the next month's 流月 palace; 流時 命宮 = the palace of the hour branch (子時 at 子 … 亥時 at 亥); day stem from the calendar, hour stem by 五鼠遁 from the day stem",
    "iztro": "iztro horoscope(): 流日 = 流月 palace + (lunar day - 1), with the leap month split at the 15th for the 流月 palace only; 流時 counted 順 from the 流日 palace (子時 = the 流日 palace)",
}


def liuriPalace(tl, hourBranch, birthMonthUsed, rule):
    """流日 命宮 (branch index) for a lunar date (tl: year, month, day, leap, prevMonthDays)."""
    doujun = MOD(MOD(tl["year"] - 4) - (birthMonthUsed - 1) + hourBranch)
    L = lambda m: MOD(doujun + m - 1)
    nxt = 1 if tl["month"] == 12 else tl["month"] + 1
    if rule == "iztro":
        return MOD(L(nxt if tl["leap"] and tl["day"] > 15 else tl["month"]) + tl["day"] - 1)
    if not tl["leap"]:
        return MOD(L(tl["month"]) + tl["day"] - 1)
    return MOD(L(tl["month"]) + tl["prevMonthDays"] + tl["day"] - 1) if tl["day"] <= 15 else MOD(L(nxt) + tl["day"] - 16)


def flowLayer(chart, gzIdx, palace, school=None):
    """One 流日 / 流時 layer: palace, natal palace name, 流曜, 四化 by the layer stem, and the 12-palace layout."""
    s, b = gzIdx % 10, gzIdx % 12
    sh = sihuaFor(s, school)
    return {"ganzhi": gz(gzIdx), "stem": STEMS[s], "palace": BRANCHES[palace], "natalPalace": chart["palaces"][palace]["name"], "movingStars": movingStars(s, b),
            "sihua": {"化" + n: sh[i] for i, n in enumerate(SIHUA_NAMES)}, "palaces": {n: BRANCHES[MOD(palace - k)] for k, n in enumerate(PALACE_NAMES)}}


ZW_SCAN_PURPOSES = {"general": "命宮", "money": "財帛", "career": "官祿", "study": "官祿", "marriage": "夫妻", "travel": "遷移", "property": "田宅", "health": "疾厄", "children": "子女", "friends": "交友"}
PAL_ALIAS = {"命": "命宮", "命宮宮": "命宮", "事業": "官祿", "僕役": "交友", "奴僕": "交友", "財": "財帛", "官": "官祿", "遷": "遷移", "疾": "疾厄"}


def palaceName(x):
    """--palace NAME (命宮, 兄弟, 夫妻, …, with or without 宮; 事業 = 官祿, 僕役/奴僕 = 交友) -> palace name, or "" if unknown."""
    y = x[:-1] if x.endswith("宮") and x != "命宮" else x
    z = PAL_ALIAS.get(y, y)
    return z if z in PALACE_NAMES else ""


def ziweiDayScore(pos, targets, X, dayStem, monthStem, school=None):
    """Score one day for a palace (see ziwei.ts)."""
    reasons = []
    score = 0
    for lab, stem, W in (("流日", dayStem, [2, 1, 1, -2]), ("流月", monthStem, [1, 0, 0, -1])):
        sh = sihuaFor(stem, school)
        for i in range(4):
            p = pos.get(sh[i])
            if p is None or not W[i]:
                continue
            for t in targets:
                if p == t["palace"]:
                    score += W[i]
                    reasons.append(f"{'+' if W[i] > 0 else ''}{W[i]} {lab} {STEMS[stem]} {sh[i]}化{SIHUA_NAMES[i]} 入 {t['layer']}{X} ({BRANCHES[p]})")
                elif i == 3 and p == MOD(t["palace"] + 6):
                    score += W[i]
                    reasons.append(f"{'+' if W[i] > 0 else ''}{W[i]} {lab} {STEMS[stem]} {sh[i]}化忌 沖 {t['layer']}{X} ({BRANCHES[t['palace']]}, from {BRANCHES[p]})")
    return {"score": score, "rating": "吉" if score >= 3 else "凶" if score <= -2 else "平", "reasons": reasons}


ZW_SCAN_RULES = {
    "layers": "for every date: 大限 / 流年 / 流月 as --target, 流日 by the --daily-rule; target palaces = the palace named --palace in the natal chart, the 大限, the 流年 and the 流日 (two layers on one branch count twice: 疊宮)",
    "scoring": "流日 四化 (day stem): 化祿 into a target +2, 化權 +1, 化科 +1, 化忌 into it -2, 化忌 into its opposite palace (沖) -2; 流月 四化 (month stem): 化祿 into a target +1, 化忌 into it or its opposite -1. Rating: 吉 >= 3, 凶 <= -2, else 平",
    "school": "layer mechanics 中州 (斗君 → 流月 → 流日; 王亭之 初級); 忌入 / 忌沖 the opposite palace in the 紫雲 / 飛星 sense (timing.md §5.1); 化祿 entering marks the start of a matter and 化忌 its end (紫雲 緣起緣滅, timing.md §7.5); 流月/流日 四化 only time what 大限 + 流年 already promise (timing.md §3)",
}
