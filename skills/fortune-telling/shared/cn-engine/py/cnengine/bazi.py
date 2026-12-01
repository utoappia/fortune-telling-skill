# 八字 (子平 Four Pillars) analysis: ten gods, hidden stems, 十二長生, strength, 格局 / 用神 candidates, interactions,
# 神煞, 大運 / 流年 / 流月. Rules and their book sources: bazi/GUIDE.md and bazi/references/*.md.  Port of ts/src/bazi.ts.
import math
from functools import cmp_to_key
from .calendar import STEMS, BRANCHES, gz, fourPillars, termsBetween, sunAtLon, TERMS
from western.core.time import calendarFromJd, julianDay, isoFromJd, zoneOffsetAt
from .periods import DAY_RULE, localIso, ymdOf, prevDate, maxDate, minDate
from western.jscompat import js_round, js_str, pad_start, UNDEF


def MOD(n, m):
    return n % m


def r2(x):
    return js_round(x * 100) / 100


EL = ["木", "火", "土", "金", "水"]
STEM_EL = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
BRANCH_EL = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]  # also the season element of a month branch
YY = ["陽", "陰"]
HIDDEN = [[9], [5, 9, 7], [0, 2, 4], [1], [4, 1, 9], [2, 6, 4], [3, 5], [5, 3, 1], [6, 8, 4], [7], [4, 7, 3], [8, 0]]
HW = [[1], [0.7, 0.3], [0.6, 0.3, 0.1]]
ROLE = ["本氣", "中氣", "餘氣"]
TEN = ["比肩", "劫財", "食神", "傷官", "偏財", "正財", "七殺", "正官", "偏印", "正印"]
GROUP = ["比劫", "食傷", "財", "官殺", "印"]
LIFE = ["長生", "沐浴", "冠帶", "臨官", "帝旺", "衰", "病", "死", "墓", "絕", "胎", "養"]
LS_START = [11, 6, 2, 9, 2, 9, 5, 0, 8, 3]  # 陽順陰逆, 戊=丙 己=丁 (火土同宮)
STATE = ["旺", "相", "死", "囚", "休"]  # by (element - season) mod 5
SEASON = ["冬", "季", "春", "春", "季", "夏", "夏", "季", "秋", "秋", "季", "冬"]
NAYIN = ["海中金", "爐中火", "大林木", "路旁土", "劍鋒金", "山頭火", "澗下水", "城頭土", "白蠟金", "楊柳木", "泉中水", "屋上土", "霹靂火", "松柏木", "長流水", "沙中金", "山下火", "平地木", "壁上土", "金箔金", "覆燈火", "天河水", "大驛土", "釵釧金", "桑柘木", "大溪水", "沙中土", "天上火", "石榴木", "大海水"]
TIAOHOU = [
    ["丙癸", "庚丙戊丁己", "庚丁壬", "癸丁庚", "癸丁庚", "癸丁庚", "庚丁壬", "庚丁丙", "庚甲壬丁癸", "庚丁戊丙", "丁庚丙", "丁庚丙"],
    ["丙癸", "丙癸", "癸丙戊", "癸", "癸丙", "癸丙", "丙癸己", "癸丙丁", "癸辛", "丙戊", "丙", "丙"],
    ["壬庚", "壬己", "壬甲", "壬庚癸", "壬庚", "壬庚", "壬戊", "壬癸", "甲壬", "甲戊庚壬", "壬戊己", "壬甲"],
    ["甲庚", "庚甲", "甲庚", "甲庚", "壬庚癸", "甲壬庚", "甲庚丙戊", "甲庚丙戊", "甲庚戊", "甲庚", "甲庚", "甲庚"],
    ["丙甲癸", "丙甲癸", "甲丙癸", "甲丙癸", "壬甲丙", "癸丙甲", "丙癸甲", "丙癸", "甲丙癸", "甲丙", "丙甲", "丙甲"],
    ["丙庚甲", "甲癸丙", "丙癸甲", "癸丙", "癸丙", "癸丙", "丙癸", "丙癸", "甲丙癸", "丙甲戊", "丙甲戊", "丙甲戊"],
    ["戊甲丙壬丁", "丁甲丙庚", "甲丁壬癸", "壬戊丙丁", "壬癸", "丁甲", "丁甲", "丁甲丙", "甲壬", "丁丙", "丁甲丙", "丙丁甲"],
    ["己壬庚", "壬甲", "壬甲", "壬甲癸", "壬己癸", "壬庚甲", "壬甲戊", "壬甲", "壬甲", "壬丙", "丙戊壬甲", "丙壬戊己"],
    ["庚丙戊", "戊辛庚", "甲庚", "壬辛庚癸", "癸庚辛", "辛甲", "戊丁", "甲庚", "甲丙", "戊丙庚", "戊丙", "丙丁甲"],
    ["辛丙", "庚辛", "丙辛甲", "辛", "庚壬癸", "庚辛壬癸", "丁", "辛丙", "辛甲壬癸", "庚辛戊丁", "丙辛", "丙丁"],
]
SILING = [[[8, 10], [9, 20]], [[9, 9], [7, 3], [5, 18]], [[4, 7], [2, 7], [0, 16]], [[0, 10], [1, 20]], [[1, 9], [9, 3], [4, 18]], [[4, 5], [6, 9], [2, 16]],
          [[2, 10], [5, 10], [3, 10]], [[3, 9], [1, 3], [5, 18]], [[5, 7], [4, 3], [8, 3], [6, 17]], [[6, 10], [7, 20]], [[7, 9], [3, 3], [4, 18]], [[4, 7], [0, 5], [8, 18]]]
CL_STEM = [3, 1, 6, 4, 5, -4, -1, -3, -5, -6]
CL_BRANCH = [-6, -4, 3, 1, -4, 5, 6, 3, -2, -3, 4, -5]
CL_MONTH = [-4, -4, 0, 1, 2, 3, 4, 3, 0, -1, -2, -3]
POS = ["年", "月", "日", "時"]
POS_EN = ["year", "month", "day", "hour"]
LU = [2, 3, 5, 6, 5, 6, 8, 9, 11, 0]
REN = [3, -1, 6, -1, 6, -1, 9, -1, 0, -1]
SILING_WU_RHYME = [[2, 10], [3, 10], [5, 9]]
SILING_SM = [[[8, 7], [9, 23]], [[9, 7], [6, 5], [5, 18]], [[4, 5], [2, 5], [0, 20]], [[0, 7], [1, 23]], [[1, 7], [8, 5], [4, 18]], [[4, 7], [6, 5], [2, 18]],
             [[2, 7], [3, 23]], [[3, 7], [0, 5], [5, 18]], [[4, 5], [8, 5], [6, 20]], [[6, 7], [7, 23]], [[7, 7], [2, 5], [4, 18]], [[4, 5], [0, 5], [8, 20]]]
BAIWANG = [[8], [9], [0], [11], [2], [3], [6], [5], [4, 10], [1, 7]]
PILLAR_TYPE = ["干支同氣", "上生下", "上剋下 (蓋頭)", "下剋上 (截腳)", "下生上"]


def tenGod(dm, s):
    return TEN[MOD(STEM_EL[s] - STEM_EL[dm], 5) * 2 + (0 if dm % 2 == s % 2 else 1)]


def relOf(dm, s):
    return MOD(STEM_EL[s] - STEM_EL[dm], 5)  # 0 比劫 1 食傷 2 財 3 官殺 4 印


def relEl(dmEl, e):
    return MOD(e - dmEl, 5)


def lifeStage(s, b):
    return LIFE[MOD(b - LS_START[s], 12) if s % 2 == 0 else MOD(LS_START[s] - b, 12)]


def lifeStageTS(s, b):
    """陰陽同生同死 (淵海 p.124): every stem runs forward on its yang partner's row."""
    return LIFE[MOD(b - LS_START[s - s % 2], 12)]


def pillarType(s, b):
    return PILLAR_TYPE[MOD(BRANCH_EL[b] - STEM_EL[s], 5)]


XIJI_RULE = "xiji on each 大運 / 流年 / 流月: the 扶抑 role (用神 / 喜神 / 忌神; usefulGodCandidates.fuyi) of the stem and of the branch 本氣 element; lean = the role of the dominant half by pillarType (下生上: the stem; every other type: the branch; 李峰 淵海 pp.415-416, 陸 pp.197-201). Elements only: weigh 調候, 格局, interactions and flags before calling a period good or bad (luck-cycles.md §3.4); null when the chart is 中和"
XIJI_WEIGHT = [
    ["干支同氣: stem and branch agree; the most marked period", "干支同氣: stem and branch agree; the most marked period"],
    ["上生下: the branch dominates (its effect peaks in the second half)", "上生下: the branch dominates (its effect peaks in the second half)"],
    ["上剋下 (蓋頭): the branch dominates, but the stem caps it: its benefit roughly halved", "上剋下 (蓋頭): the branch dominates; the stem restrains it, so the harm is lighter"],
    ["下剋上 (截腳): the branch dominates; the favourable stem has no footing (empty)", "下剋上 (截腳): the branch dominates; the unfavourable stem is defused"],
    ["下生上: the stem dominates (the first half carries it)", "下生上: the stem dominates (the first half carries it)"],
]


def xijiOf(dm, fav, unf, s, b):
    """喜忌 of a period pillar (mirrors xijiOf in ts/src/bazi.ts)."""
    if not fav:
        return None
    def role(e):
        return "用神" if e == fav[0] else "喜神" if e in fav else "忌神" if e in unf else "閑神"
    se, be = STEM_EL[s], BRANCH_EL[b]
    k = MOD(be - se, 5)
    sr, br = role(se), role(be)
    gs, gb = sr in ("用神", "喜神"), br in ("用神", "喜神")
    lean = "喜" if (gs if k == 4 else gb) else "忌"
    w = XIJI_WEIGHT[2][0 if gb else 1] if k == 2 else XIJI_WEIGHT[3][0 if gs else 1] if k == 3 else XIJI_WEIGHT[k][0]
    return {"stem": f"{STEMS[s]}{EL[se]} {tenGod(dm, s)} = {sr}", "branch": f"{BRANCHES[b]}{EL[be]} {tenGod(dm, HIDDEN[b][0])} = {br}",
            "stemRole": sr, "branchRole": br, "lean": lean, "weight": w}


def isHe5(a, b):
    return any((a == x and b == y) or (a == y and b == x) for x, y, _ in HE5)


def isLiuhe(a, b):
    return any((a == x and b == y) or (a == y and b == x) for x, y, _ in LIUHE)


def sanheGroup(b):
    return next((i for i, g in enumerate(SANHE) if b in g[0:3]), -1)


def stemIdx(c):
    return STEMS.index(c) if c in STEMS else -1


# ------------------------------------------------------------------ interactions
HE5 = [[0, 5, 2], [1, 6, 3], [2, 7, 4], [3, 8, 0], [4, 9, 1]]  # 甲己土 乙庚金 丙辛水 丁壬木 戊癸火
CHONG_S = [[0, 6], [1, 7], [2, 8], [3, 9]]  # 甲庚 乙辛 丙壬 丁癸
LIUHE = [[0, 1, 2], [2, 11, 0], [3, 10, 1], [4, 9, 3], [5, 8, 4], [6, 7, 2]]
SANHE = [[8, 0, 4, 4], [11, 3, 7, 0], [2, 6, 10, 1], [5, 9, 1, 3]]  # 生 旺 墓 element
SANHUI = [[2, 3, 4, 0], [5, 6, 7, 1], [8, 9, 10, 3], [11, 0, 1, 4]]
HAI = [[0, 7], [1, 6], [2, 5], [3, 4], [8, 11], [9, 10]]
PO = [[0, 9], [3, 6], [4, 1], [7, 10], [2, 11], [5, 8]]
XING2 = [[2, 5], [5, 8], [8, 2], [1, 10], [10, 7], [7, 1], [0, 3]]
SELF_XING = [4, 6, 9, 11]  # 辰午酉亥


def Item(label, v, pos, isNew):
    return {"label": label, "v": v, "pos": pos, "isNew": isNew}


def interactions(stems, branches):
    out = []

    def withAdj(o, a, b):
        if a["pos"] < 4 and b["pos"] < 4:
            o["adjacent"] = abs(a["pos"] - b["pos"]) == 1
        return o
    anyNew = any(x["isNew"] for x in stems) or any(x["isNew"] for x in branches)

    def pairOk(a, b):
        return not anyNew or a["isNew"] or b["isNew"]
    for i in range(len(stems)):
        for j in range(i + 1, len(stems)):
            a, b = stems[i], stems[j]
            if not pairOk(a, b):
                continue
            for x, y, e in HE5:
                if (a["v"] == x and b["v"] == y) or (a["v"] == y and b["v"] == x):
                    out.append(withAdj({"type": "天干五合", "members": [a["label"], b["label"]], "chars": STEMS[a["v"]] + STEMS[b["v"]], "element": EL[e]}, a, b))
            for x, y in CHONG_S:
                if (a["v"] == x and b["v"] == y) or (a["v"] == y and b["v"] == x):
                    out.append(withAdj({"type": "天干相沖", "members": [a["label"], b["label"]], "chars": STEMS[a["v"]] + STEMS[b["v"]]}, a, b))
    # full 三合 / 三會 / 三刑 (any positions); pairs inside a full set are not repeated
    fullTriples = []

    def triple(type_, set_, el):
        groups = [[x for x in branches if x["v"] == bb] for bb in set_]
        if any(len(g) == 0 for g in groups):
            return
        mem = [x for x in branches if x["v"] in set_]
        if anyNew and not any(x["isNew"] for x in mem):
            return
        fullTriples.append(set_)
        o = {"type": type_, "members": [x["label"] for x in mem], "chars": "".join(BRANCHES[bb] for bb in set_)}
        if el:
            o["element"] = el
        out.append(o)
    for a, b, c, e in SANHE:
        triple("地支三合", [a, b, c], EL[e])
    for a, b, c, e in SANHUI:
        triple("地支三會", [a, b, c], EL[e])
    triple("地支三刑", [2, 5, 8], None)
    triple("地支三刑", [1, 10, 7], None)

    def inFull(x, y):
        return any(x in s and y in s for s in fullTriples)
    for i in range(len(branches)):
        for j in range(i + 1, len(branches)):
            a, b = branches[i], branches[j]
            if not pairOk(a, b):
                continue
            av, bv = a["v"], b["v"]

            def is_(x, y):
                return (av == x and bv == y) or (av == y and bv == x)
            ch = BRANCHES[av] + BRANCHES[bv]
            for x, y, e in LIUHE:
                if is_(x, y):
                    out.append(withAdj({"type": "地支六合", "members": [a["label"], b["label"]], "chars": ch, "element": EL[e]}, a, b))
            for s, w, m, e in SANHE:
                if (is_(s, w) or is_(w, m)) and not inFull(av, bv):
                    out.append(withAdj({"type": "地支半合", "members": [a["label"], b["label"]], "chars": ch, "element": EL[e]}, a, b))
            if MOD(av - bv, 12) == 6:
                out.append(withAdj({"type": "地支六沖", "members": [a["label"], b["label"]], "chars": ch}, a, b))
            for x, y in XING2:
                if (av == x and bv == y) or (av == y and bv == x):
                    if not inFull(av, bv):
                        out.append(withAdj({"type": "地支相刑", "members": [a["label"], b["label"]], "chars": ch}, a, b))
                    break
            if av == bv and av in SELF_XING:
                out.append(withAdj({"type": "地支自刑", "members": [a["label"], b["label"]], "chars": ch}, a, b))
            for x, y in HAI:
                if is_(x, y):
                    out.append(withAdj({"type": "地支六害", "members": [a["label"], b["label"]], "chars": ch}, a, b))
            for x, y in PO:
                if is_(x, y):
                    out.append(withAdj({"type": "地支六破", "members": [a["label"], b["label"]], "chars": ch}, a, b))
    return out


def pillarRelations(s1, b1, s2, b2):
    """Whole-pillar relations of a moving pillar (大運/流年) against another pillar."""
    f = []
    if s1 == s2 and b1 == b2:
        f.append("伏吟")
    ke = MOD(STEM_EL[s2] - STEM_EL[s1], 5) == 2 or MOD(STEM_EL[s1] - STEM_EL[s2], 5) == 2
    if ke and MOD(b1 - b2, 12) == 6:
        f.append("天剋地沖")
    return f


# ------------------------------------------------------------------ 神煞
TIANYI = [[1, 7], [0, 8], [11, 9], [11, 9], [1, 7], [0, 8], [1, 7], [6, 2], [5, 3], [5, 3]]
WENCHANG = [5, 6, 8, 9, 8, 9, 11, 0, 2, 3]
HONGYAN = [6, 6, 2, 7, 4, 4, 10, 9, 0, 8]
HONGYAN_SM = [6, 6, 2, 7, 0, 4, 10, 9, 5, 8]
TIANYI_RHYME = [[1, 7], [0, 8], [11, 9], [11, 9], [1, 7], [0, 8], [6, 2], [6, 2], [5, 3], [5, 3]]
GUI_YANG = [7, 8, 9, 11, 7, 0, 1, 2, 3, 5]
GUI_YIN = [1, 0, 11, 9, 1, 8, 7, 6, 5, 3]
GRP = [0, 3, 2, 1, 0, 3, 2, 1, 0, 3, 2, 1]
SANHE_SS = {"將星": [0, 3, 6, 9], "華蓋": [4, 7, 10, 1], "驛馬": [2, 5, 8, 11], "桃花": [9, 0, 3, 6], "劫煞": [5, 8, 11, 2], "亡神": [11, 2, 5, 8]}
SANHE_ORDER = ["將星", "華蓋", "驛馬", "桃花", "劫煞", "亡神"]
GUCHEN = [2, 2, 5, 5, 5, 8, 8, 8, 11, 11, 11, 2]
GUASU = [10, 10, 1, 1, 1, 4, 4, 4, 7, 7, 7, 10]
TIANDE = [105, 6, 3, 108, 8, 7, 111, 0, 9, 102, 2, 1]
YUEDE = [8, 6, 2, 0, 8, 6, 2, 0, 8, 6, 2, 0]
KUIGANG = ["庚辰", "壬辰", "庚戌", "戊戌"]


def shensha(st, br, n, so):
    res = [[] for _ in st]

    def add(i, name, basis):
        e = next((x for x in res[i] if x["name"] == name), None)
        if e:
            if basis not in e["basis"].split("+"):
                e["basis"] += "+" + basis
        else:
            res[i].append({"name": name, "basis": basis})
    bases = [[2, "日干"], [0, "年干"]]

    def gui(s):
        return TIANYI_RHYME[s] if so["guiren"] == "rhyme" else [GUI_YANG[s] if so["dayBirth"] else GUI_YIN[s]] if so["guiren"] == "split" else TIANYI[s]
    gb = ("(晝貴)" if so["dayBirth"] else "(夜貴)") if so["guiren"] == "split" else ""
    for p, bn in bases:
        for i in range(n):
            if br[i] in gui(st[p]):
                add(i, "天乙貴人", bn + gb)
    for p, bn in bases:
        for i in range(n):
            if WENCHANG[st[p]] == br[i]:
                add(i, "文昌", bn)
    for i in range(n):
        if LU[st[2]] == br[i]:
            add(i, "祿神", "日干")
        if REN[st[2]] == br[i]:
            add(i, "羊刃", "日干")
        if (HONGYAN_SM if so["hongyan"] == "sanming" else HONGYAN)[st[2]] == br[i]:
            add(i, "紅豔煞", "日干")
    for p, bn in ((2, "日支"), (0, "年支")):
        for nm in SANHE_ORDER:
            for i in range(n):
                if i != p and SANHE_SS[nm][GRP[br[p]]] == br[i]:
                    add(i, "桃花(咸池)" if nm == "桃花" else nm, bn)
    for i in range(1, n):
        if GUCHEN[br[0]] == br[i]:
            add(i, "孤辰", "年支")
        if GUASU[br[0]] == br[i]:
            add(i, "寡宿", "年支")
        if MOD(3 - br[0], 12) == br[i]:
            add(i, "紅鸞", "年支")
        if MOD(9 - br[0], 12) == br[i]:
            add(i, "天喜", "年支")
    for i in range(n):
        td = TIANDE[br[1]]
        if (br[i] == td - 100) if td >= 100 else (st[i] == td):
            add(i, "天德貴人", "月支")
        if st[i] == YUEDE[br[1]]:
            add(i, "月德貴人", "月支")
    if STEMS[st[2]] + BRANCHES[br[2]] in KUIGANG:
        add(2, "魁罡", "日柱")
    return res


# ------------------------------------------------------------------ chart
BAZI_VARIANTS = {
    "siling": ["yuanhai", "rhyme", "sanming"], "changsheng": ["default", "tongsheng"], "guiren": ["default", "rhyme", "split"],
    "hongyan": ["default", "sanming"], "strength": ["default", "hanchen"], "xiaoyun": ["hour", "fixed"],
}


def _leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def addYmd(y, m, d, years, months):
    y += years
    if m == 2 and d > 28 and not _leap(y):
        d = 28
    t = y * 12 + (m - 1) + months
    y = math.floor(t / 12)
    m = t - y * 12 + 1
    dim = [31, 29 if _leap(y) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return [y, m, min(d, dim)]


def ymd(c):
    return f"{pad_start(c['year'], 4, '0')}-{pad_start(c['month'], 2, '0')}-{pad_start(c['day'], 2, '0')}"


def _o(o, k, default=UNDEF):
    v = o.get(k, UNDEF)
    return default if v is None or v is UNDEF else v


def baziChart(t, o, input_):
    """t: {jdUt, tzOffsetMinutes, localDay, hours}; o: options dict (male, lateZi, noHour, year, luckCount, variants, gongjia, resolve,
    day, dayHours, purpose, scan); input_: the input echo dict."""
    opt = {"siling": _o(o, "siling", "yuanhai"), "changsheng": _o(o, "changsheng", "default"), "guiren": _o(o, "guiren", "default"), "hongyan": _o(o, "hongyan", "default"),
           "strength": _o(o, "strength", "default"), "xiaoyun": _o(o, "xiaoyun", "hour")}
    for k in BAZI_VARIANTS:
        if opt[k] not in BAZI_VARIANTS[k]:
            raise ValueError(f"--{k} {'|'.join(BAZI_VARIANTS[k])}")
    if opt["guiren"] == "split" and o.get("noHour"):
        raise ValueError("--guiren split needs the birth hour (not with --no-hour)")
    p = fourPillars(t["jdUt"], t["localDay"], t["hours"], o.get("lateZi"))
    idx = [p["yearIdx"], p["monthIdx"], p["dayIdx"], p["hourIdx"]]
    n = 3 if o.get("noHour") else 4
    st, br = [x % 10 for x in idx[0:n]], [x % 12 for x in idx[0:n]]
    dm = st[2]
    dmEl, mb = STEM_EL[dm], br[1]
    season = BRANCH_EL[mb]
    dayVoid = [MOD(idx[2] - idx[2] % 10 + 10, 12), MOD(idx[2] - idx[2] % 10 + 11, 12)]
    yearVoid = [MOD(idx[0] - idx[0] % 10 + 10, 12), MOD(idx[0] - idx[0] % 10 + 11, 12)]
    dayBirth = n == 4 and 3 <= br[3] <= 8  # 卯-申 時辰 = 晝
    ss = shensha(st, br, n, {"guiren": opt["guiren"], "hongyan": opt["hongyan"], "dayBirth": dayBirth})
    ls = lifeStageTS if opt["changsheng"] == "tongsheng" else lifeStage

    # --- pillars
    pillars = []
    for i, s in enumerate(st):
        b, hs = br[i], HIDDEN[br[i]]
        pillars.append({
            "position": POS_EN[i], "ganzhi": gz(idx[i]), "stem": STEMS[s], "branch": BRANCHES[b],
            "stemElement": EL[STEM_EL[s]], "stemYinYang": YY[s % 2], "branchElement": EL[BRANCH_EL[b]], "branchYinYang": YY[b % 2],
            "tenGod": "日主" if i == 2 else tenGod(dm, s),
            "hiddenStems": [{"stem": STEMS[h], "element": EL[STEM_EL[h]], "tenGod": tenGod(dm, h), "role": ROLE[k], "weight": HW[len(hs) - 1][k]} for k, h in enumerate(hs)],
            "lifeStage": ls(dm, b), "selfLifeStage": ls(s, b), "nayin": NAYIN[math.floor(idx[i] / 2)],
            "void": i != 2 and b in dayVoid, "voidByYear": i != 0 and b in yearVoid, "shensha": ss[i],
        })

    # --- month command
    jieList = [x for x in termsBetween(t["jdUt"] - 40, t["jdUt"] + 40) if x["k"] % 2 == 1]
    prevJie, nextJie = jieList[0], jieList[len(jieList) - 1]
    for j in jieList:
        if j["jdUt"] <= t["jdUt"]:
            prevJie = j
        else:
            nextJie = j
            break
    since = t["jdUt"] - prevJie["jdUt"]
    silT = SILING_SM[mb] if opt["siling"] == "sanming" else SILING_WU_RHYME if opt["siling"] == "rhyme" and mb == 6 else SILING[mb]
    acc, silK = 0, len(silT) - 1
    for k in range(len(silT)):
        acc += silT[k][1]
        if since < acc:
            silK = k
            break
    sil = silT[silK][0]
    silSource = "三命通會 人元司事 (7/5/18)" if opt["siling"] == "sanming" else "淵海子平 又論節氣歌 (午: 丙→丁→己)" if opt["siling"] == "rhyme" else "淵海子平 月令分日用事"
    silNote = {"note": f"三命 names it {'艮土' if mb == 2 else '坤土'} (earth, shown as 戊)"} if opt["siling"] == "sanming" and silK == 0 and (mb == 2 or mb == 8) else {}
    states = {}
    for e in range(5):
        states[EL[e]] = STATE[MOD(e - season, 5)]

    # --- element weights (stems 1; hidden stems by role; month branch x3, day branch x1.5)
    visible, withHidden, weighted, grp = [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]
    for i in range(n):
        visible[STEM_EL[st[i]]] += 1
        visible[BRANCH_EL[br[i]]] += 1
    for i in range(n):
        withHidden[STEM_EL[st[i]]] += 1
        weighted[STEM_EL[st[i]]] += 1
        if i != 2:
            grp[relOf(dm, st[i])] += 1
    monthVoid, hourVoid = mb in dayVoid, n == 4 and br[3] in dayVoid
    bf = [1, 3, 1.5, 1]
    if opt["strength"] == "hanchen":
        if monthVoid:
            bf[1] = 0
            bf[0] = 3
        if hourVoid:
            bf[3] = 0
    for i in range(n):
        hs, f = HIDDEN[br[i]], bf[i]
        for k, h in enumerate(hs):
            w = HW[len(hs) - 1][k]
            withHidden[STEM_EL[h]] += w
            weighted[STEM_EL[h]] += w * f
            grp[relOf(dm, h)] += w * f
    total = 0
    for e in range(5):
        total += weighted[e]
    support = weighted[dmEl] + weighted[MOD(dmEl - 1, 5)]
    pct = r2(support / total * 100)
    grade = "極強" if pct >= 80 else "很強" if pct >= 70 else "強" if pct >= 60 else "稍強" if pct >= 54 else "中和" if pct > 46 else "稍弱" if pct > 40 else "弱" if pct > 30 else "很弱" if pct > 20 else "極弱"
    verdict = "身強" if pct >= 54 else "中和" if pct > 46 else "身弱"

    def elObj(a, round_=True):
        return {EL[e]: (r2(a[e]) if round_ else a[e]) for e in range(5)}

    def pctObj():
        return {EL[e]: r2(weighted[e] / total * 100) for e in range(5)}

    def grpObj():
        return {GROUP[g]: r2(grp[g]) for g in range(5)}

    # 得令 / 得地 / 得助 (陸致極 ch.3)
    dmState = STATE[MOD(dmEl - season, 5)]
    roots = []
    for i in range(n):
        for k, h in enumerate(HIDDEN[br[i]]):
            if STEM_EL[h] == dmEl:
                roots.append({"pillar": POS_EN[i], "branch": BRANCHES[br[i]], "stem": STEMS[h], "role": ROLE[k], "lifeStage": ls(dm, br[i])})
    helpers = []
    for i in range(n):
        if i != 2:
            r = relOf(dm, st[i])
            if r == 0 or r == 4:
                helpers.append({"pillar": POS_EN[i], "stem": STEMS[st[i]], "tenGod": tenGod(dm, st[i])})

    # --- special structures (candidates only)
    special = []

    def brSet(set_):
        return all(b in br for b in set_)
    ctrlEl = MOD(dmEl + 3, 5)  # element that controls the day master (官殺)
    ctrlVisible = 0
    for i in range(n):
        if i != 2 and STEM_EL[st[i]] == ctrlEl:
            ctrlVisible += 1
        if BRANCH_EL[br[i]] == ctrlEl:
            ctrlVisible += 1
    ZW = ["曲直格", "炎上格", "稼穡格", "從革格", "潤下格"]
    formed = False
    if dmEl == 2:
        formed = season == 2 and all(BRANCH_EL[b] == 2 for b in br)
    else:
        hui = next(x for x in SANHUI if x[3] == dmEl)
        he = next(x for x in SANHE if x[3] == dmEl)
        formed = season == dmEl and (brSet(hui[0:3]) or brSet(he[0:3]))
    if formed:
        special.append({"name": ZW[dmEl], "kind": "專旺", "status": "candidate" if ctrlVisible == 0 else "candidate (假: 官殺 present)",
                        "conditions": ["日主 element in season", "branches all 辰戌丑未 earth" if dmEl == 2 else "branches form 三會 or 三合 of the day-master element", f"官殺 ({EL[ctrlEl]}) visible count {ctrlVisible}"]})
    hasMainRoot = any(relOf(dm, HIDDEN[b][0]) in (0, 4) for b in br)
    if pct >= 80 and grp[3] < 1:
        special.append({"name": "從強格 (從印)" if grp[4] > grp[0] else "從強格 (從比)", "kind": "從強", "status": "candidate", "conditions": [f"support {js_str(pct)}% >= 80", f"官殺 weight {js_str(r2(grp[3]))} < 1"]})
    if pct <= 20 and not hasMainRoot:
        g = 1
        for k in (2, 3):
            if grp[k] > grp[g]:
                g = k
        opp = grp[1] + grp[2] + grp[3]
        nm = ["", "從兒格", "從財格", "從殺格"][g] if grp[g] / opp >= 0.5 else "從勢格"
        special.append({"name": nm, "kind": "從弱", "status": "candidate", "conditions": [f"support {js_str(pct)}% <= 20", "no 比劫/印 本氣 root in any branch", f"dominant: {GROUP[g]} {js_str(r2(grp[g]))} of {js_str(r2(opp))}"]})
    for k in (1, 3):  # 化氣: day stem combines with the adjacent month or hour stem
        if k >= n:
            continue
        h = next((x for x in HE5 if (dm == x[0] and st[k] == x[1]) or (dm == x[1] and st[k] == x[0])), None)
        if not h:
            continue
        he, pt = h[2], st[k]
        inSeason = season == he
        ctrl = 0
        for i in range(n):
            if i != 2 and i != k and STEM_EL[st[i]] == MOD(he + 3, 5):
                ctrl += 1
        contested = len([x for x in st if x == dm]) > 1 or len([x for x in st if x == pt]) > 1
        jealous = []
        for i in range(n):
            if i != 2 and i != k:
                x = st[i]
                if x != dm and x != pt and (STEM_EL[x] == STEM_EL[dm] or STEM_EL[x] == STEM_EL[pt]) and STEM_EL[x] != he and STEMS[x] not in jealous:
                    jealous.append(STEMS[x])
        ju = ""
        if he == 2:
            if all(b in br for b in (1, 4, 7, 10)):
                ju = "辰戌丑未"
        else:
            for gg in (next(x for x in SANHE if x[3] == he), next(x for x in SANHUI if x[3] == he)):
                if not ju and brSet(gg[0:3]):
                    ju = "".join(BRANCHES[b] for b in gg[0:3])
        spoiled = contested or len(jealous) > 0
        cond = [f"日干{STEMS[dm]} 合 {POS[k]}干{STEMS[pt]} → {EL[he]}", f"化神 {EL[he]} {'得令 (month branch element)' if inSeason else 'not in season'}", f"stems controlling 化神: {ctrl}"]
        if contested:
            cond.append("爭合: a partner stem is shown twice (淵海 p.430: 化 fails)")
        if jealous:
            cond.append(f"妒合: {''.join(jealous)} (比劫 of a partner; 淵海/李峰 p.430: 化 fails)")
        cond.append(f"化神局 complete: {ju} (子平真詮 p.264)" if ju else "化神局 not complete in the branches (子平真詮 p.264: lower grade)")
        special.append({"name": f"化{EL[he]}格", "kind": "化氣", "status": ("candidate (爭合/妒合: 化 usually fails)" if spoiled else "candidate") if inSeason and ctrl == 0 else "unlikely",
                        "conditions": cond, "contested": contested, "jealous": jealous, "juComplete": ju != ""})

    # --- 格局 (月令 based, 子平真詮 / 陸致極 ch.6-7)
    pattern = []
    PN = {"正官": "正官格", "七殺": "七殺格", "正財": "正財格", "偏財": "偏財格", "正印": "正印格", "偏印": "偏印格", "食神": "食神格", "傷官": "傷官格"}
    others = [i for i in (0, 1, 3) if i < n]

    def protrudes(h):
        return any(st[i] == h for i in others)
    mh = HIDDEN[mb]
    mainTg = tenGod(dm, mh[0])
    if LU[dm] == mb:
        pattern.append({"name": "建祿格", "basis": f"月令{BRANCHES[mb]} = 日主之祿"})
    elif REN[dm] == mb:
        pp = {"name": "陽刃格", "basis": f"月令{BRANCHES[mb]} = 日主之陽刃"}
        if dm == 4:
            pp["note"] = "戊午: many authors do not count it as 陽刃格 (午藏丁 = 印)"
        pattern.append(pp)
    elif relOf(dm, mh[0]) == 0:
        pattern.append({"name": "月劫格", "basis": f"月令本氣{STEMS[mh[0]]} = {mainTg}"})
    elif protrudes(mh[0]):
        pattern.append({"name": PN.get(mainTg, UNDEF), "basis": f"月令本氣{STEMS[mh[0]]}透干"})

    def sameEl(h):
        for i in others:
            if st[i] != h and STEM_EL[st[i]] == STEM_EL[h]:
                return st[i]
        return -1
    if len(pattern) == 0:
        x = sameEl(mh[0])
        if x >= 0:
            pattern.append({"name": PN.get(tenGod(dm, x), UNDEF), "basis": f"月令本氣{STEMS[mh[0]]}: 同五行{STEMS[x]}透干"})
    for k in range(1, len(mh)):
        if relOf(dm, mh[k]) != 0:
            if protrudes(mh[k]):
                pattern.append({"name": PN.get(tenGod(dm, mh[k]), UNDEF), "basis": f"月令{ROLE[k]}{STEMS[mh[k]]}透干"})
            else:
                x = sameEl(mh[k])
                if x >= 0:
                    pattern.append({"name": PN.get(tenGod(dm, x), UNDEF), "basis": f"月令{ROLE[k]}{STEMS[mh[k]]}: 同五行{STEMS[x]}透干"})
    # 會支 (子平真詮 pp.92-98, 121-122)
    for g0, w, g2, e in SANHE:
        if (mb != g0 and mb != g2) or not any(i != 1 and b == w for i, b in enumerate(br)):
            continue
        k = next((i for i, hh in enumerate(mh) if STEM_EL[hh] == e), -1)
        h = mh[k] if k >= 0 else None
        other = g2 if mb == g0 else g0
        full = other in br
        name = "月劫格" if relOf(dm, h) == 0 else PN.get(tenGod(dm, h), UNDEF)
        pattern.append({"name": name, "basis": f"會支: 月支{BRANCHES[mb]}{'+' + BRANCHES[w] + BRANCHES[other] + ' 三合' if full else '+' + BRANCHES[w] + ' 半合'}{EL[e]}局 → 月令{ROLE[k]}{STEMS[h]} = {tenGod(dm, h)}"})
    if len(pattern) == 0:
        pattern.append({"name": PN.get(mainTg, UNDEF), "basis": f"月令本氣{STEMS[mh[0]]} (未透)"})

    # --- 用神 candidates
    def gEl(g):
        return EL[MOD(dmEl + g, 5)]
    fuyi = {"verdict": verdict}
    if verdict == "身弱":
        og = 1
        for k in (2, 3):
            if grp[k] > grp[og]:
                og = k
        order = [0, 4] if og == 2 else [4, 0]
        fuyi["favourable"] = [{"element": gEl(g), "group": GROUP[g]} for g in order]
        fuyi["unfavourable"] = [{"element": gEl(g), "group": GROUP[g]} for g in (3, 2, 1)]
        fuyi["reason"] = f"身弱: strongest opposing group is {GROUP[og]}, so {GROUP[order[0]]} first"
    elif verdict == "身強":
        order = [2, 1, 3] if grp[4] > grp[0] else [3, 1, 2]
        fuyi["favourable"] = [{"element": gEl(g), "group": GROUP[g]} for g in order]
        fuyi["unfavourable"] = [{"element": gEl(g), "group": GROUP[g]} for g in (4, 0)]
        fuyi["reason"] = "身強 mainly from 印: 財 restrains 印 first" if grp[4] > grp[0] else "身強 mainly from 比劫: 官殺 restrains 比劫 first"
    else:
        fuyi["favourable"] = []
        fuyi["unfavourable"] = []
        fuyi["reason"] = "中和: decide by 格局, 調候 and the luck cycles rather than 扶抑"
    th = []
    for c in TIAOHOU[dm][MOD(mb - 2, 12)]:
        s = stemIdx(c)
        vis, hid = any(st[i] == s for i in others), any(s in HIDDEN[b] for b in br)
        th.append({"stem": c, "tenGod": tenGod(dm, s), "present": "透干" if vis else "藏支" if hid else "無"})
    climate = 0
    for i in range(n):
        climate += CL_STEM[st[i]]
    for i in range(n):
        climate += CL_BRANCH[br[i]]
    climate += CL_MONTH[mb]
    climateVerdict = "暖燥" if climate > 6 else "寒濕" if climate < -6 else "中和"

    def _cmp_w(a, b):
        r = weighted[b] - weighted[a]
        if r != r:
            r = 0
        return r or (a - b)
    ord_ = sorted([0, 1, 2, 3, 4], key=cmp_to_key(lambda a, b: (lambda r: -1 if r < 0 else 1 if r > 0 else 0)(_cmp_w(a, b))))
    # 調候 忌運 stems
    thS = [stemIdx(x["stem"]) for x in th]
    avoid = []
    for t0 in thS:
        hePartner = next(x for x in HE5 if x[0] == t0 or x[1] == t0)
        c = hePartner[1] if hePartner[0] == t0 else hePartner[0]
        k = MOD(STEM_EL[t0] + 3, 5) * 2 + t0 % 2
        for x, rel in ((c, "合"), (k, "剋")):
            if x not in thS and not any(a["stem"] == STEMS[x] for a in avoid):
                avoid.append({"stem": STEMS[x], "relation": rel, "against": STEMS[t0]})
    useful = {
        "fuyi": fuyi, "tiaohou": {"source": "窮通寶鑑 (梁湘潤 table, 陸致極 表5.3)", "month": BRANCHES[mb], "stems": th, "climateScore": climate, "climate": climateVerdict,
                                  "avoidLuckStems": avoid, "avoidRule": "luck stems that 合 or 剋 (same polarity) a 調候 stem (陸 pp.210-212 after 梁湘潤; derived, not his table)"},
    }
    e1, e2 = ord_[0], ord_[1]
    if weighted[e1] / total >= 0.25 and weighted[e2] / total >= 0.25 and (MOD(e2 - e1, 5) == 2 or MOD(e1 - e2, 5) == 2):
        c = e1 if MOD(e2 - e1, 5) == 2 else e2
        v = e2 if c == e1 else e1
        useful["tongguan"] = {"conflict": f"{EL[c]}剋{EL[v]}", "element": EL[MOD(c + 1, 5)], "group": GROUP[relEl(dmEl, MOD(c + 1, 5))]}
    if weighted[e1] / total >= 0.4:
        useful["bingyao"] = {"disease": EL[e1], "group": GROUP[relEl(dmEl, e1)], "share": r2(weighted[e1] / total * 100), "medicine": EL[MOD(e1 + 3, 5)], "medicineGroup": GROUP[relEl(dmEl, MOD(e1 + 3, 5))]}
    if any(x["kind"] != "化氣" and x["status"] == "candidate" for x in special):
        useful["note"] = "a special-structure candidate is flagged: if it holds, follow the dominant force (從/專旺) instead of 扶抑"

    # --- natal interactions
    sItems, bItems = [], []
    for i in range(n):
        sItems.append(Item(POS[i] + "干", st[i], i, False))
        bItems.append(Item(POS[i] + "支", br[i], i, False))
    natalInter = interactions(sItems, bItems)
    resolution = None
    if o.get("resolve"):
        COMB, CLASH = ["天干五合", "地支六合", "地支半合", "地支三合", "地支三會"], ["天干相沖", "地支六沖", "地支相刑", "地支三刑", "地支自刑"]
        steps = []
        for s in range(1, n):
            S = [dict(x, isNew=False if s == 1 else x["pos"] == s) for x in sItems[0:s + 1]]
            B = [dict(x, isNew=False if s == 1 else x["pos"] == s) for x in bItems[0:s + 1]]
            steps.append({"step": "年月" if s == 1 else f"+{POS[s]}", "relations": interactions(S, B)})
        relief = []
        for c in natalInter:
            if c["type"] in CLASH:
                mem = c["members"]
                by = [{"type": x["type"], "members": x["members"], "chars": x["chars"]} for x in natalInter
                      if x["type"] in COMB and any(m in mem for m in x["members"]) and not all(m in x["members"] for m in mem)]
                relief.append({"type": c["type"], "members": mem, "chars": c["chars"], "boundBy": by})
        resolution = {"rule": "子平易 pp.76-77: settle 年-月 first, then let the day act on that state, then the hour (later pillars can undo earlier combinations; 三合 over 六合; 二不沖一). 子平真詮: 會合解沖 - a combination that binds one member relieves the 沖/刑. Listed for the reader; not decided by the engine",
                      "steps": steps, "clashes": relief}
    virtualBranches = None
    if o.get("gongjia"):
        virtualBranches = []
        for i in range(n - 1):
            if st[i] != st[i + 1]:
                continue
            a, b = br[i], br[i + 1]
            v, type_ = -1, ""
            if MOD(b - a, 12) == 2:
                v, type_ = MOD(a + 1, 12), "夾"
            elif MOD(a - b, 12) == 2:
                v, type_ = MOD(b + 1, 12), "夾"
            else:
                g = sanheGroup(a)
                if g >= 0 and g == sanheGroup(b) and a != SANHE[g][1] and b != SANHE[g][1] and a != b:
                    v, type_ = SANHE[g][1], "拱"
            if v < 0:
                continue
            labels = []
            if LU[dm] == v:
                labels.append("拱祿")
            if v in TIANYI[dm]:
                labels.append("拱貴")
            if v in (1, 4, 7, 10) and relEl(dmEl, SANHE[sanheGroup(v)][3]) == 2:
                labels.append("夾丘 (財庫)")
            virtualBranches.append({"type": type_, "pillars": [POS_EN[i], POS_EN[i + 1]], "ganzhi": [gz(idx[i]), gz(idx[i + 1])], "branch": BRANCHES[v], "element": EL[BRANCH_EL[v]],
                                    "hiddenTenGods": [STEMS[h] + tenGod(dm, h) for h in HIDDEN[v]], "labels": labels, "filled": v in br, "void": v in dayVoid})

    # --- 大運
    male = bool(o.get("male"))
    yangYear = st[0] % 2 == 0
    forward = yangYear == male
    jie = nextJie if forward else prevJie
    mB, mJ = math.floor(t["jdUt"] * 1440 + 1e-6), math.floor(jie["jdUt"] * 1440)
    mins = mJ - mB if forward else mB - mJ
    sy = math.floor(mins / 4320)
    mins -= sy * 4320
    sm = math.floor(mins / 360)
    mins -= sm * 360
    sd = math.floor(mins / 12)
    mins -= sd * 12
    sh = mins * 2
    bl = calendarFromJd(t["jdUt"] + t["tzOffsetMinutes"] / 1440)
    ay, am, ad = addYmd(bl["year"], bl["month"], bl["day"], sy, sm)
    startC = calendarFromJd(julianDay(ay, am, ad, bl["hour"] + bl["minute"] / 60 + bl["second"] / 3600) + sd + sh / 24)
    hs0 = MOD(startC["year"] - 4, 10) % 5
    handover = {"label": f"逢{STEMS[hs0]}、{STEMS[hs0 + 5]}年{startC['month']}月{startC['day']}日交運", "yearStems": [STEMS[hs0], STEMS[hs0 + 5]], "month": startC["month"], "day": startC["day"],
                "calendar": "Gregorian date in the birth time zone (older books print the lunar date)"}
    favE = [EL.index(x["element"]) for x in fuyi.get("favourable", [])]
    unfE = [EL.index(x["element"]) for x in fuyi.get("unfavourable", [])]

    def xj(s_, b_):
        return xijiOf(dm, favE, unfE, s_, b_)
    veryWeak = pct <= 30

    def luckStartYmd(i):
        y, m, d = addYmd(startC["year"], startC["month"], startC["day"], 10 * (i - 1), 0)
        return ymd({"year": y, "month": m, "day": d})
    luck = []
    luckCount = o["luckCount"]
    for i in range(1, luckCount + 1):
        gi = MOD(idx[1] + (i if forward else -i), 60)
        s, b = gi % 10, gi % 12
        sI = sItems + [Item("運干", s, 4, True)]
        bI = bItems + [Item("運支", b, 4, True)]
        rel = []
        for k in range(n):
            f = pillarRelations(s, b, st[k], br[k])
            if f:
                rel.append({"pillar": POS_EN[k], "flags": f})
        lf = []
        if veryWeak and b in BAIWANG[dm]:
            lf.append(f"十干敗亡 ({STEMS[dm]}日行{BRANCHES[b]}運; 日主{grade}, 陸 表10.1)")
        for a in avoid:
            if a["stem"] == STEMS[s]:
                lf.append(f"調候忌運 ({a['stem']}{a['relation']}{a['against']})")
        if i == 6:
            lf.append("先天死關 (第六步大運天剋地沖月柱; 陸 pp.196, 219)")
        luck.append({
            "index": i, "ganzhi": gz(gi), "stemTenGod": tenGod(dm, s), "branchTenGod": tenGod(dm, HIDDEN[b][0]), "hiddenTenGods": [STEMS[h] + tenGod(dm, h) for h in HIDDEN[b]],
            "lifeStage": ls(dm, b), "nayin": NAYIN[math.floor(gi / 2)], "pillarType": pillarType(s, b), "xiji": xj(s, b),
            "startYear": startC["year"] + 10 * (i - 1), "endYear": startC["year"] + 10 * (i - 1) + 9, "startAge": sy + 10 * (i - 1), "startAgeNominal": startC["year"] + 10 * (i - 1) - bl["year"] + 1,
            "interactions": interactions(sI, bI), "pillarRelations": rel, "flags": lf, "startDate": luckStartYmd(i), "endDate": prevDate(luckStartYmd(i + 1)),
        })

    # --- 流年 / 流月 (annualFor: one 立春 year; the range mode lists several)
    pz = o.get("pz")
    if pz is None:  # without a period zone (internal callers): the birth offset as a fixed zone
        m_ = int(js_round(t["tzOffsetMinutes"]))
        x_ = abs(m_)
        pz = {"tz": f"{'-' if m_ < 0 else '+'}{str(x_ // 60).rjust(2, '0')}:{str(x_ % 60).rjust(2, '0')}", "lon": 120}

    def yearSpan(Y):
        a_, b_ = sunAtLon(315, julianDay(Y, 2, 4)), sunAtLon(315, julianDay(Y + 1, 2, 4))
        sl = localIso(a_, pz)
        return {"a": a_, "b": b_, "start": sl[0:10], "end": prevDate(localIso(b_, pz)[0:10]), "startLocal": sl}

    def monthsFor(Y):
        ai = MOD(Y - 4, 60)
        ms0 = MOD((ai % 10 % 5) * 2 + 2, 10)
        jds = [sunAtLon(MOD(315 + 30 * i, 360), julianDay(Y, 2, 4) + 30.44 * i) for i in range(12)]
        jds.append(sunAtLon(315, julianDay(Y + 1, 2, 4)))
        months = []
        for i in range(12):
            s_, b_ = MOD(ms0 + i, 10), (2 + i) % 12
            sl = localIso(jds[i], pz)
            months.append({"ganzhi": STEMS[s_] + BRANCHES[b_], "jie": TERMS[MOD(21 + 2 * i, 24)], "startUtc": isoFromJd(jds[i]), "stemTenGod": tenGod(dm, s_), "branchTenGod": tenGod(dm, HIDDEN[b_][0]), "xiji": xj(s_, b_),
                           "start": sl[0:10], "end": prevDate(localIso(jds[i + 1], pz)[0:10]), "startLocal": sl})
        return months

    def annualFor(Y, withMonths):
        ai = MOD(Y - 4, 60)
        aS, ab = ai % 10, ai % 12
        cur = None
        for l in luck:
            if l["startYear"] <= Y <= l["endYear"]:
                cur = l
        sA, bA = list(sItems), list(bItems)
        if cur:
            ci = MOD(idx[1] + (cur["index"] if forward else -cur["index"]), 60)
            sA.append(Item("運干", ci % 10, 4, False))
            bA.append(Item("運支", ci % 12, 4, False))
        sA.append(Item("歲干", aS, 5, True))
        bA.append(Item("歲支", ab, 5, True))
        arel = []
        for k in range(n):
            f = pillarRelations(aS, ab, st[k], br[k])
            if f:
                arel.append({"pillar": POS_EN[k], "flags": f})
        if cur:
            ci = MOD(idx[1] + (cur["index"] if forward else -cur["index"]), 60)
            f = pillarRelations(aS, ab, ci % 10, ci % 12)
            if f:
                arel.append({"pillar": "luck", "flags": ["歲運並臨" if x == "伏吟" else x for x in f]})
        flags = []
        for r in arel:
            for f in r["flags"]:
                lab = ("伏吟 (日柱)" if f == "伏吟" and r["pillar"] == "day" else "反吟 (天剋地沖 日柱)" if f == "天剋地沖" and r["pillar"] == "day"
                       else f"{f} ({'大運' if r['pillar'] == 'luck' else POS[POS_EN.index(r['pillar'])] + '柱'})")
                flags.append("歲運並臨" if f == "歲運並臨" else lab)
        if ab == br[0]:
            flags.append("值太歲 (流年支 = 年支)")
        if MOD(ab - br[0], 12) == 6:
            flags.append("沖太歲 (流年支沖年支)")
        if MOD(STEM_EL[dm] - STEM_EL[aS], 5) == 2:
            flags.append(f"歲傷日干 (歲干{STEMS[aS]}剋日干{STEMS[dm]})")
        if MOD(STEM_EL[aS] - STEM_EL[dm], 5) == 2:
            flags.append(f"日犯歲君 (日干{STEMS[dm]}剋歲干{STEMS[aS]})")
        ci0 = MOD(idx[1] + (cur["index"] if forward else -cur["index"]), 60) if cur else -1
        cS, cB = (ci0 % 10, ci0 % 12) if cur else (-1, -1)
        if cur and MOD(STEM_EL[aS] - STEM_EL[cS], 5) == 2:
            flags.append(f"運剋歲 (運干{STEMS[cS]}剋歲干{STEMS[aS]})")
        if cur and MOD(cB - ab, 12) == 6:
            flags.append(f"運剋歲 (運支{BRANCHES[cB]}沖歲支{BRANCHES[ab]})")
        if isHe5(dm, aS) and isLiuhe(br[2], ab):
            flags.append("晦氣 (日柱天合地合歲君; 淵海 p.436)")
        if n == 4 and isHe5(st[3], aS) and isLiuhe(br[3], ab):
            flags.append("晦氣 (時柱天合地合歲君; 陸 p.221)")
        if cur and isHe5(cS, aS):
            flags.append("晦氣 (運干合歲干; 淵海 p.436)")
        if isHe5(dm, aS):
            flags.append(f"晦氣 (日干合歲干; 三命 §2.16, {'日干合太歲: heavier' if dm % 2 == 0 else '太歲合日干: lighter'})")
        if n == 4 and isHe5(st[3], aS):
            flags.append("晦氣 (時干合歲干; 三命 §2.16)")
        if REN[dm] >= 0 and REN[dm] in br:
            r = REN[dm]

            def hits(x):
                return MOD(x - r, 12) == 6 or isLiuhe(x, r) or (x != r and sanheGroup(x) == sanheGroup(r))
            yh = hits(ab)
            lh = hits(cB) if cur else False
            if yh or lh:
                flags.append(f"陽刃沖合歲君 (刃{BRANCHES[r]}: {'流年與大運俱沖合' if yh and lh else '流年沖合, 大運不: 減半' if yh else '大運沖合, 流年不: 減半'}; 三命 §6.72)")
        age = Y - bl["year"] + 1
        sp = yearSpan(Y)
        period = {"start": sp["start"], "end": sp["end"], "startUtc": isoFromJd(sp["a"]), "startLocal": sp["startLocal"], "endUtc": isoFromJd(sp["b"]),
                  "note": f"流年 {Y} {gz(ai)} = {sp['start']} to {sp['end']} ({pz['tz']}); dates before {sp['start']} belong to {Y - 1} {gz(MOD(Y - 5, 60))}"}
        ann = {"year": Y, "ganzhi": gz(ai), "stemTenGod": tenGod(dm, aS), "branchTenGod": tenGod(dm, HIDDEN[ab][0]), "lifeStage": ls(dm, ab), "nayin": NAYIN[math.floor(ai / 2)], "pillarType": pillarType(aS, ab), "xiji": xj(aS, ab),
               "minorLuck": mlEntry(age) if mlOk and age >= 1 else None,
               "luckPillar": cur["ganzhi"] if cur else None}
        if not cur:
            ann["luckNote"] = "before the first 大運 (childhood)" if Y < startC["year"] else "beyond the computed 大運 (raise --luck-count)"
        ann["interactions"] = interactions(sA, bA)
        ann["pillarRelations"] = arel
        ann["flags"] = flags
        if withMonths:
            ann["months"] = monthsFor(Y)
        ann["period"] = period
        return ann
    # 小運
    mlOk = opt["xiaoyun"] == "fixed" or n == 4

    def mlIdx(a):
        return (MOD(2 + (a - 1), 60) if male else MOD(8 - (a - 1), 60)) if opt["xiaoyun"] == "fixed" else MOD(idx[3] + (a if forward else -a), 60)

    def mlEntry(a):
        g = mlIdx(a)
        return {"age": a, "year": bl["year"] + a - 1, "ganzhi": gz(g), "stemTenGod": tenGod(dm, g % 10), "branchTenGod": tenGod(dm, HIDDEN[g % 12][0])}
    mlUntil = max(1, startC["year"] - bl["year"] + 1)
    if mlOk:
        minorLuck = {"method": opt["xiaoyun"],
                     "rule": "淵海 p.115 / 三命 §2.14: men from 丙寅 forward, women from 壬申 backward, age 1 (虛歲) = the first" if opt["xiaoyun"] == "fixed"
                     else f"{'順' if forward else '逆'} from the hour pillar: age 1 (虛歲) = the {'next' if forward else 'previous'} pillar (培訓資料 p.40; 淵海 李峰 p.116; 三命 §2.14)",
                     "ages": "虛歲 1 to the start of the first 大運", "pillars": [mlEntry(k + 1) for k in range(mlUntil)]}
    else:
        minorLuck = {"method": opt["xiaoyun"], "unavailable": "the hour method needs the birth hour (use --xiaoyun fixed with --no-hour)"}
    periodRules = {"periodTz": pz["tz"], "yearBoundary": "立春", "monthBoundary": "節", "dayRule": DAY_RULE, "luckRule": "大運 changes on luck.startDate + 10 years per step", "xijiRule": XIJI_RULE}

    # --- 流日 / 流時 (--day, --days-from/--days-to)
    dc = {"st": st, "br": br, "n": n, "idx": idx, "dm": dm, "male": male, "forward": forward, "luckCount": luckCount, "start": [startC["year"], startC["month"], startC["day"]],
          "pz": pz,
          "gui": TIANYI_RHYME[dm] if opt["guiren"] == "rhyme" else [GUI_YANG[dm] if dayBirth else GUI_YIN[dm]] if opt["guiren"] == "split" else TIANYI[dm],
          "fav": [EL.index(x["element"]) for x in fuyi.get("favourable", [])], "unf": [EL.index(x["element"]) for x in fuyi.get("unfavourable", [])],
          "purpose": _o(o, "purpose", "general"), "sItems": sItems, "bItems": bItems}

    def inputBlock():
        d = dict(input_)
        d["ziHourRule"] = "晚子時 (23-24h keeps the day pillar)" if o.get("lateZi") else "子初換日 (the day pillar changes at 23:00)"
        d["hourKnown"] = not o.get("noHour")
        op = dict(opt)
        if opt["guiren"] == "split":
            op["guirenSplit"] = f"{'晝' if dayBirth else '夜'} birth (卯-申 時辰 = 晝): {'陽貴' if dayBirth else '陰貴'} only"
        d["options"] = op
        return d
    scan = _o(o, "scan", None)
    if scan:
        r = dayScan(dc, scan, bool(o.get("dayHours")), inputBlock(), [x["ganzhi"] for x in pillars], verdict, fuyi)
        r["periodRules"] = periodRules
        return r

    scheme = "stems 1 each (day master included); hidden stems 1 | 0.7+0.3 | 0.6+0.3+0.1 (本氣/中氣/餘氣); month branch x3, day branch x1.5; tenGodGroups exclude the day master"
    if opt["strength"] == "hanchen":
        scheme += f"; 涵辰 mode: {'void month branch counts 0, year branch x3' if monthVoid else 'month not void'}{', void hour branch counts 0' if hourVoid else ''}"
    strength = {"deLing": dmState == "旺" or dmState == "相", "seasonState": dmState, "roots": roots, "helperStems": helpers, "supportWeight": r2(support), "opposeWeight": r2(total - support),
                "percent": pct, "grade": grade, "verdict": verdict, "monthVoid": monthVoid}
    if monthVoid:
        strength["monthVoidNote"] = "月支 is 空亡 (day 旬): the 涵辰 school counts it absent and lets the year branch take the month's share (--strength hanchen; strength-and-useful-god.md §1)"
    strength["specialCandidates"] = special
    siling = {"stem": STEMS[sil], "tenGod": tenGod(dm, sil), "source": silSource}
    siling.update(silNote)
    out = {
        "input": inputBlock(),
        "sex": "male" if male else "female",
        "pillars": pillars,
        "dayMaster": {"stem": STEMS[dm], "element": EL[dmEl], "yinyang": YY[dm % 2], "seasonState": dmState},
        "monthCommand": {"branch": BRANCHES[mb], "season": SEASON[mb], "elementStates": states, "jie": {"name": TERMS[prevJie["k"]], "utc": isoFromJd(prevJie["jdUt"])}, "daysSinceJie": r2(since),
                         "siling": siling},
        "elementCounts": {"visible": elObj(visible, False), "withHidden": elObj(withHidden), "weighted": elObj(weighted), "weightedPercent": pctObj(), "tenGodGroups": grpObj(), "scheme": scheme},
        "strength": strength,
        "pattern": {"monthMainTenGod": mainTg, "candidates": pattern},
        "usefulGodCandidates": useful,
        "interactions": natalInter,
    }
    if resolution:
        out["interactionResolution"] = resolution
    if virtualBranches is not None:
        out["virtualBranches"] = virtualBranches
    out["luck"] = {"direction": "順" if forward else "逆", "rule": f"{'陽' if yangYear else '陰'}年{'男' if male else '女'} → {'順行 (count to the next 節)' if forward else '逆行 (count back to the previous 節)'}",
                   "jie": {"name": TERMS[jie["k"]], "utc": isoFromJd(jie["jdUt"])}, "startOffset": {"years": sy, "months": sm, "days": sd, "hours": sh},
                   "startDate": ymd(startC), "handover": handover, "method": "3 days = 1 year (1 day = 4 months, 2 hours = 10 days), exact clock minutes to the 節; age from the local birth date", "pillars": luck,
                   "beforeFirst": {"start": ymd(bl), "end": prevDate(ymd(startC)), "note": "before the first 大運: read 小運 (minorLuck) with the 流年"} if ymd(bl) < ymd(startC) else None}
    rng = _o(o, "range", None)
    if rng:
        F, T = ymdOf(rng["from"]), ymdOf(rng["to"])

        def ov(s0, e0):
            return {"overlapStart": maxDate(s0, F), "overlapEnd": minDate(e0, T)}
        lp = [dict(l, **ov(l["startDate"], l["endDate"])) for l in luck if l["startDate"] <= T and l["endDate"] >= F]
        notes = []
        if F < ymd(startC):
            notes.append(f"before {ymd(startC)}: no 大運 yet (read 小運 / minorLuck)")
        if luck and T > luck[-1]["endDate"]:
            notes.append(f"after {luck[-1]['endDate']}: beyond the computed 大運 (raise --luck-count)")
        years, ys = [], []
        for Y in range(calendarFromJd(rng["from"])["year"] - 1, calendarFromJd(rng["to"])["year"] + 1):
            sp = yearSpan(Y)
            if sp["start"] <= T and sp["end"] >= F:
                years.append(dict(annualFor(Y, False), **ov(sp["start"], sp["end"])))
                ys.append(Y)
        months = None
        if rng["to"] - rng["from"] <= 1096:
            months = []
            for Y in ys:
                for m in monthsFor(Y):
                    if m["start"] <= T and m["end"] >= F:
                        months.append(dict(m, year=Y, **ov(m["start"], m["end"])))
        per = {"from": F, "to": T, "periodTz": pz["tz"], "luck": lp}
        if notes:
            per["luckNote"] = "; ".join(notes)
        per["years"] = years
        per["months"] = months
        if months is None:
            per["monthsNote"] = "流月 are listed only for windows up to 3 years (1097 days); give a shorter --from/--to for the months"
        out["periods"] = per
    else:
        out["annual"] = annualFor(o["year"], True)
    out["minorLuck"] = minorLuck
    day = _o(o, "day", None)
    if day is not None:
        de = dayEntry(dc, day, True, bool(o.get("dayHours")))
        de["purpose"] = dc["purpose"]
        de["rules"] = DAY_RULES
        de["sources"] = DAY_SOURCES
        P = dayPillars(dc, day)
        cy = calendarFromJd(day)["year"]
        Yd = cy if MOD(cy - 4, 60) == P["yi"] else cy - 1
        sp = yearSpan(Yd)
        date = ymdOf(day)
        mlist = monthsFor(Yd)
        m = next((x for x in mlist if x["start"] <= date <= x["end"]), mlist[0])
        de["yearPeriod"] = {"year": Yd, "ganzhi": gz(P["yi"]), "start": sp["start"], "end": sp["end"]}
        de["monthPeriod"] = {"ganzhi": m["ganzhi"], "jie": m["jie"], "start": m["start"], "end": m["end"]}
        out["day"] = de
    out["periodRules"] = periodRules
    return out


# ------------------------------------------------------------------ 流日 / 流時
BAZI_DAY_PURPOSES = ["general", "marriage", "travel", "move", "money", "career", "exam"]
CHONG_W = [-3, -2, -3, -1]


def isXingB(a, b):
    return (a == b and a in SELF_XING) or any((x == a and y == b) or (x == b and y == a) for x, y in XING2)


def isHaiB(a, b):
    return any((x == a and y == b) or (x == b and y == a) for x, y in HAI)


def CLOCK_ZH(h):
    return "23:00–01:00" if h == 0 else f"{pad_start(2 * h - 1, 2, '0')}:00–{pad_start(2 * h + 1, 2, '0')}:00"


DAY_RULES = {
    "pillars": "流日 = the day pillar of the local civil date; 流年/流月 taken at the end of that date in the birth time zone (the 節 day takes the new month, as zeri); 大運 by its exact start date (luck.startDate + 10 years per step); 流時 by 五鼠遁 from the day stem (子時 = 23:00 of the previous evening to 01:00 under 子初換日)",
    "scoring": "elements (扶抑 用神 +2 / 喜神 +1 / 忌神 -1 for the stem, 喜用 +1 / 忌 -1 for the branch); 日沖 natal 年支 -3, 月支 -2, 日支 -3, 時支 -1, each 天剋地沖 with that pillar -2 more; 刑/害 -1, 六合/三合 +1; 伏吟 of a natal pillar -1; 日沖運支 -2, 天剋地沖 大運 -2, 伏吟 大運 -1; 日沖太歲 (歲破日) -3, 天剋地沖 流年 -2, 伏吟 流年 -1; 日沖月建 (月破日) -2, 天剋地沖 流月 -1; three or more 伏吟 among 大運/流年/流月/流日 and the natal pillars -2; 天乙貴人 day +1, 祿 day +1; purpose: topic star on the day stem / branch 本氣 +1 (0 when it is a 忌神), 驛馬 (travel, move), 桃花/紅鸞/天喜 (marriage), 文昌 (exam) +1. Rating: 吉 >= 3, 凶 <= -2, else 平",
    "hours": "時干 用神 +2 / 喜神 +1 / 忌神 -1, 時支 喜用 +1 / 忌 -1; 時沖 natal 年支/日支 -2 each, 天剋地沖 日柱 -1 more; 時沖流日 (日破時) -2; 天乙貴人 / 祿 hour +1",
}
DAY_SOURCES = {
    "method": "林國雄 p.145 (a missing 用神 is supplied by 大運/流年/流月/流日/流時, down to the hours of its element) and p.190 (a husband's death on the day the 運/年/月/日/時 combined a strong 傷官); 培訓資料 pp.102-103 (如何斷流月: a year's matter shows when its element is strongest in the 流月; 喜用 element hours are 吉時); 陸 p.220 (毛澤東 1976: 伏吟 across 大運/流年/流月/流日); luck-cycles.md §5-§9",
    "elements": "扶抑 用神 candidates (usefulGodCandidates.fuyi); the same weights as zeri personFlags",
    "clashes": "日沖/刑/害/合 the natal branches: zeri weights (李羽宸 陰盤 p.143; 三命 §2.15) with 沖年月則急, 沖日時則緩 (子平真詮 p.281); 天剋地沖/伏吟/歲運並臨: luck-cycles.md §6-7 (淵海 p.435 征太歲; 三命 §2.15; 陸 p.220)",
    "taiSui": "日沖太歲 = 歲破日 (李羽宸 陰盤 p.143: 不選與太歲相沖的日子); 日沖月建 = 月破日 (zeri.md)",
    "shensha": "天乙貴人 (the chart's --guiren table), 祿, 文昌 by the day stem; 驛馬/桃花 by the 日支 or 年支 三合 group; 紅鸞/天喜 by the 年支 (shensha.md; 淵海; 陸 表7.4)",
    "purpose": "topic stars: money 財/食傷, career 官殺/印, exam 印/官殺 + 文昌, marriage the spouse star (男 財, 女 官殺) + 桃花/紅鸞/天喜, travel/move 驛馬 (topics.md §2, §3, §4, §7, §8; luck-cycles.md §9: luck activates the god that stands for the event)",
    "hours": "時辰 of the 用神 element (林 p.145; 培訓資料 p.103); hours that 沖 the natal year/day branch or the day itself (日破時) as zeri --shichen",
}
PURPOSE_GROUPS = {"general": [], "marriage": [], "travel": [], "move": [], "money": [2, 1], "career": [3, 4], "exam": [4, 3]}


def dayEndUt(D, z):
    """The last second of local date D in the period zone (流年/流月 of a date: the 節 day takes the new month)."""
    o1 = zoneOffsetAt(D + 0.5, z["tz"], z["lon"])
    return D + 0.5 - zoneOffsetAt(D + 0.5 - o1 / 1440, z["tz"], z["lon"]) / 1440 - 1 / 86400


def dayPillars(c, D):
    """流年/流月/流日 pillars and the 大運 for a local day number. li: 大運 index, -1 before the first, -2 beyond the computed ones."""
    p = fourPillars(dayEndUt(D, c["pz"]), D, 12)

    def ls(i):
        y, m, d = addYmd(c["start"][0], c["start"][1], c["start"][2], 10 * (i - 1), 0)
        return julianDay(y, m, d, 12)
    li = -1
    for i in range(1, c["luckCount"] + 1):
        if D >= ls(i):
            li = i
    if li == c["luckCount"] and D >= ls(c["luckCount"] + 1):
        li = -2
    return {"di": p["dayIdx"], "yi": p["yearIdx"], "mi": p["monthIdx"], "li": li, "lgi": MOD(c["idx"][1] + (li if c["forward"] else -li), 60) if li > 0 else -1}


def dayShensha(c, db):
    r = []
    if db in c["gui"]:
        r.append("天乙貴人")
    if WENCHANG[c["dm"]] == db:
        r.append("文昌")
    if LU[c["dm"]] == db:
        r.append("祿神")
    if REN[c["dm"]] == db:
        r.append("羊刃")
    if SANHE_SS["驛馬"][GRP[c["br"][2]]] == db or SANHE_SS["驛馬"][GRP[c["br"][0]]] == db:
        r.append("驛馬")
    if SANHE_SS["桃花"][GRP[c["br"][2]]] == db or SANHE_SS["桃花"][GRP[c["br"][0]]] == db:
        r.append("桃花(咸池)")
    if MOD(3 - c["br"][0], 12) == db:
        r.append("紅鸞")
    if MOD(9 - c["br"][0], 12) == db:
        r.append("天喜")
    return r


def elementReasons(c, s, b, lab, pa):
    if not c["fav"]:
        return
    se, be = STEM_EL[s], BRANCH_EL[b]
    if se == c["fav"][0]:
        pa(2, f"{lab}干 {STEMS[s]}{EL[se]} = 用神 (扶抑)")
    elif se in c["fav"]:
        pa(1, f"{lab}干 {STEMS[s]}{EL[se]} = 喜神 (扶抑)")
    elif se in c["unf"]:
        pa(-1, f"{lab}干 {STEMS[s]}{EL[se]} = 忌神 (扶抑)")
    if be in c["fav"]:
        pa(1, f"{lab}支 {BRANCHES[b]}{EL[be]} = 喜用")
    elif be in c["unf"]:
        pa(-1, f"{lab}支 {BRANCHES[b]}{EL[be]} = 忌神")


def _sgn(n):
    return f"{'+' if n > 0 else ''}{n}"


def scoreDay(c, P):
    ds, db = P["di"] % 10, P["di"] % 12
    reasons, flags = [], []
    score = 0

    def pa(n, r):
        nonlocal score
        score += n
        reasons.append(f"{_sgn(n)} {r}")
    elementReasons(c, ds, db, "日", pa)
    for k in range(c["n"]):
        b = c["br"][k]
        rel = pillarRelations(ds, db, c["st"][k], b)
        if MOD(db - b, 12) == 6:
            pa(CHONG_W[k], f"日沖{POS[k]}支 {BRANCHES[b]}")
            if "天剋地沖" in rel:
                pa(-2, f"天剋地沖 {POS[k]}柱 {gz(c['idx'][k])}")
        if isXingB(db, b):
            pa(-1, f"日刑{POS[k]}支 {BRANCHES[b]}")
        if isHaiB(db, b):
            pa(-1, f"日害{POS[k]}支 {BRANCHES[b]}")
        if isLiuhe(db, b):
            pa(1, f"日合{POS[k]}支 {BRANCHES[b]} (六合)")
        if db != b and sanheGroup(db) == sanheGroup(b):
            pa(1, f"日合{POS[k]}支 {BRANCHES[b]} (三合)")
        if "伏吟" in rel:
            pa(-1, f"伏吟 {POS[k]}柱 {gz(c['idx'][k])} (反吟伏吟淚淋淋: 林 p.190)")
        for f in rel:
            flags.append(f"伏吟 ({POS[k]}柱)" if f == "伏吟" else "反吟 (天剋地沖 日柱)" if k == 2 else f"天剋地沖 ({POS[k]}柱)")
    if P["lgi"] >= 0:
        ls_, lb = P["lgi"] % 10, P["lgi"] % 12
        rel = pillarRelations(ds, db, ls_, lb)
        if MOD(db - lb, 12) == 6:
            pa(-2, f"日沖運支 {BRANCHES[lb]}")
            flags.append(f"日沖運支 ({BRANCHES[lb]})")
        if "天剋地沖" in rel:
            pa(-2, f"天剋地沖 大運 {gz(P['lgi'])}")
            flags.append("天剋地沖 (大運)")
        if "伏吟" in rel:
            pa(-1, f"伏吟 大運 {gz(P['lgi'])}")
            flags.append("伏吟 (大運)")
    ys, yb = P["yi"] % 10, P["yi"] % 12
    rel = pillarRelations(ds, db, ys, yb)
    if MOD(db - yb, 12) == 6:
        pa(-3, f"日沖太歲 {BRANCHES[yb]} (歲破日; 李羽宸 p.143)")
        flags.append("歲破日 (日沖太歲)")
    if "天剋地沖" in rel:
        pa(-2, f"天剋地沖 流年 {gz(P['yi'])} (征太歲; 淵海 p.435)")
        flags.append("天剋地沖 (流年)")
    if "伏吟" in rel:
        pa(-1, f"伏吟 流年 {gz(P['yi'])}")
        flags.append("伏吟 (流年)")
    ms, mb = P["mi"] % 10, P["mi"] % 12
    rel = pillarRelations(ds, db, ms, mb)
    if MOD(db - mb, 12) == 6:
        pa(-2, f"日沖月建 {BRANCHES[mb]} (月破日)")
        flags.append("月破日 (日沖月建)")
    if "天剋地沖" in rel:
        pa(-1, f"天剋地沖 流月 {gz(P['mi'])}")
        flags.append("天剋地沖 (流月)")
    if "伏吟" in rel:
        flags.append("伏吟 (流月)")
    if P["lgi"] >= 0 and P["lgi"] == P["yi"]:
        flags.append(f"歲運並臨 (流年 = 大運 {gz(P['yi'])}; 三命 §2.15: 凶 only when it is 羊刃/七殺 for the chart)")
    for k in range(c["n"]):
        if P["mi"] == c["idx"][k]:
            flags.append(f"伏吟 (流月 = {POS[k]}柱)")
    mv = [P["lgi"], P["yi"], P["mi"], P["di"]]
    fy = 0
    for i in range(4):
        if mv[i] < 0:
            continue
        for k in range(c["n"]):
            if mv[i] == c["idx"][k]:
                fy += 1
        for j in range(i + 1, 4):
            if mv[i] == mv[j]:
                fy += 1
    if fy >= 3:
        pa(-2, f"多重伏吟 ×{fy} among 大運/流年/流月/流日 and the natal pillars (陸 p.220: 毛澤東 1976)")
        flags.append(f"多重伏吟 ×{fy}")
    ss = dayShensha(c, db)
    if "天乙貴人" in ss:
        pa(1, f"天乙貴人日 ({STEMS[c['dm']]} → {BRANCHES[db]})")
    if "祿神" in ss:
        pa(1, f"祿日 ({STEMS[c['dm']]}祿在{BRANCHES[db]})")
    if (c["purpose"] == "travel" or c["purpose"] == "move") and "驛馬" in ss:
        pa(1, f"驛馬日 ({BRANCHES[db]})")
    if c["purpose"] == "marriage":
        for x in ("桃花(咸池)", "紅鸞", "天喜"):
            if x in ss:
                pa(1, f"{x}日 ({BRANCHES[db]})")
    if c["purpose"] == "exam" and "文昌" in ss:
        pa(1, f"文昌日 ({STEMS[c['dm']]} → {BRANCHES[db]})")
    groups = [2 if c["male"] else 3] if c["purpose"] == "marriage" else PURPOSE_GROUPS[c["purpose"]]
    for lab, h in (("日干", ds), ("日支本氣", HIDDEN[db][0])):
        g = relOf(c["dm"], h)
        if g not in groups:
            continue
        if STEM_EL[h] in c["unf"]:
            pa(0, f"{lab} {STEMS[h]}{tenGod(c['dm'], h)} = topic star ({GROUP[g]}) but 忌神: the matter stirs with strain")
        else:
            pa(1, f"{lab} {STEMS[h]}{tenGod(c['dm'], h)} = topic star ({GROUP[g]})")
    return {"score": score, "rating": "吉" if score >= 3 else "凶" if score <= -2 else "平", "flags": flags, "reasons": reasons, "shensha": ss}


def scoreHours(c, di):
    ds, db = di % 10, di % 12
    out = []
    for h in range(12):
        hs = ((ds % 5) * 2 + h) % 10
        reasons = []
        score = 0

        def pa(n, r):
            nonlocal score
            score += n
            reasons.append(f"{_sgn(n)} {r}")
        elementReasons(c, hs, h, "時", pa)
        for k in (0, 2):
            if MOD(h - c["br"][k], 12) == 6:
                pa(-2, f"時沖{POS[k]}支 {BRANCHES[c['br'][k]]}")
                if k == 2 and "天剋地沖" in pillarRelations(hs, h, c["st"][2], c["br"][2]):
                    pa(-1, f"天剋地沖 日柱 {gz(c['idx'][2])}")
        if MOD(h - db, 12) == 6:
            pa(-2, f"時沖流日 {BRANCHES[db]} (日破時)")
        if h in c["gui"]:
            pa(1, f"天乙貴人時 ({STEMS[c['dm']]} → {BRANCHES[h]})")
        if LU[c["dm"]] == h:
            pa(1, f"祿時 ({STEMS[c['dm']]}祿在{BRANCHES[h]})")
        out.append({"branch": BRANCHES[h] + "時", "ganzhi": STEMS[hs] + BRANCHES[h], "clock": CLOCK_ZH(h), "stemTenGod": tenGod(c["dm"], hs), "branchTenGod": tenGod(c["dm"], HIDDEN[h][0]),
                    "score": score, "reasons": reasons})
    return out


def dayEntry(c, D, full, hours):
    P = dayPillars(c, D)
    ds, db = P["di"] % 10, P["di"] % 12
    sc = scoreDay(c, P)
    base = {"date": ymd(calendarFromJd(D)), "ganzhi": gz(P["di"]), "stemTenGod": tenGod(c["dm"], ds), "branchTenGod": tenGod(c["dm"], HIDDEN[db][0]),
            "yearPillar": gz(P["yi"]), "monthPillar": gz(P["mi"]), "luckPillar": gz(P["lgi"]) if P["lgi"] >= 0 else None}
    if P["lgi"] < 0:
        base["luckNote"] = "before the first 大運 (childhood)" if P["li"] == -1 else "beyond the computed 大運 (raise --luck-count)"
    if full:
        S, B = list(c["sItems"]), list(c["bItems"])
        if P["lgi"] >= 0:
            S.append(Item("運干", P["lgi"] % 10, 4, False))
            B.append(Item("運支", P["lgi"] % 12, 4, False))
        S += [Item("歲干", P["yi"] % 10, 5, False), Item("流月干", P["mi"] % 10, 6, False), Item("流日干", ds, 7, True)]
        B += [Item("歲支", P["yi"] % 12, 5, False), Item("流月支", P["mi"] % 12, 6, False), Item("流日支", db, 7, True)]
        rel = []
        for k in range(c["n"]):
            f = pillarRelations(ds, db, c["st"][k], c["br"][k])
            if f:
                rel.append({"pillar": POS_EN[k], "flags": f})
        for nm, g in (("luck", P["lgi"]), ("annual", P["yi"]), ("monthly", P["mi"])):
            if g >= 0:
                f = pillarRelations(ds, db, g % 10, g % 12)
                if f:
                    rel.append({"pillar": nm, "flags": f})
        base.update({"hiddenTenGods": [STEMS[h] + tenGod(c["dm"], h) for h in HIDDEN[db]], "lifeStage": lifeStage(c["dm"], db), "nayin": NAYIN[math.floor(P["di"] / 2)],
                     "pillarType": pillarType(ds, db), "interactions": interactions(S, B), "pillarRelations": rel})
    base.update({"shensha": sc["shensha"], "flags": sc["flags"], "score": sc["score"], "rating": sc["rating"], "reasons": sc["reasons"]})
    if hours:
        base["hours"] = scoreHours(c, P["di"])
    return base


def dayScan(c, w, hours, input_, pillars, verdict, fuyi):
    all_ = []
    for D in range(w["from"], w["to"] + 1):
        all_.append({"D": D, "score": scoreDay(c, dayPillars(c, D))["score"]})
    best = sorted(all_, key=lambda x: (-x["score"], x["D"]))
    worst = sorted(all_, key=lambda x: (x["score"], x["D"]))
    ue = {"favourable": [EL[e] for e in c["fav"]], "unfavourable": [EL[e] for e in c["unf"]], "basis": "usefulGodCandidates.fuyi (扶抑)"}
    if not c["fav"]:
        ue["note"] = js_str(fuyi["reason"])
    lowest = []
    for x in worst[0:min(5, len(all_))]:
        e = dayEntry(c, x["D"], False, False)
        lowest.append({"date": e["date"], "ganzhi": e["ganzhi"], "score": e["score"], "rating": e["rating"], "flags": e["flags"]})
    return {
        "input": input_, "sex": "male" if c["male"] else "female",
        "natal": {"pillars": pillars, "dayMaster": STEMS[c["dm"]] + EL[STEM_EL[c["dm"]]], "strength": verdict, "usefulElements": ue,
                  "tianYi": "".join(BRANCHES[b] for b in c["gui"]), "lu": BRANCHES[LU[c["dm"]]]},
        "dayScan": {"from": ymd(calendarFromJd(w["from"])), "to": ymd(calendarFromJd(w["to"])), "purpose": c["purpose"], "evaluated": len(all_),
                    "days": [dayEntry(c, x["D"], False, hours) for x in best[0:w["top"]]], "lowest": lowest},
        "rules": DAY_RULES, "sources": DAY_SOURCES,
        "note": "Reference only. 流日/流時 refine a 大運/流年 picture; the books time events by 大運 and 流年 first (luck-cycles.md §5, §9). Medical, legal and safety decisions come first.",
    }
