# 六爻 (納甲筮法): casting, the 納甲 chart, 月建 / 日辰 effects, changes, patterns, 用神, 應期 and the 周易 texts.
# Port of ts/src/liuyao.ts (same identifiers, rules, keys, order and messages).
import math
import re
from .meihua_text import ZHOUYI
from .meihua import TRI, triOf, lineOf, hexByQuery
from .calendar import STEMS, BRANCHES, gz, gzIndex, lunarFromDay
from .periods import ymdOf

EL = ["木", "火", "土", "金", "水"]
BR_EL = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
TRI_EL = [3, 3, 1, 0, 0, 4, 2, 2]
BITS = ["111", "110", "101", "100", "011", "010", "001", "000"]
NJ_STEM = [[0, 8], [3, 3], [5, 5], [6, 6], [7, 7], [4, 4], [2, 2], [1, 9]]
NJ_BR = [[0, 2, 4, 6, 8, 10], [5, 3, 1, 11, 9, 7], [3, 1, 11, 9, 7, 5], [0, 2, 4, 6, 8, 10], [1, 11, 9, 7, 5, 3], [2, 4, 6, 8, 10, 0], [4, 6, 8, 10, 0, 2], [7, 5, 3, 1, 11, 9]]
LQ = ["父母", "兄弟", "子孫", "妻財", "官鬼"]
LQ_OFF = [4, 0, 1, 2, 3]
LS = ["青龍", "朱雀", "勾陳", "螣蛇", "白虎", "玄武"]
LS_START = [0, 0, 1, 1, 2, 3, 4, 4, 5, 5]
STAGES = ["長生", "沐浴", "冠帶", "臨官", "帝旺", "衰", "病", "死", "墓", "絕", "胎", "養"]
CS_START = [11, 2, 8, 5, 8]
KIND = ["本宮", "1世", "2世", "3世", "4世", "5世", "游魂", "歸魂"]
POS = ["初", "二", "三", "四", "五", "上"]
MARK = {6: "Ｘ", 7: "′", 8: "〞", 9: "○"}
VALUE_NAME = {6: "老陰", 7: "少陽", 8: "少陰", 9: "老陽"}
NAYIN = ["海中金", "爐中火", "大林木", "路旁土", "劍鋒金", "山頭火", "澗下水", "城頭土", "白蠟金", "楊柳木", "泉中水", "屋上土", "霹靂火", "松柏木", "長流水",
         "沙中金", "山下火", "平地木", "壁上土", "金箔金", "覆燈火", "天河水", "大驛土", "釵釧金", "桑柘木", "大溪水", "沙中土", "天上火", "石榴木", "大海水"]
JIN = [[11, 0], [2, 3], [5, 6], [8, 9], [1, 4], [4, 7], [7, 10], [10, 1]]
SANHE = [[8, 0, 4, 4], [11, 3, 7, 0], [2, 6, 10, 1], [5, 9, 1, 3]]
HOUTIAN_OPP = [4, 3, 5, 1, 0, 2, 7, 6]
XIANTIAN_OPP = [7, 6, 5, 4, 3, 2, 1, 0]

LY_OPTIONS = [
    ["guashen", ["month", "none"]], ["fushen", ["missing", "all"]], ["ripo", ["on", "off"]], ["chongsan", ["no", "yes"]], ["kong-rule", ["zengshan", "old", "wang"]],
    ["liangxian", ["wang", "liu", "zengshan"]], ["yongshen-rule", ["liuqin", "li"]], ["jintui", ["eight", "sizheng"]], ["sanhe", ["static", "moving"]],
]
LY_TOPICS = [
    ["self", "世", 0, "oneself", []], ["health", "世", 0, "one's own illness (劉 p.89 自占: 世; the illness = 官鬼, medicine = 子孫)", ["官鬼", "子孫"]],
    ["travel", "世", 0, "one's own journey (王 p.61)", ["應"]], ["contest", "世", 0, "one's own side in a match (王 p.50; 應 = the opponent)", ["應"]],
    ["other", "應", 1, "a stranger, neighbour, the other party (王 p.15)", []], ["opponent", "應", 1, "an enemy or opposing party", ["世"]],
    ["partner", "應", 1, "a partner in a deal (王 p.15)", ["世"]], ["proxy-illness", "應", 1, "an unrelated person's illness asked by proxy (劉 p.89 代占: 應; 正宗 rejects the 應 for relatives: use their 六親)", ["官鬼"]],
    ["parents", "父母", 1, "parents, grandparents, uncles and aunts, parents-in-law", []], ["elders", "父母", 1, "elders, superiors who protect", []],
    ["teacher", "父母", 1, "teachers", []], ["house", "父母", 0, "a house, land, buildings", []], ["vehicle", "父母", 0, "vehicles, boats", []],
    ["documents", "父母", 0, "documents, contracts, certificates, letters, news", []], ["school", "父母", 0, "schools, studies", []],
    ["rain", "父母", 0, "rain (王 p.47)", []], ["exam", "官鬼", 0, "an exam: rank (官鬼) and marks (父母) read together (王 p.72)", ["父母"]],
    ["career", "官鬼", 0, "rank, office, a job, promotion, a superior", ["父母"]], ["lawsuit", "官鬼", 0, "a lawsuit (劉 p.130: 世 against 應)", ["世", "應"]],
    ["husband", "官鬼", 1, "a husband or boyfriend (a woman asking)", []], ["illness", "官鬼", 0, "the illness itself", ["子孫"]],
    ["thief", "官鬼", 0, "a thief, danger, a ghost", []], ["head-wind", "官鬼", 0, "a head wind on a voyage (逆風; 正宗 用神分類定例)", []], ["siblings", "兄弟", 1, "siblings, cousins", []],
    ["brother-in-law", "兄弟", 1, "a sister's husband (正宗: 兄弟; 增刪 用神章 takes the 世, 「予屢得驗」)", ["世"]],
    ["friends", "兄弟", 1, "friends, colleagues, classmates, rivals", []], ["wife", "妻財", 1, "a wife or girlfriend (a man asking)", []],
    ["money", "妻財", 0, "money, wealth, wages, goods, prices (子孫 = its source, 兄弟 = the robber)", ["子孫", "兄弟"]],
    ["lost-item", "妻財", 0, "a lost object (劉 p.130; 王 p.68)", []], ["employees", "妻財", 1, "employees, servants (劉 prefers 子孫, p.17)", ["子孫"]],
    ["children", "子孫", 1, "children, grandchildren, students, juniors", []], ["pets", "子孫", 0, "pets, livestock", []],
    ["medicine", "子孫", 0, "medicine, a doctor, a treatment", ["官鬼"]], ["fine-weather", "子孫", 0, "fine weather (王 p.47; sun = 妻財)", ["妻財"]],
    ["tail-wind", "子孫", 0, "a following wind on a voyage (順風; 增刪 舟行章 「以子孫為順風」)", []],
    ["injury", "克世", 0, "an injury: the line that 克 the 世 (王 p.16)", []],
]
YS_ALIAS = [["父", "父母"], ["兄", "兄弟"], ["子", "子孫"], ["財", "妻財"], ["才", "妻財"], ["官", "官鬼"], ["鬼", "官鬼"]]


def chong(a, b):
    return (a - b + 12) % 12 == 6


def he(a, b):
    return (a + b) % 12 == 1


def heOf(b):
    return (13 - b) % 12


def chongOf(b):
    return (b + 6) % 12


def stage(e, b):
    return (b - CS_START[e] + 12) % 12


def grade(e, mb):
    m = BR_EL[mb]
    if e == m:
        return "旺"
    if (m + 1) % 5 == e:
        return "相"
    if (e + 1) % 5 == m:
        return "休"
    if (e + 2) % 5 == m:
        return "囚"
    return "死"


def rel(s, o):
    if s == o:
        return "比和"
    if (s + 1) % 5 == o:
        return "生"
    if (s + 2) % 5 == o:
        return "克"
    if (o + 1) % 5 == s:
        return "洩"
    return "耗"


def liuqinOf(p, e):
    if e == p:
        return "兄弟"
    if (e + 1) % 5 == p:
        return "父母"
    if (p + 1) % 5 == e:
        return "子孫"
    if (p + 2) % 5 == e:
        return "妻財"
    return "官鬼"


def triIdx(s):
    return BITS.index(s)


def hexRow(up, lo):
    for r in ZHOUYI:
        if r[3] == TRI[up] and r[4] == TRI[lo]:
            return r
    raise ValueError("internal: hexagram not found")


def palaceOf(bits):
    c = list(bits)

    def lo():
        return triIdx("".join(c[0:3]))

    def up():
        return triIdx("".join(c[3:]))

    def f(i):
        c[i] = "0" if c[i] == "1" else "1"
    if lo() == up():
        return [up(), 0]
    for k in range(5):
        f(k)
        if lo() == up():
            return [lo(), k + 1]
    f(3)
    if lo() == up():
        return [lo(), 6]
    f(0)
    f(1)
    f(2)
    return [lo(), 7]


SHI_OF = [6, 1, 2, 3, 4, 5, 4, 3]


def najia(bits):
    lo, up = triIdx(bits[0:3]), triIdx(bits[3:])
    br, st = [], []
    for i in range(6):
        br.append(NJ_BR[lo][i] if i < 3 else NJ_BR[up][i])
        st.append(NJ_STEM[lo][0] if i < 3 else NJ_STEM[up][1])
    return {"br": br, "st": st}


def gzOf(s, b):
    return STEMS[s] + BRANCHES[b]


def nayinOf(s, b):
    return NAYIN[gzIndex(s, b) // 2]


# ------------------------------------------------------------------ casting
def lyRng(seed):
    st = [(seed ^ 0x9e3779b9) & 0xffffffff]
    if st[0] == 0:
        st[0] = 1

    def nxt():
        s = st[0]
        s = (s ^ (s << 13)) & 0xffffffff
        s = (s ^ (s >> 17)) & 0xffffffff
        s = (s ^ (s << 5)) & 0xffffffff
        st[0] = s
        return s
    return nxt


def castCoins(seed):
    r = lyRng(seed)
    values, throws = [], []
    for _ in range(6):
        t, n = "", 0
        for _k in range(3):
            b = r() >> 31
            t += "背" if b else "字"
            n += b
        values.append(6 + n)
        throws.append(t)
    return {"values": values, "throws": throws}


def castYarrow(seed):
    r = lyRng(seed)
    values, changes = [], []
    for _ in range(6):
        n = 49
        ch = []
        for _k in range(3):
            L = 1 + (r() % (n - 2))
            R = n - L - 1
            rem = 1 + (4 if L % 4 == 0 else L % 4) + (4 if R % 4 == 0 else R % 4)
            ch.append(rem)
            n -= rem
        values.append(n // 4)
        changes.append(ch)
    return {"values": values, "changes": changes}


def valuesOf(up, lo, moving):
    bits = BITS[lo] + BITS[up]
    v = []
    for i in range(6):
        y, m = bits[i] == "1", (i + 1) in moving
        v.append((9 if m else 7) if y else (6 if m else 8))
    return v


# ------------------------------------------------------------------ the chart
def liuyaoChart(values, x, o, ysIn):
    mb, db, ds = x["mb"], x["dayIdx"] % 12, x["dayIdx"] % 10
    yb = x["yearIdx"] % 12 if x["yearIdx"] >= 0 else -1
    xs = (db - ds + 12) % 12
    k1, k2 = (xs + 10) % 12, (xs + 11) % 12

    def isKong(b):
        return b == k1 or b == k2
    bits = "".join("1" if v in (7, 9) else "0" for v in values)
    moving = [v in (6, 9) for v in values]
    nMoving = sum(1 for m in moving if m)
    bBits = "".join(("0" if c == "1" else "1") if moving[i] else c for i, c in enumerate(bits))
    pal, pos = palaceOf(bits)
    P, shi = TRI_EL[pal], SHI_OF[pos]
    ying = (shi + 2) % 6 + 1
    nj, bnj = najia(bits), najia(bBits)
    br, bbr = nj["br"], bnj["br"]
    lineEl = [BR_EL[b] for b in br]
    sources = {}

    def state(b):
        e = BR_EL[b]
        ms, dsg = stage(e, mb), stage(e, db)
        g = grade(e, mb)
        return {"monthGrade": g, "classicGrade": g if g == "旺" or g == "相" else "休囚", "yuQi": (mb == 7 and e == 1) or (mb == 1 and e == 4) or (mb == 4 and e == 0), "onMonth": b == mb, "monthRelation": rel(BR_EL[mb], e), "monthHe": he(b, mb), "yuePo": chong(b, mb), "monthStage": STAGES[ms],
                "onDay": b == db, "dayRelation": rel(BR_EL[db], e), "dayHe": he(b, db), "dayChong": chong(b, db), "dayStage": STAGES[dsg], "kong": isKong(b),
                "taiSui": None if yb < 0 else b == yb, "suiPo": None if yb < 0 else chong(b, yb)}

    def wangXiang(s):
        return s["monthGrade"] == "旺" or s["monthGrade"] == "相" or s["monthHe"]

    def weak(s):
        return not wangXiang(s)

    def movingActs(e, self, what):
        out = []
        for i in range(6):
            if moving[i] and i != self and ((lineEl[i] + 1) % 5 == e if what == "生" else (lineEl[i] + 2) % 5 == e):
                out.append(i + 1)
        return out

    def movingChongs(b, self):
        return [i + 1 for i in range(6) if moving[i] and i != self and chong(br[i], b)]

    def kongTypes(s, e, mv, self, actor):
        t = []
        if not s["kong"]:
            return t
        mvSheng = len(movingActs(e, self, "生")) > 0 if actor else False
        mvKe = len(movingActs(e, self, "克")) > 0 if actor else False
        if s["onMonth"]:
            t.append("建空")
        if mv:
            t.append("動空")
        if s["dayChong"]:
            t.append("沖空")
        if s["monthGrade"] == "旺" or s["monthGrade"] == "相":
            dr = s["dayRelation"]
            t.append("真旺相空" if dr == "生" or dr == "比和" else "克空" if dr == "克" else "半空" if dr == "洩" else "旺相空")
        if s["yuePo"]:
            t.append("破空")
        if s["monthStage"] == "絕":
            t.append("絕空")
        season = not (mb == 1 or mb == 4 or mb == 7 or mb == 10)
        if s["monthGrade"] == "死" and season:
            t.append("真空")
        if s["dayRelation"] == "生" or s["monthRelation"] == "生" or mvSheng:
            t.append("援空")
        if s["dayRelation"] != "克" and s["monthRelation"] != "克" and not mvKe:
            t.append("安空")
        if (s["yuePo"] or s["monthStage"] == "絕" or (s["monthGrade"] == "死" and season)) and (s["dayRelation"] == "克" or mvKe):
            t.append("傷空")
        return t

    def kongEmpty(s, mv, fu, keByFei, helped, fanFuKe=False):
        if not s["kong"]:
            return None
        if o["kongRule"] == "zengshan" and fanFuKe:
            return True
        if mv or s["dayChong"]:
            return False
        if o["kongRule"] == "old":
            return not (s["onMonth"] or wangXiang(s))
        if o["kongRule"] == "wang":
            w = weak(s) and not helped
            return w or (fu and keByFei)
        return True

    def kongNote(s, kind, mv, helped, fanFuKe, keByFei):
        if not s["kong"] or o["kongRule"] != "zengshan":
            return None
        season = not (mb == 1 or mb == 4 or mb == 7 or mb == 10)
        if s["yuePo"]:
            return "月破 + 空: 到底空 (增刪 旬空章 「月破為空」)"
        if s["monthGrade"] == "死" and season:
            return "真空 (春土 夏金 秋木 冬火): 到底空 (增刪 旬空章 「眞空為空」)"
        if fanFuKe:
            return "反伏 + 克: 到底空 (增刪 旬空章 「爻反伏而被克為空」)"
        why = []
        if kind == "fu":
            return "不為空 (伏而旺相): 空 now, acts when it leaves 空 (增刪 旬空章)" if wangXiang(s) else "伏 休囚 + 空" + (" 而被克" if keByFei else "") + ": 到底空 (增刪 旬空章; 睽→損 「伏而又空，空而被克」)"
        if wangXiang(s):
            why.append("旺相")
        if mv:
            why.append("動")
        if kind == "changed":
            why.append("化空")
        if helped:
            why.append("日建/動爻 生扶")
        if s["dayChong"]:
            why.append("日沖 (沖空則實)")
        if why:
            return "不為空 (" + ", ".join(why) + "): 空 now, acts when it leaves 空 (增刪 旬空章)"
        return "static 休囚 + 空, no help: 到底空 (增刪 旬空章 「卦不動為空」)"
    # ---- lines
    anDong, riPo, lines = [], [], []
    for i in range(6):
        b, e, mv = br[i], lineEl[i], moving[i]
        s = state(b)
        mvSheng = movingActs(e, i, "生")
        wx = wangXiang(s) or len(mvSheng) > 0 or s["monthStage"] == "長生"
        ad = (not mv) and s["dayChong"] and wx
        rp = (not mv) and s["dayChong"] and (not wx) and o["ripo"] == "on"
        anDong.append(ad)
        riPo.append(rp)
        eff = []
        if s["onMonth"]:
            eff.append("臨月建")
        if s["monthHe"]:
            eff.append("月合 (合旺)")
        if s["yuePo"]:
            eff.append("月破")
            if (not mv) and weak(s) and s["dayRelation"] != "生" and s["dayRelation"] != "比和" and len(mvSheng) == 0:
                eff.append("真破 (破 + 靜 + 休囚, no help)")
        if s["onDay"]:
            eff.append("臨日")
        if s["dayHe"]:
            eff.append("日合 (絆住)" if mv else "日合 (合起)")
        if s["dayChong"]:
            eff.append(("日沖 → 沖散 (older books)" if o["chongsan"] == "yes" else "日沖動爻 (不散)") if mv else "日沖 → 暗動" if ad else "日沖 → 日破" if rp else "日沖 (休囚)")
        if s["monthHe"] and s["dayChong"]:
            eff.append("合處逢沖")
        if s["yuePo"] and s["dayHe"]:
            eff.append("合住")
        if s["kong"]:
            eff.append("旬空 (沖空則實)" if s["dayChong"] else "旬空")
        if s["taiSui"]:
            eff.append("臨太歲")
        if s["suiPo"]:
            eff.append("歲破")
        if s["yuQi"]:
            eff.append("余氣 (劉 p.29-30; the 增刪 line is doubtful)" if mb == 4 else "余氣 (增刪 四時旺相章)")
        kt = kongTypes(s, e, mv, i, True)
        cb0 = bbr[i]
        ce0 = BR_EL[cb0]
        fanFuKe = mv and (cb0 == b or chong(cb0, b)) and ((ce0 + 2) % 5 == e or s["dayRelation"] == "克" or s["monthRelation"] == "克")
        zsHelp = s["dayRelation"] == "生" or s["dayRelation"] == "比和" or len(mvSheng) > 0
        line = {"line": i + 1, "position": POS[i], "yang": bits[i] == "1", "value": values[i], "valueName": VALUE_NAME[values[i]], "mark": MARK[values[i]], "moving": mv,
                "ganzhi": gzOf(nj["st"][i], b), "branch": BRANCHES[b], "element": EL[e], "liuqin": liuqinOf(P, e), "liushen": LS[(LS_START[ds] + i) % 6], "shi": shi == i + 1, "ying": ying == i + 1,
                "nayin": nayinOf(nj["st"][i], b), "state": s, "anDong": ad, "riPo": rp, "chongSan": mv and s["dayChong"] and o["chongsan"] == "yes",
                "kongTypes": kt, "kongEmpty": kongEmpty(s, mv, False, False, s["dayRelation"] == "生" or s["monthRelation"] == "生" or len(mvSheng) > 0, fanFuKe),
                "kongNote": kongNote(s, "line", mv, zsHelp, fanFuKe, False), "effects": eff, "changed": None}
        if mv:
            c = bbr[i]
            ce, cs = BR_EL[c], state(c)
            relation = "比和" if ce == e else "回頭生" if (ce + 1) % 5 == e else "回頭克" if (ce + 2) % 5 == e else "動生變" if (e + 1) % 5 == ce else "動克變"
            stg = STAGES[stage(e, c)]
            jt = None
            for k in range(4 if o["jintui"] == "sizheng" else 8):
                if JIN[k][0] == b and JIN[k][1] == c:
                    jt = "化進神"
                if JIN[k][1] == b and JIN[k][0] == c:
                    jt = "化退神"
            onDM, cOnDM = b == db or b == mb, c == db or c == mb
            cHelp = cs["dayRelation"] == "生" or cs["dayRelation"] == "比和" or cs["monthRelation"] == "生" or cs["monthRelation"] == "比和"
            sWx, cWx = wangXiang(s), wangXiang(cs)
            kind, timingNote = None, None
            if jt == "化進神":
                kind = "不進" if onDM and (cs["kong"] or cs["yuePo"]) else "不能進" if s["yuePo"] and cOnDM else "大進" if sWx and cHelp else None
                timingNote = ("one of them 空/破: 待填實之日" if cs["kong"] or cs["yuePo"] or s["kong"] or s["yuePo"] else "旺 化 旺: 乘勢而進" if sWx and cWx
                              else "休囚 化 休囚: 待時而進" if (not sWx) and (not cWx) else "one of them 休囚: 待旺相之日")
            elif jt == "化退神":
                kind = "不退" if onDM and (cs["kong"] or cs["yuePo"]) else "不及退" if s["dayChong"] else "實退" if (not sWx) and (not cWx) else None
                timingNote = ("one of them 空/破: 待填實之日而退" if cs["kong"] or cs["yuePo"] or s["kong"] or s["yuePo"] else "旺相 化 旺相: a near matter does not retreat (far matters later)" if sWx and cWx
                              else "休囚 化 休囚: 及時而退" if (not sWx) and (not cWx) else "one of them 旺: 待休囚之日而退")
            pairNote = "增刪 進神退神章 lists omit 戌↔丑 (正宗, 劉, 王 have it)" if jt and ((b == 10 and c == 1) or (b == 1 and c == 10)) else None
            hua = []
            if relation == "回頭生" or relation == "回頭克":
                hua.append(relation)
            if jt:
                hua.append(jt)
            if c == b:
                hua.append("伏吟")
            if chong(c, b):
                hua.append("反吟 (化沖)")
            if he(c, b):
                hua.append("化合")
            if cs["kong"]:
                hua.append("化空")
            if cs["yuePo"]:
                hua.append("化破")
            if stg == "長生":
                hua.append("化長生")
            if stg == "帝旺":
                hua.append("化旺")
            if stg == "墓":
                hua.append("化墓")
            if stg == "絕":
                hua.append("化絕")
            line["changed"] = {"ganzhi": gzOf(bnj["st"][i], c), "branch": BRANCHES[c], "element": EL[ce], "liuqin": liuqinOf(P, ce), "nayin": nayinOf(bnj["st"][i], c), "state": cs,
                               "kongTypes": kongTypes(cs, ce, False, i, False), "kongNote": kongNote(cs, "changed", False, False, False, False), "relation": relation, "stageOfMoving": stg, "jinTui": jt,
                               "jinTuiTiming": timingNote, "jinTuiKind": kind, "jinTuiKindSource": "易冒 (劉 p.57-58); rejected by 增刪 進神退神章" if kind else None, "jinTuiPairNote": pairNote,
                               "fuYin": c == b, "fanYin": chong(c, b), "huaHe": he(c, b), "hua": hua}
        lines.append(line)
    sources["najia"] = "劉 p.3-5; 王 p.10 納甲歌; 易谷 p.12-14"
    sources["palace"] = "八宮 and 世 by the flip rule (劉 p.10-11; 王 p.10-11 爻變法安世應尋宮訣; 易谷 p.9, 36); 應 = 世 + 3"
    sources["liuqin"] = "branch element against the palace element; the changed lines keep the 本卦's palace (劉 p.14; 王 p.11-12; 易谷 p.30, 41)"
    sources["liushen"] = "by the day stem from 初爻: 甲乙 青龍, 丙丁 朱雀, 戊 勾陳, 己 螣蛇, 庚辛 白虎, 壬癸 玄武 (劉 p.15; 王 p.12; 易谷 p.32)"
    sources["xunKong"] = "from the day pillar (劉 p.34-37; 王 p.24; 易谷 p.12, 40)"

    def hexObj(b6, bjl, own):
        up, lo = triIdx(b6[3:]), triIdx(b6[0:3])
        r = hexRow(up, lo)
        pl, ps = palaceOf(b6)
        sh = SHI_OF[ps]
        out = {"kw": r[0], "name": r[1], "longName": r[2], "upper": TRI[up], "lower": TRI[lo], "bits": b6, "palace": TRI[pl] + "宮", "palaceElement": EL[TRI_EL[pl]], "kind": KIND[ps],
               "shi": sh, "ying": (sh + 2) % 6 + 1}
        gs = ((0 if b6[sh - 1] == "1" else 6) + sh - 1) % 12
        if o["guashen"] == "month":
            inB = [i + 1 for i in range(6) if br[i] == gs]
            inC = [i + 1 for i in range(6) if moving[i] and bbr[i] == gs]
            out["guaShen"] = {"branch": BRANCHES[gs], "inBen": inB, "inChanged": inC, "onDay": gs == db, "onMonth": gs == mb, "kong": isKong(gs), "yuePo": chong(gs, mb)}
        else:
            out["guaShen"] = None
        out["liuChong"] = chong(bjl[0], bjl[3]) and chong(bjl[1], bjl[4]) and chong(bjl[2], bjl[5])
        out["liuHe"] = he(bjl[0], bjl[3]) and he(bjl[1], bjl[4]) and he(bjl[2], bjl[5])
        out["youGui"] = "游魂" if ps == 6 else "歸魂" if ps == 7 else None
        if own:
            out["shiShen"] = br[shi - 1] % 6 + 1
        return out
    benGua = hexObj(bits, br, True)
    present = [any(l["liuqin"] == q for l in lines) for q in LQ]
    benGua["missing"] = [q for k, q in enumerate(LQ) if not present[k]]
    bianGua = hexObj(bBits, bbr, False) if nMoving else None
    sources["guaShen"] = "月卦身: 世 yang -> count from 子 at 初爻, yin -> from 午, up to the 世 (劉 p.51-52; 易谷 p.34-35, also for the 變卦); 王 and 李 use none (D1); 增刪 rejects it (千金賦 「不驗者身位，宜刪」), 正宗 keeps it (09 安月卦身訣, 14 卦身喜忌訣); 世身 by 安身訣 (劉 p.52; 卜筮全書; rejected by 正宗 and 增刪)"
    # ---- 伏神
    pnj = najia(BITS[pal] + BITS[pal])
    fuShen = []
    fuPos = []
    if o["fushen"] == "all":
        fuPos = [i for i in range(6) if pnj["br"][i] != br[i]]
    else:
        for q in range(5):
            if not present[q]:
                for i in range(6):
                    if liuqinOf(P, BR_EL[pnj["br"][i]]) == LQ[q]:
                        fuPos.append(i)
    for i in fuPos:
        b = pnj["br"][i]
        e = BR_EL[b]
        q = LQ.index(liuqinOf(P, e))
        s, fb, fe = state(b), br[i], lineEl[i]
        fs = state(fb)
        fr = "比和" if fe == e else "飛生伏 (得長生)" if (fe + 1) % 5 == e else "伏生飛 (洩氣)" if (e + 1) % 5 == fe else "伏克飛 (出暴)" if (e + 2) % 5 == fe else "飛克伏 (傷身)"
        out, blk, nt = [], [], []
        mvS, mvC = movingActs(e, -1, "生"), movingChongs(fb, i)
        if s["dayRelation"] == "生":
            out.append("日生伏")
        if s["monthRelation"] == "生":
            out.append("月生伏")
        if s["monthGrade"] == "旺" or s["monthGrade"] == "相":
            out.append("伏旺相")
        if fr.startswith("飛生伏"):
            out.append("飛生伏")
        if mvS:
            out.append("動爻生伏 (L" + ",L".join(str(n) for n in mvS) + ")")
        if fs["dayChong"]:
            out.append("日沖飛")
        if fs["yuePo"]:
            out.append("月沖飛 (飛月破)")
        if mvC:
            out.append("動爻沖飛 (L" + ",L".join(str(n) for n in mvC) + ")")
        if fs["kong"]:
            out.append("飛空")
        if fs["monthGrade"] in ("休", "囚", "死"):
            out.append("飛休囚")
        if fs["dayStage"] == "墓" or fs["dayStage"] == "絕":
            out.append("飛" + fs["dayStage"])
        if s["monthGrade"] in ("休", "囚", "死"):
            blk.append("伏休囚")
        if s["dayChong"]:
            blk.append("日沖伏")
        if s["dayRelation"] == "克":
            blk.append("日克伏")
        if s["yuePo"]:
            blk.append("月破伏")
        if s["monthRelation"] == "克":
            blk.append("月克伏")
        if fr.startswith("飛克伏") and wangXiang(fs):
            blk.append("旺相飛克伏")
        if s["dayStage"] == "墓" or s["dayStage"] == "絕":
            blk.append("伏" + s["dayStage"] + "於日")
        if s["monthStage"] == "墓" or s["monthStage"] == "絕":
            blk.append("伏" + s["monthStage"] + "於月")
        if s["kong"]:
            blk.append("伏空")
        if fs["kong"]:
            nt.append("空下伏神易於引拔 (黃金策, 劉 p.43)")
        if fs["kong"] or fs["yuePo"]:
            nt.append("its 生旺墓絕 are not real: the 飛神 is 空/破 (劉 p.27)")
        keByFei = fr.startswith("飛克伏") or s["dayRelation"] == "克" or s["monthRelation"] == "克"
        fuShen.append({"line": i + 1, "liuqin": LQ[q], "missing": not present[q], "ganzhi": gzOf(pnj["st"][i], b), "branch": BRANCHES[b], "element": EL[e], "nayin": nayinOf(pnj["st"][i], b),
                       "feiShen": {"ganzhi": gzOf(nj["st"][i], fb), "branch": BRANCHES[fb], "liuqin": liuqinOf(P, fe), "moving": moving[i]}, "feiRelation": fr, "state": s,
                       "kongTypes": kongTypes(s, e, False, -1, True), "kongEmpty": kongEmpty(s, False, True, keByFei, s["dayRelation"] == "生" or s["monthRelation"] == "生" or len(mvS) > 0),
                       "kongNote": kongNote(s, "fu", False, s["dayRelation"] == "生" or s["dayRelation"] == "比和" or len(mvS) > 0, False, keByFei), "comesOut": out, "blocked": blk, "notes": nt})
    sources["fuShen"] = "comes out: 日/月 生, 伏 旺相, 飛 生 伏, 動 生 伏, 日/月/動 沖 飛, 飛 空/破/休囚/墓/絕 (劉 p.41-42); blocked: 伏 休囚, 日/月 沖克, 旺相 飛 克 伏, 伏 墓/絕 on 日/月, 伏 空/破 (劉 p.42); 飛伏 生克 (王 p.17; 易谷 p.11)"
    # ---- patterns
    pat = {}
    bc, bh = benGua["liuChong"], benGua["liuHe"]
    vc = bianGua["liuChong"] if bianGua else False
    vh = bianGua["liuHe"] if bianGua else False
    pat["liuChong"] = bc
    pat["liuHe"] = bh
    pat["transition"] = (None if not bianGua else "沖→沖" if bc and vc else "合→沖 (先合後散)" if bh and vc else "沖→合 (先散後合)" if bc and vh else "合→合" if bh and vh
                         else "變沖" if (not bc) and (not bh) and vc else "變合" if (not bc) and (not bh) and vh else None)
    pat["heChong"] = bh and (chong(br[shi - 1], db) or chong(br[ying - 1], db))

    def trig(lo3, test):
        n = ok = 0
        for i in (range(0, 3) if lo3 else range(3, 6)):
            if moving[i]:
                n += 1
                if test(i):
                    ok += 1
        return n > 0 and n == ok
    fanL = [i + 1 for i in range(6) if moving[i] and chong(bbr[i], br[i])]
    fuL = [i + 1 for i in range(6) if moving[i] and bbr[i] == br[i]]
    gfy = []
    for t in range(2):
        f, g = triIdx(bits[t * 3:t * 3 + 3]), triIdx(bBits[t * 3:t * 3 + 3])
        if f == g:
            continue
        ht, xt = HOUTIAN_OPP[f] == g, XIANTIAN_OPP[f] == g
        if ht or xt:
            gfy.append({"trigram": "inner" if t == 0 else "outer", "from": TRI[f], "to": TRI[g], "houtian": ht, "xiantian": xt})
    pat["fanYin"] = {"lines": fanL, "inner": trig(True, lambda i: chong(bbr[i], br[i])), "outer": trig(False, lambda i: chong(bbr[i], br[i])), "gua": gfy}
    pat["fuYin"] = {"lines": fuL, "inner": trig(True, lambda i: bbr[i] == br[i]), "outer": trig(False, lambda i: bbr[i] == br[i])}
    pat["youGui"] = {"ben": benGua["youGui"], "bian": bianGua["youGui"] if bianGua else None}
    ghKe, ghSheng = [], []
    for t in range(2):
        f, g = triIdx(bits[t * 3:t * 3 + 3]), triIdx(bBits[t * 3:t * 3 + 3])
        if f == g:
            continue
        it = {"trigram": "inner" if t == 0 else "outer", "from": TRI[f], "to": TRI[g]}
        if (TRI_EL[g] + 2) % 5 == TRI_EL[f]:
            ghKe.append(it)
        elif (TRI_EL[g] + 1) % 5 == TRI_EL[f]:
            ghSheng.append(it)
    pat["guaHuaKe"] = ghKe
    pat["guaHuaSheng"] = ghSheng
    actSrc = [[] for _ in range(12)]
    statSrc = [[] for _ in range(12)]
    lineAct = [False] * 12
    for i in range(6):
        if moving[i]:
            actSrc[br[i]].append("動L" + str(i + 1))
            actSrc[bbr[i]].append("變L" + str(i + 1))
            lineAct[br[i]] = True
            lineAct[bbr[i]] = True
        elif anDong[i]:
            actSrc[br[i]].append("暗動L" + str(i + 1))
            lineAct[br[i]] = True
        else:
            statSrc[br[i]].append("靜L" + str(i + 1))
    actSrc[db].append("日")
    actSrc[mb].append("月")
    sanhe = []
    for a, m, z, el in SANHE:
        fr = [a, m, z]
        nLine = sum(1 for b in fr if lineAct[b])
        nAct = sum(1 for b in fr if len(actSrc[b]) > 0)
        restDM = all(lineAct[b] or len(actSrc[b]) > 0 for b in fr)
        status, withStatic = None, False
        if nLine == 3 or (nLine == 2 and lineAct[m] and restDM):
            status = "成局"
        elif nLine == 2 and restDM:
            status = "劉: 成局 (two lines with the 日/月); 王: 不成 (the middle branch is not a line)"
        elif nLine >= 2 and all(len(actSrc[b]) > 0 or len(statSrc[b]) > 0 for b in fr):
            withStatic = True
            status = ("成局 with a static member: it acts on that line's day (增刪 六合章, 正宗 第04問, 劉); 王: 不成" if o["sanhe"] == "static"
                      else "不成: static lines cannot join (王, --sanhe moving); 增刪, 正宗 and 劉: 成局, acting on the static line's day")
        elif nAct == 2 and nLine >= 1 and len(actSrc[m]) > 0:
            status = "半合"
        if not status:
            continue
        mem, notes = [], []
        for b in fr:
            s = state(b)
            src = actSrc[b] + (statSrc[b] if withStatic else [])
            mem.append({"branch": BRANCHES[b], "sources": src})
            if src and (s["kong"] or s["yuePo"]) and not all(t == "日" or t == "月" for t in src):
                notes.append(BRANCHES[b] + " 空/破: 待填實")
            if src and s["dayStage"] == "墓" and not all(t == "日" or t == "月" for t in src):
                notes.append(BRANCHES[b] + " 入墓: 待沖開")
            if withStatic and len(actSrc[b]) == 0:
                notes.append(BRANCHES[b] + " static (" + ",".join(statSrc[b]) + "): 待" + BRANCHES[b] + "日 (虛一待用)")
        miss = [BRANCHES[b] for b in fr if len(actSrc[b]) == 0 and not (withStatic and len(statSrc[b]) > 0)]
        sanhe.append({"frame": BRANCHES[a] + BRANCHES[m] + BRANCHES[z], "element": EL[el], "status": status, "members": mem, "missing": miss, "notes": notes})
    earth = [4, 10, 1, 7]
    if all(len(actSrc[b]) > 0 for b in earth) and sum(1 for b in earth if lineAct[b]) >= 3:
        sanhe.append({"frame": "辰戌丑未", "element": "土", "status": "劉 only: 土局 (王 has no 土 局)", "members": [{"branch": BRANCHES[b], "sources": actSrc[b]} for b in earth], "missing": [], "notes": []})
    pat["sanHe"] = sanhe
    anySrc = [actSrc[b] + statSrc[b] for b in range(12)]
    xing = []
    for g, name in [[[2, 5, 8], "寅巳申 (恃勢之刑)"], [[1, 10, 7], "丑戌未 (無恩之刑)"], [[0, 3], "子卯 (無禮之刑)"]]:
        if all(len(anySrc[b]) > 0 for b in g) and any(len(actSrc[b]) > 0 for b in g):
            xing.append(name)
    for b in [4, 6, 9, 11]:
        n = sum(1 for i in range(6) if br[i] == b and (db == b or mb == b or (moving[i] and bbr[i] == b)))
        if n:
            xing.append(BRANCHES[b] + " 自刑")
    pat["sanXing"] = xing
    pat["sanXingNote"] = "secondary: counts only with a 休囚 用神 already 克 (增刪 三刑章, 正宗 第14問); 六害 never (正宗)" if xing else None
    nAn = sum(1 for v in anDong if v)
    pat["duFa"] = {"line": moving.index(True) + 1, "kind": "明動"} if nMoving == 1 else {"line": anDong.index(True) + 1, "kind": "暗動"} if nMoving == 0 and nAn == 1 else None
    pat["duJing"] = moving.index(False) + 1 if nMoving == 5 else None
    pat["jinJing"] = nMoving == 0 and nAn == 0
    pat["jinFa"] = nMoving == 6
    pat["jianYao"] = [{"line": i + 1, "liuqin": lines[i]["liuqin"], "moving": moving[i]} for i in range(min(shi, ying), max(shi, ying) - 1)]
    sources["patterns"] = "六沖/六合卦, 合→沖 … (劉 p.46-50; 王 p.30-32); 反吟 (劉 p.59-60); 卦反吟 houtian = 正宗 反吟卦定例 (= 劉 p.59), xiantian = 王 p.34 (增刪 反伏章's 乾→坤 example); 伏吟 (劉 p.61-62; 王 p.34); 卦化克 / 卦化生 (增刪 卦變生克墓絕章; 正宗 第02問); 游魂/歸魂 (劉 p.65; 王 p.35-36); 三合 (劉 p.44-45; 王 p.31; 增刪 六合章; 正宗 第04問); 三刑 (王 p.33; 增刪 三刑章; 正宗 第14問); 獨發/獨靜 (劉 p.62-63); 間爻 (劉 p.53)"
    def suiGui(n, who):
        if lines[n - 1]["liuqin"] != "官鬼":
            return None
        e, s = lineEl[n - 1], lines[n - 1]["state"]
        mu = (CS_START[e] + 8) % 12
        kinds = []
        if db == mu:
            kinds.append("日墓")
        if any(moving[i] and i != n - 1 and br[i] == mu for i in range(6)):
            kinds.append("動墓")
        if moving[n - 1] and bbr[n - 1] == mu:
            kinds.append("化墓")
        if not kinds:
            return None
        ke = s["dayRelation"] == "克" or s["monthRelation"] == "克" or len(movingActs(e, n - 1, "克")) > 0
        po = chong(mu, mb) or chong(mu, db) or len(movingChongs(mu, -1)) > 0
        no = []
        if wangXiang(s):
            no.append("it is 旺相")
        if not ke:
            no.append("nothing 克s it")
        if po:
            no.append("the 墓 " + BRANCHES[mu] + " is 破/沖")
        if not no:
            return "隨鬼入墓 (" + ", ".join(kinds) + " " + BRANCHES[mu] + "): " + who + " holds the 官鬼, is 休囚 and 克 (增刪 隨鬼入墓章: only then real; 劉 p.24-25; 王 p.25-27)"
        return (who + " holds the 官鬼 and enters its 墓 (" + ", ".join(kinds) + " " + BRANCHES[mu] + ") but " + ", ".join(no)
                + ": not 隨鬼入墓 (增刪 隨鬼入墓章 「旺相者非眞」, 「墓破如破網」; 劉 p.24-25 and 王 p.25-27 count it)")
    # ---- 用神
    yongShen = None
    timing = []

    def nextDays(b):
        if x["dayNum"] < 0:
            return None
        for d in range(12):
            if (x["dayIdx"] + d) % 12 == b:
                return {"date": ymdOf(x["dayNum"] + d), "ganzhi": gz(x["dayIdx"] + d), "inDays": d}
        return None

    def addT(rule, subject, bs, meaning):
        u = []
        for b in bs:
            if b not in u:
                u.append(b)
        timing.append({"rule": rule, "subject": subject, "branches": [BRANCHES[b] for b in u], "meaning": meaning,
                       "nextDays": None if x["dayNum"] < 0 else [{"branch": BRANCHES[b], **nextDays(b)} for b in u]})
    if ysIn["topic"] or ysIn["yongshen"]:
        target, topicRow, rule = "", None, ""
        if ysIn["yongshen"]:
            target, rule = ysIn["yongshen"], "--yongshen"
        else:
            topicRow = next(t for t in LY_TOPICS if t[0] == ysIn["topic"])
            target, rule = topicRow[1], topicRow[3]
            if o["yongshenRule"] == "li" and topicRow[2] == 1:
                target = "世"
                rule += "; 李 (chunks 12-14): 自占代占，尽可取世爻為用神 (--yongshen-rule li)"
        cand, ysEl, ysLq = [], -1, ""
        if target == "世" or target == "應":
            n = shi if target == "世" else ying
            cand, ysEl, ysLq = [n], lineEl[n - 1], lines[n - 1]["liuqin"]
        elif target == "克世":
            se = lineEl[shi - 1]
            cand = [i + 1 for i in range(6) if i != shi - 1 and (lineEl[i] + 2) % 5 == se]
            ysEl = (se + 3) % 5
            ysLq = liuqinOf(P, ysEl)
        else:
            ysLq = target
            ysEl = (P + LQ_OFF[LQ.index(target)]) % 5
            cand = [i + 1 for i in range(6) if lines[i]["liuqin"] == target]

        def ln(n):
            return lines[n - 1]

        def st(n):
            return lines[n - 1]["state"]

        def pick(school):
            if len(cand) == 1:
                return [cand[0], "the only one"]
            rest = list(cand)
            if school == "wang":
                crit = [["moving", lambda n: moving[n - 1]], ["in 旬空 or 月破", lambda n: st(n)["kong"] or st(n)["yuePo"]],
                        ["沖 or 合 by the 日/月", lambda n: st(n)["dayChong"] or st(n)["dayHe"] or st(n)["monthHe"] or st(n)["yuePo"]], ["on the 世 or 應", lambda n: n == shi or n == ying]]
            elif school == "liu":
                crit = [["holds the 世", lambda n: n == shi], ["moving", lambda n: moving[n - 1]], ["in 月破", lambda n: st(n)["yuePo"]], ["in 旬空", lambda n: st(n)["kong"]],
                        ["on the 日 or 月", lambda n: st(n)["onDay"] or st(n)["onMonth"]]]
            else:
                crit = [["in 旬空 or 月破 (增刪 兩現章: 捨其不空而用旬空，捨其不破而用月破)", lambda n: st(n)["kong"] or st(n)["yuePo"]], ["旺相 (古法)", lambda n: wangXiang(st(n))],
                        ["moving (古法)", lambda n: moving[n - 1]],
                        ["not 克 by the 日/月 or a moving line (古法: 捨其被傷)", lambda n: not (st(n)["dayRelation"] == "克" or st(n)["monthRelation"] == "克" or len(movingActs(lineEl[n - 1], n - 1, "克")) > 0)]]
            for label, f in crit:
                hit = [n for n in rest if f(n)]
                if len(hit) == 1:
                    return [hit[0], label]
                if len(hit) > 1:
                    rest = hit
            if school == "wang":
                def dist(n):
                    return min(abs(n - shi), abs(n - ying))
                best = min(dist(n) for n in rest)
                near = [n for n in rest if dist(n) == best]
                if len(near) == 1:
                    return [near[0], "nearer the 世/應"]
                return [near[0], "undecided (王: by 爻位 or 六神, or read both); the lower line is used"]
            if school == "zengshan":
                return [rest[0], "undecided (野鶴 reads both, or recasts: 多占之法); the lower line is used"]
            return [rest[0], "undecided (劉 leaves the choice open: 舍其有傷，取其無傷); the lower line is used"]
        SCHOOL = {"wang": "王 p.16", "liu": "正宗 第17問 (劉 p.63-65 adds 動)", "zengshan": "增刪 兩現章"}
        ysObj = {"topic": None if ysIn["yongshen"] else ysIn["topic"], "target": target, "liuqin": ysLq, "element": EL[ysEl], "rule": rule, "lines": cand}
        chosen, chosenFu, chosenChanged = None, None, None
        if cand:
            n, why = pick(o["liangxian"])
            chosen = n
            ysObj["chosen"] = n
            ysObj["reason"] = why
            others = []
            if len(cand) > 1:
                for sc in ["wang", "liu", "zengshan"]:
                    if sc != o["liangxian"]:
                        n2, why2 = pick(sc)
                        others.append({"school": SCHOOL[sc], "chosen": n2, "reason": why2})
            ysObj["otherSchool"] = others[0] if others else None
            ysObj["otherSchools"] = others
            ysObj["dayMonth"] = []
            ysObj["changedLines"] = []
            ysObj["fuShen"] = []
        else:
            ysObj["chosen"] = None
            ysObj["otherSchool"] = None
            ysObj["otherSchools"] = []
            dm = []
            if BR_EL[db] == ysEl:
                dm.append("日 " + BRANCHES[db])
            if BR_EL[mb] == ysEl:
                dm.append("月 " + BRANCHES[mb])
            ysObj["dayMonth"] = dm
            chl = [i + 1 for i in range(6) if moving[i] and liuqinOf(P, BR_EL[bbr[i]]) == ysLq]
            ysObj["changedLines"] = chl
            fl = [f["line"] for f in fuShen if f["liuqin"] == ysLq]
            ysObj["fuShen"] = fl
            if dm:
                ysObj["reason"] = "not in the hexagram: the 日/月 carries it, no 伏神 needed (增刪 月將章, 飛伏神章; 劉 p.39; D9)"
            elif chl:
                ysObj["reason"] = "not on the 本卦's lines: the changed line carries it, before the 伏神 (正宗 用神不上卦訣; 黃金策 via 增刪 飛伏神章; D9)"
                chosenChanged = chl[0]
            elif fl:
                ysObj["reason"] = "not in the hexagram: the 伏神 (劉 p.39; 王 p.17)"
                chosenFu = next(f for f in fuShen if f["liuqin"] == ysLq)
            else:
                ysObj["reason"] = "not in the hexagram and not in the 日/月"
        yuan, ji, chou = (ysEl + 4) % 5, (ysEl + 3) % 5, (ysEl + 2) % 5

        def elLines(e):
            return [i + 1 for i in range(6) if lineEl[i] == e]

        def role(e):
            return {"element": EL[e], "liuqin": liuqinOf(P, e), "lines": elLines(e), "moving": [n for n in elLines(e) if moving[n - 1]], "onDay": BR_EL[db] == e, "onMonth": BR_EL[mb] == e}
        ysObj["yuanShen"] = role(yuan)
        ysObj["jiShen"] = role(ji)
        ysObj["chouShen"] = role(chou)

        def anyMoving(e):
            return any(moving[n - 1] for n in elLines(e))
        tests = []
        for rl, e in [["原神", yuan], ["忌神", ji]]:
            for n in elLines(e):
                s, l = st(n), ln(n)
                c, mv = l["changed"], moving[n - 1]
                wk = weak(s)
                can, cannot = [], []
                dmBi = s["dayRelation"] == "比和" or s["monthRelation"] == "比和"
                dmSheng = s["dayRelation"] == "生" or s["monthRelation"] == "生"
                keBy = len(movingActs(e, n - 1, "克")) > 0 or s["dayRelation"] == "克" or s["monthRelation"] == "克"
                jue = s["dayStage"] == "絕" or s["monthStage"] == "絕" or (c is not None and c["stageOfMoving"] == "絕")
                mu = s["dayStage"] == "墓" or s["monthStage"] == "墓" or (c is not None and c["stageOfMoving"] == "墓")
                if rl == "原神":
                    if dmBi:
                        can.append("日/月 比扶")
                    if c is not None and (c["relation"] == "回頭生" or c["jinTui"] == "化進神"):
                        can.append("化回頭生" if c["relation"] == "回頭生" else "化進")
                    if dmSheng or s["dayStage"] == "長生" or s["monthStage"] == "長生":
                        can.append("日/月 生 or 長生")
                    if mv and anyMoving(ji):
                        can.append("原 and 忌 both moving (連續相生)")
                    if s["monthHe"]:
                        can.append("月合 (合旺)")
                    if s["kong"] and not wk:
                        can.append("空 but 旺")
                    if wk and not mv:
                        cannot.append("休囚 static")
                    if wk and mv and keBy:
                        cannot.append("休囚 moving but 克")
                    if wk and c is not None and c["jinTui"] == "化退神":
                        cannot.append("休囚 化退")
                    if wk and jue:
                        cannot.append("休囚 絕/化絕")
                    if wk and mu:
                        cannot.append("休囚 入墓")
                    if (not mv) and (s["yuePo"] or l["riPo"]):
                        cannot.append("月破/日破 and static")
                    if wk and ((s["dayHe"] and mv) or (c is not None and c["huaHe"])):
                        cannot.append("休囚 化合/合住")
                else:
                    if dmBi or dmSheng:
                        can.append("日/月 生扶 or 比扶")
                    if c is not None and c["jinTui"] == "化進神":
                        can.append("化進")
                    if c is not None and c["relation"] == "回頭生":
                        can.append("化回頭生")
                    if mv and anyMoving(chou):
                        can.append("忌 and 仇 both moving")
                    if s["dayStage"] == "長生" or s["monthStage"] == "長生":
                        can.append("長生 on the 日/月")
                    if wk and not mv:
                        cannot.append("休囚 static")
                    if s["dayRelation"] == "克" and s["monthRelation"] == "克":
                        cannot.append("克 by both 日 and 月")
                    if wk and (s["kong"] or s["yuePo"]):
                        cannot.append("休囚 + 空/破")
                    if wk and c is not None and c["jinTui"] == "化退神":
                        cannot.append("休囚 化退")
                    if wk and jue:
                        cannot.append("休囚 絕/化絕")
                    if wk and mu:
                        cannot.append("休囚 墓")
                    if mv and anyMoving(yuan):
                        cannot.append("忌 and 原 both moving (忌 生 原 生 用)")
                tests.append({"role": rl, "line": n, "moving": mv, "can": can, "cannot": cannot})
        ysObj["tests"] = tests
        notes = []
        if chosen is not None and weak(st(chosen)) and (st(chosen)["kong"] or st(chosen)["yuePo"]) and not moving[chosen - 1]:
            notes.append("rootless 用神 (休囚 + 空/破): the 原神 cannot help it (王 p.19)")
        if chosen is not None and st(chosen)["kong"] and anyMoving(ji):
            notes.append("避空: the 用神 is 空 while the 忌神 moves — 正宗 原忌仇神論: it escapes; 增刪 千金賦: hit when it leaves 空 (except a new illness), the default reading")
        if chosen is not None and chosen != shi:
            sg = suiGui(chosen, "the 用神 L" + str(chosen))
            if sg:
                notes.append(sg)
        if topicRow:
            al = []
            for t in topicRow[4]:
                ls = [i + 1 for i in range(6) if (i + 1 == shi if t == "世" else i + 1 == ying if t == "應" else lines[i]["liuqin"] == t)]
                al.append({"read": t, "lines": ls})
            ysObj["alsoRead"] = al
            if ysIn["topic"] == "lost-item":
                notes.append("lost things and missing people: 用神 化退 = comes back (吉), 化進 = goes farther (王 p.19; D19)")
            if ysIn["topic"] == "money" and (bc or vc):
                notes.append("六沖 in a wealth question: the old books say 無財, 劉 only 不順 (D15)")
            if ysIn["topic"] == "lawsuit":
                notes.append("lawsuits like 六沖 (it dissolves them); 官局 = the suit never ends (劉 p.45-48)")
        else:
            ysObj["alsoRead"] = []
        ysObj["notes"] = notes
        yongShen = ysObj
        if chosen is not None:
            n = chosen
            l, s, b = ln(n), st(n), br[n - 1]
            c = l["changed"]
            sub = f"用神 L{n} {l['liuqin']}{l['branch']}"
            if not moving[n - 1]:
                addT("王 1", sub, [b, chongOf(b)], "a static 用神: its own branch, or the branch that 沖 it")
            else:
                addT("王 2", sub, [b, heOf(b)], "a moving 用神: its own branch, or the branch that 合 it")
            if weak(s) or s["dayStage"] == "絕":
                yb2 = [CS_START[lineEl[n - 1]]] + [br[m - 1] for m in elLines(yuan)]
                addT("王 6 (吉)", sub, yb2, "a weak / 絕 用神, good outcome: its 長生 or the 原神's branch")
                addT("王 6 (凶)", sub, [(CS_START[lineEl[n - 1]] + 8) % 12, chongOf(b)], "a weak / 絕 用神, bad outcome: its 墓, or a 沖")
            if s["dayStage"] == "墓":
                addT("王 7", sub, [chongOf(db), chongOf(b)], "the 用神 入墓 (in the day): the day that 沖 the 墓, or that 沖 the 用神")
            if c is not None and c["stageOfMoving"] == "墓":
                addT("王 7", sub, [chongOf(bbr[n - 1]), chongOf(b)], "the 用神 化墓: the day that 沖 the 墓, or that 沖 the 用神")
            partners = []
            if s["dayHe"]:
                partners.append(db)
            if s["monthHe"]:
                partners.append(mb)
            if c is not None and c["huaHe"]:
                partners.append(bbr[n - 1])
            if partners:
                addT("王 8", sub, [chongOf(b)] + [chongOf(p) for p in partners], "the 用神 合: the 沖 of the 用神 or of its partner")
            if s["yuePo"]:
                addT("王 10", sub, [heOf(b), b, (mb + 1) % 12], "the 用神 月破: its 合 (合破), its own branch (實破), or the next month")
            if s["kong"]:
                addT("王 11", sub, [b, chongOf(b)], "the 用神 空: its own branch (出空/填實) or its 沖 (沖空)")
            if c is not None and c["jinTui"] == "化進神":
                addT("王 13", sub, [bbr[n - 1], heOf(bbr[n - 1])], "化進: the 進神's branch or its 合")
            if c is not None and c["jinTui"] == "化退神":
                addT("王 14", sub, [bbr[n - 1], chongOf(bbr[n - 1]), heOf(b)], "化退: the 退神's branch, its 沖, or the 合 of the moving line")
            if c is not None and (c["state"]["kong"] or c["state"]["yuePo"]):
                addT("王 19", sub, [bbr[n - 1]], "the 用神 化空/化破: the changed line's branch")
        elif chosenChanged is not None:
            n = chosenChanged
            cb = bbr[n - 1]
            addT("變出用神", f"用神 變 L{n} {liuqinOf(P, BR_EL[cb])}{BRANCHES[cb]}", [cb], "the 用神 on a changed line: its branch (增刪 飛伏神章 觀→萃 「亥月卽見子」)")
        elif chosenFu:
            fl, fb = chosenFu["line"], BRANCHES.index(chosenFu["branch"])
            addT("王 15", f"用神 伏 L{fl} {chosenFu['liuqin']}{chosenFu['branch']}", [fb, chongOf(fb), chongOf(br[fl - 1])], "a hidden 用神: its own branch, its 沖, or the 沖 of the 飛神")
        for n in elLines(yuan):
            if moving[n - 1]:
                s, b = st(n), br[n - 1]
                sub = f"原神 L{n} {lines[n - 1]['liuqin']}{lines[n - 1]['branch']}"
                addT("王 4", sub, [b, heOf(b)], "a moving 原神: its branch or its 合")
                if s["kong"]:
                    addT("王 4", sub, [b, chongOf(b)], "the 原神 空: 填實 (its branch) or 沖空")
                if s["yuePo"]:
                    addT("王 4", sub, [b, heOf(b)], "the 原神 月破: 實破 (its branch) or 合破")
        for n in elLines(ji):
            if moving[n - 1]:
                b = br[n - 1]
                addT("王 5", f"忌神 L{n} {lines[n - 1]['liuqin']}{lines[n - 1]['branch']}", [b, heOf(b)], "a moving 忌神: its branch or its 合")
        if moving[shi - 1] and lineEl[shi - 1] == ji and lines[shi - 1]["changed"]["liuqin"] == ysLq:
            addT("王 18", f"世 L{shi} 忌神 化出 {ysLq}", [bbr[shi - 1]], "the 忌神 持世 moves and 化出 the 用神's 六親: the changed branch")
    if pat["duFa"]:
        n = pat["duFa"]["line"]
        b = br[n - 1]
        addT("王 16", f"獨發 L{n} {lines[n - 1]['liuqin']}{lines[n - 1]['branch']}", [b, heOf(b)], "獨發: the moving line's branch or its 合")
    if pat["duJing"]:
        n = pat["duJing"]
        addT("王 17", f"獨靜 L{n} {lines[n - 1]['liuqin']}{lines[n - 1]['branch']}", [br[n - 1]], "獨靜: the static line's branch")
    sources["yongShen"] = ("用神 by topic (劉 p.16-18; 王 p.13, 15-16; 易谷 p.39-40); 兩現 (王 p.16 default; 劉 p.63-65: 持世, then 動, 月破, 旬空, 日/月 — his own cases take the 空 over the 月建 (小畜) and the moving 月破 over the 日建 (豫), so his order of mention is not a priority); "
                           "增刪 兩現章: the 空 one and the 破 one (zengshan); 不上卦: 日/月 first (增刪 月將章, 飛伏神章; 劉 p.39), then a changed line (正宗 用神不上卦訣; 黃金策), then 伏神; 原/忌/仇 and 王's tests (劉 p.18-19; 王 p.19-22); 李 (chunks 12-14) takes the 世 for every person")
    sources["timing"] = "王 p.39-46 (19 rules; near matters by 日/時, far by 年/月); 劉 p.32, 42-43, 74; candidates only"
    # ---- 周易 texts
    rb = hexRow(triIdx(bits[3:]), triIdx(bits[0:3]))
    zy = {"movingCount": nMoving}
    zy["read"] = ("the 本卦's 卦辭" if nMoving == 0 else "the moving line's 爻辭" if nMoving == 1 else "the 本卦 main, the 變卦 as reference" if nMoving == 2
                  else "the 本卦 and the 變卦 together" if nMoving == 3 else "the 變卦 main, the 本卦 as reference" if nMoving < 6 else "the 變卦's 卦辭")
    zy["rule"] = "高島易斷 editors' table (PDF 8-9): 0 本卦, 1 that 爻, 2 本 main, 3 both, 4-5 變 main, 6 變卦; 朱熹《易學啟蒙》 differs (not in the library)"
    zy["ben"] = {"kw": rb[0], "longName": rb[2], "text": rb[5]}
    if nMoving:
        rv = hexRow(triIdx(bBits[3:]), triIdx(bBits[0:3]))
        zy["bian"] = {"kw": rv[0], "longName": rv[2], "text": rv[5]}
    else:
        zy["bian"] = None
    yl = []
    for i in range(6):
        if moving[i]:
            t = rb[6][i]
            yl.append({"line": i + 1, "label": t[:t.index("：")], "text": t})
    zy["lines"] = yl
    notes = ["日 and 月 are shown separately (D3): equal force in 增刪 日辰章 (「與月建同功」), 正宗 第01問 (月克日生 「匹也」) and 王 p.22-23 (月 = 提綱); 劉 p.27 weighs the 日辰 above the 月建, 易谷 p.27 lets the month decide and the day modify"]
    notes.append("grades: both classics count only 旺 / 相 against 休囚 (增刪 四時旺相章, 正宗 旺相休囚論; state.classicGrade); 休 / 囚 / 死 are 劉's and 易谷's split")
    if BR_EL[mb] == 2:
        notes.append("a 辰戌丑未 month: 土 旺, 金 相, 火 休, 木 囚, 水 死 completes 劉's rule (p.29-30); 余氣: 未月 火, 丑月 水 (增刪 四時旺相章), 辰月 木 (劉; the 增刪 line is doubtful)")
    sg = suiGui(shi, "the 世")
    if sg:
        notes.append(sg)
    if benGua["missing"]:
        notes.append("missing 六親: " + ", ".join(benGua["missing"]) + " (伏神 below; the 日/月 first when it carries the 六親, then a changed line: 增刪, 正宗, 劉 p.39)")
    if o["guashen"] == "month":
        notes.append("卦身 (月卦身) is secondary: 正宗 (09 安月卦身訣, 14 卦身喜忌訣), 劉 and 易谷 keep it; 增刪 rejects it (千金賦 「不驗者身位，宜刪」; --guashen none)")
    notes.append("no automatic recast: a second cast on the same matter is a separate chart (劉 p.157-158; 正宗 卦有驗不驗論: no recast; 增刪 recasts when 空 or a missing 用神 leaves it unclear, 多占之法; 李 freely; D16)")
    sources["strength"] = ("旺相休囚死 by the 月建 (劉 p.29-30; 易谷 p.26-27); classicGrade 旺 | 相 | 休囚 and 余氣 (增刪 四時旺相章; 正宗 旺相休囚論); 月破, 日破, 暗動, 合起/絆住, 沖空 (劉 p.31-34; 王 p.22-24, 29); "
                           "十二長生 with 水土同宮 (劉 p.23-28; 王 p.25-27; 易谷 p.51-52); "
                           "覺子's cautions in 增刪 生旺墓絕章 (劉 p.26-27 adds: a stage in 旬空 is not real): 長生 counts only for a 旺相 or helped line, a 墓 opened by its 沖 counts as 生; 隨鬼入墓 only for the 三墓 and a 休囚, 克 line (增刪 隨鬼入墓章)")
    sources["kong"] = ("旬空 qualifiers 建空 動空 沖空 旺相空 (真旺相空/克空/半空) 破空 絕空 真空 援空 安空 傷空 (劉 p.37-39); D6 kongEmpty: zengshan = 增刪 「旬內畢竟為空」 except 動空/沖空 (default), "
                       "old = 月建/旺相 → 不空, wang = 正宗 旬空論 (= 王 p.25) 「破而又衰，無氣不動，伏而被克」; kongNote (zengshan): 增刪 旬空章 — 旺 / 動 / 日建動爻生扶 / 化空 / 伏而旺相 = 空 now, acts on 出空; 月破, 真空, 反伏 + 克, static 休囚 = 到底空")
    sources["changes"] = ("回頭生/克, 化進/退 (劉 p.54-58; 王 p.18-19; 正宗 變出進退神論: eight pairs; 增刪 進神退神章 lists seven, no 戌↔丑; D12 or 四正 only, 易谷 p.19-20); "
                          "jinTuiTiming = 增刪's four 進 / four 退 (進神退神章; 劉 p.56; 王 p.19), the primary reading; jinTuiKind = 易冒's 大進/不進/不能進, 實退/不退/不及退 (劉 p.57-58), which 增刪 進神退神章 rejects with twelve casts; "
                          "化長生/旺/墓/絕 (劉 p.24)")
    return {"benGua": benGua, "bianGua": bianGua, "lines": lines, "fuShen": fuShen, "patterns": pat, "yongShen": yongShen, "timing": timing, "zhouyi": zy, "notes": notes,
            "sources": sources, "xunKong": BRANCHES[k1] + BRANCHES[k2], "xun": "甲" + BRANCHES[xs] + "旬"}


# ------------------------------------------------------------------ the command
LY_FLAGS = ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi", "month-branch", "day-pillar", "year-pillar", "hour",
            "lines", "coins", "yarrow", "seed", "hexagram", "moving", "numbers", "time-cast", "topic", "yongshen",
            "guashen", "fushen", "ripo", "chongsan", "kong-rule", "liangxian", "yongshen-rule", "jintui", "sanhe", "text"]
LY_CASTS = ["lines", "coins", "yarrow", "hexagram", "numbers", "time-cast"]
_MOMENT_KEYS = ["date", "time", "tz", "utc", "jd", "lon", "time-mode", "true-solar", "late-zi"]


def _val(a, k):
    if k not in a:
        return None
    v = a[k]
    if v is True or v == "":
        raise ValueError(f"--{k} needs a value")
    return str(v)


def _noVal(a, k):
    if k not in a:
        return False
    if a[k] is not True:
        raise ValueError(f"--{k} takes no value")
    return True


def _opt(a, k, vals):
    v = "" if a.get(k) is True else vals[0] if k not in a else str(a[k])
    if v not in vals:
        raise ValueError(f"--{k} {'|'.join(vals)}")
    return v


def _branchArg(s):
    t = s
    if t.endswith("月") or t.endswith("時") or t.endswith("日"):
        t = t[:-1]
    if len(t) == 2 and t[0] in STEMS:
        t = t[1:]
    return BRANCHES.index(t) if t in BRANCHES else -1


def _pillarArg(s):
    t = s
    if t.endswith("日") or t.endswith("年"):
        t = t[:-1]
    if len(t) != 2:
        return -1
    if t[0] not in STEMS or t[1] not in BRANCHES:
        return -1
    return gzIndex(STEMS.index(t[0]), BRANCHES.index(t[1]))


def _ints(s):
    p = s.split(",")
    if any(not re.fullmatch(r"[0-9]{1,7}", x) for x in p):
        return None
    n = [int(x) for x in p]
    return None if any(v < 1 or v > 1000000 for v in n) else n


def liuyaoCmd(a, h):
    given = [k for k in LY_CASTS if k in a]
    if len(given) != 1:
        raise ValueError("give one cast: --lines 789678 | --coins [--seed N] | --yarrow [--seed N] | --hexagram <name|number> [--moving 1,4] | --numbers A,B[,C] | --time-cast")
    method = given[0]
    if "moving" in a and method != "hexagram":
        raise ValueError("--moving goes with --hexagram")
    if "seed" in a and method != "coins" and method != "yarrow":
        raise ValueError("--seed goes with --coins or --yarrow")
    o = {"guashen": _opt(a, "guashen", ["month", "none"]), "fushen": _opt(a, "fushen", ["missing", "all"]), "ripo": _opt(a, "ripo", ["on", "off"]), "chongsan": _opt(a, "chongsan", ["no", "yes"]),
         "kongRule": _opt(a, "kong-rule", ["zengshan", "old", "wang"]), "liangxian": _opt(a, "liangxian", ["wang", "liu", "zengshan"]), "yongshenRule": _opt(a, "yongshen-rule", ["liuqin", "li"]),
         "jintui": _opt(a, "jintui", ["eight", "sizheng"]), "sanhe": _opt(a, "sanhe", ["static", "moving"])}
    text = _noVal(a, "text")
    tS, yS = _val(a, "topic"), _val(a, "yongshen")
    if tS is not None and yS is not None:
        raise ValueError("give either --topic or --yongshen")
    if tS is not None and not any(t[0] == tS for t in LY_TOPICS):
        raise ValueError("--topic " + "|".join(t[0] for t in LY_TOPICS))
    ys = ""
    if yS is not None:
        ys = yS
        for k, v in YS_ALIAS:
            if yS == k:
                ys = v
        if ys not in LQ and ys != "世" and ys != "應":
            raise ValueError("--yongshen 父母|兄弟|子孫|妻財|官鬼|世|應 (or 父 兄 子 財 官)")
    if "yongshen-rule" in a and tS is None:
        raise ValueError("--yongshen-rule goes with --topic")
    mS, dS, yP, hS = _val(a, "month-branch"), _val(a, "day-pillar"), _val(a, "year-pillar"), _val(a, "hour")
    pillarsGiven = mS is not None or dS is not None
    if pillarsGiven and (mS is None or dS is None):
        raise ValueError("--month-branch and --day-pillar go together (the 月建 and the 日辰)")
    if yP is not None and not pillarsGiven:
        raise ValueError("--year-pillar goes with --month-branch/--day-pillar")
    if pillarsGiven and any(k in a for k in _MOMENT_KEYS):
        raise ValueError("give either the moment (--date/--time/--tz) or the pillars (--month-branch/--day-pillar)")
    if hS is not None and not pillarsGiven:
        raise ValueError("--hour goes with --month-branch/--day-pillar (with a moment the hour is the moment's)")
    mb, dayIdx, yearIdx, hourB, dayNum = -1, -1, -1, -1, -1
    localDay, hours = 0, 0.0
    momentEcho = None
    if pillarsGiven:
        mb = _branchArg(mS)
        if mb < 0:
            raise ValueError("--month-branch 子|丑|…|亥 (the 月建; a month pillar such as 甲申 is read by its branch)")
        dayIdx = _pillarArg(dS)
        if dayIdx < 0:
            raise ValueError("--day-pillar 甲子|…|癸亥 (a valid 干支 day)")
        if yP is not None:
            yearIdx = _pillarArg(yP)
            if yearIdx < 0:
                raise ValueError("--year-pillar 甲子|…|癸亥 (a valid 干支 year)")
        if hS is not None:
            hourB = _branchArg(hS)
            if hourB < 0:
                raise ValueError("--hour 子|丑|…|亥 (the 時辰)")
        if method == "time-cast":
            raise ValueError("--time-cast needs a moment (--date/--time/--tz or now), not given pillars")
        calendar = {"source": "given pillars", "pillars": {"year": None if yearIdx < 0 else gz(yearIdx), "month": None, "day": gz(dayIdx), "hour": None if hourB < 0 else BRANCHES[hourB]},
                    "dayPillarDate": None}
    else:
        t = h["moment"](a)
        localDay, hours = t["localDay"], t["hours"]
        lateZi = "late-zi" in a
        p = h["pillars"](t["jdUt"], localDay, hours, lateZi)
        mb, dayIdx, yearIdx, hourB = p["monthIdx"] % 12, p["dayIdx"], p["yearIdx"], p["hourIdx"] % 12
        dayNum = localDay + (1 if hours >= 23 and not lateZi else 0)
        momentEcho = h["inputEcho"](t)
        calendar = {"source": "moment", "pillars": {"year": p["year"], "month": p["month"], "day": p["day"], "hour": p["hour"]}, "dayPillarDate": ymdOf(dayNum)}
    calendar["monthBranch"] = BRANCHES[mb]
    calendar["monthElement"] = EL[BR_EL[mb]]
    calendar["dayPillar"] = gz(dayIdx)
    calendar["dayElement"] = EL[BR_EL[dayIdx % 12]]
    calendar["dayRule"] = "given" if pillarsGiven else "晚子時 (--late-zi): 23:00-24:00 keeps the day" if "late-zi" in a else "子初換日: the day changes at 23:00 (the 八字 setting; the books are silent, D18)"
    calendar["monthRule"] = "月建 by the 節 (王 p.22: 「一交節令後就成了下一個月，一分鐘也不能含糊」)"
    values = []
    cast = {"method": method}
    if method == "lines":
        s = _val(a, "lines")
        if not re.fullmatch(r"[6789]{6}", s):
            raise ValueError("--lines: six digits 6|7|8|9 (老陰 少陽 少陰 老陽), bottom line first, e.g. 789678")
        values = [int(ch) for ch in s]
        cast["rule"] = "line values as given, bottom line first (6 老陰 moving, 7 少陽, 8 少陰, 9 老陽 moving)"
        cast["source"] = "劉 p.20-21; 王 p.9-10"
    elif method == "coins" or method == "yarrow":
        _noVal(a, method)
        if "seed" in a:
            s = _val(a, "seed")
            if not re.fullmatch(r"[0-9]{1,10}", s) or int(s) > 4294967295:
                raise ValueError("--seed: a whole number 0-4294967295")
            seed = int(s)
        else:
            seed = h["now"]() % 4294967296
        cast["seed"] = seed
        if method == "coins":
            c = castCoins(seed)
            values = c["values"]
            cast["throws"] = c["throws"]
            cast["rule"] = "three coins thrown six times, first throw = 初爻; count the plain sides (背): 0 → 6 老陰, 1 → 7 少陽, 2 → 8 少陰, 3 → 9 老陽 (P 1/8, 3/8, 3/8, 1/8)"
            cast["source"] = "劉 p.20; 王 p.9; 易谷 p.38"
        else:
            c = castYarrow(seed)
            values = c["values"]
            cast["changes"] = c["changes"]
            cast["rule"] = "大衍 49 stalks, three changes per line (removed 5|9, then 4|8 twice; the rest ÷ 4 = 6|7|8|9), 18 changes, simulating the split (P about 1/16, 5/16, 7/16, 3/16)"
            cast["source"] = "高島 PDF 8"
        cast["note"] = "the engine's own pseudo-random draw (xorshift32 from the seed): repeat it with --seed " + str(seed)
    elif method == "hexagram":
        q = _val(a, "hexagram")
        hx = hexByQuery(q)
        if not hx:
            raise ValueError("--hexagram: a King Wen number 1-64, a name (革) or a long name (澤火革)")
        mv = []
        if "moving" in a:
            s = _val(a, "moving")
            if not re.fullmatch(r"[1-6](,[1-6])*", s):
                raise ValueError("--moving: line numbers 1-6, comma-separated, bottom line = 1 (e.g. 1,4)")
            mv = [int(ch) for ch in s.split(",")]
            if len(set(mv)) != len(mv):
                raise ValueError("--moving: each line once")
        values = valuesOf(hx[0], hx[1], mv)
        cast["rule"] = "a given hexagram and its moving lines"
        cast["source"] = "—"
    elif method == "numbers":
        n = _ints(_val(a, "numbers"))
        if n is None or len(n) < 2 or len(n) > 3:
            raise ValueError("--numbers A,B[,C]: two or three whole numbers 1-1000000")
        if len(n) == 3:
            up, lo, lnn = triOf(n[0]), triOf(n[1]), lineOf(n[0] + n[1] + n[2])
            cast["rule"] = "李鵬's number cast: upper = A, lower = B (先天 numbers, mod 8, 0 = 坤), moving line = A+B+C mod 6 (0 = 6)"
            cast["source"] = "李 chunk 6 (3, 8, 6 → 晉, line 5)"
            cast["terms"] = {"upper": n[0], "lower": n[1], "line": n[0] + n[1] + n[2]}
        else:
            if hourB < 0:
                raise ValueError("--numbers A,B needs the 時辰: a moment, or --hour with given pillars")
            up, lo, lnn = triOf(n[0]), triOf(n[1]), lineOf(n[0] + n[1] + hourB + 1)
            cast["rule"] = "two numbers as 梅花's two counts: upper = A, lower = B, moving line = A+B+H mod 6 (H = the 時辰 number, 子 = 1)"
            cast["source"] = "梅花易數 卷一〈鄰夜扣門借物占〉 (two counts); 李 chunk 6 「梅起爻斷」"
            cast["terms"] = {"upper": n[0], "lower": n[1], "line": n[0] + n[1] + hourB + 1, "hour": BRANCHES[hourB]}
        values = valuesOf(up, lo, [lnn])
    else:
        _noVal(a, "time-cast")
        D = localDay
        hb = math.floor((hours + 1) / 2) % 12
        l = lunarFromDay(D)
        yi = (l["year"] - 4) % 60
        Y, M, Dd, H = yi % 12 + 1, l["month"], l["day"], hb + 1
        values = valuesOf(triOf(Y + M + Dd), triOf(Y + M + Dd + H), [lineOf(Y + M + Dd + H)])
        cast["rule"] = ("梅花 年月日時起卦: upper = Y+M+D, lower = Y+M+D+H, moving line = Y+M+D+H (Y = the lunar year's branch number, M and D lunar, H = the 時辰 number; "
                        "a leap month counts as its own number; 23:00-24:00 = 子 with the civil date's lunar day, as cn meihua's defaults)")
        cast["source"] = "梅花易數 卷一〈年月日時起例〉 (cn meihua's time cast); 李 chunk 6 「梅起爻斷」"
        cast["terms"] = {"Y": Y, "M": M, "D": Dd, "H": H, "lunar": ("閏" if l["leap"] else "") + str(l["month"]) + "月" + str(l["day"]) + "日", "yearGanzhi": gz(yi)}
    cast["values"] = values
    cast["lines"] = " ".join(VALUE_NAME[v] for v in values)
    r = liuyaoChart(values, {"mb": mb, "dayIdx": dayIdx, "yearIdx": yearIdx, "dayNum": dayNum}, o, {"topic": tS or "", "yongshen": ys})
    echo = {k: a[k] for k in LY_FLAGS if k in a and k not in _MOMENT_KEYS and k != "text"}
    inp = {"method": method, "given": echo, "options": {"guashen": o["guashen"], "fushen": o["fushen"], "ripo": o["ripo"], "chongsan": o["chongsan"], "kongRule": o["kongRule"],
                                                         "liangxian": o["liangxian"], "yongshenRule": o["yongshenRule"], "jintui": o["jintui"], "sanhe": o["sanhe"]}}
    if momentEcho:
        inp["moment"] = momentEcho
    calendar["xunKong"] = r.pop("xunKong")
    calendar["xun"] = r.pop("xun")
    out = {"input": inp, "calendar": calendar, "cast": cast, **r}
    return liuyaoText(out) if text else out


# ------------------------------------------------------------------ text form
def _j(arr):
    return ",".join(str(n) for n in arr)


def liuyaoText(d):
    L = []
    c, b, v = d["calendar"], d["benGua"], d["bianGua"]
    p = c["pillars"]
    L.append(f"六爻 {b['longName']}{' 之 ' + v['longName'] if v else ' (靜卦)'}")
    L.append(f"{c['dayPillarDate'] + '  ' if c['dayPillarDate'] else ''}{p['year'] + '年 ' if p['year'] else ''}{p['month'] + '月' if p['month'] else c['monthBranch'] + '月'} {c['dayPillar']}日"
             f"{' ' + p['hour'] + '時' if p['hour'] else ''}  月建 {c['monthBranch']}{c['monthElement']}  日辰 {c['dayPillar']}{c['dayElement']}  旬空 {c['xunKong']}")

    def hexLine(h, label):
        gs = h["guaShen"]
        return (f"{label} {h['longName']} {h['palace']}{h['kind']} ({h['palaceElement']}) 世{h['shi']} 應{h['ying']}{' 卦身' + gs['branch'] if gs else ''}"
                f"{' 六沖' if h['liuChong'] else ''}{' 六合' if h['liuHe'] else ''}{' ' + h['youGui'] if h['youGui'] else ''}")
    L.append(hexLine(b, "本卦") + f"  世身 L{b['shiShen']} (卜筮全書; rejected by 正宗, 增刪)")
    if v:
        L.append(hexLine(v, "變卦"))
    L.append(f"起卦 {d['input']['method']}: {d['cast']['lines']}")
    L.append("")
    for i in range(5, -1, -1):
        l = d["lines"][i]
        fu = " ".join(f"伏{f['liuqin']}{f['branch']}{f['element']}" for f in d["fuShen"] if f["line"] == i + 1)
        s = f"{l['position']} {l['liushen']} {l['liuqin']}{l['ganzhi']}{l['element']} {l['mark']} {'世' if l['shi'] else '應' if l['ying'] else '　'}"
        if l["changed"]:
            s += f" → {l['changed']['liuqin']}{l['changed']['ganzhi']}{l['changed']['element']}"
        if fu:
            s += f"  [{fu}]"
        L.append(s)
    L.append("")
    L.append("各爻 (月 grade / 日 relation / 日 stage; effects):")
    for i in range(5, -1, -1):
        l = d["lines"][i]
        s = l["state"]
        t = f"  L{l['line']} {l['liuqin']}{l['branch']}: 月{s['monthGrade']} 日{s['dayRelation']} {s['dayStage']}"
        if l["effects"]:
            t += "; " + ", ".join(l["effects"])
        if l["kongTypes"]:
            t += "; " + " ".join(l["kongTypes"])
        if l["changed"]:
            ch = l["changed"]
            t += f"; 化 {ch['liuqin']}{ch['branch']} {ch['relation']} ({ch['stageOfMoving']})"
            for hh in ch["hua"]:
                if hh != ch["relation"]:
                    t += " " + hh
            if ch["jinTuiTiming"]:
                t += f" (增刪: {ch['jinTuiTiming']})"
            if ch["jinTuiKind"]:
                t += f" [易冒 {ch['jinTuiKind']}: rejected by 增刪]"
            if ch["jinTuiPairNote"]:
                t += " [" + ch["jinTuiPairNote"] + "]"
            if ch["kongNote"]:
                t += "; 化空: " + ch["kongNote"]
        if l["kongNote"]:
            t += "; 空: " + l["kongNote"]
        L.append(t)
    for f in d["fuShen"]:
        t = f"  伏 L{f['line']} {f['liuqin']}{f['ganzhi']}{f['element']} under {f['feiShen']['liuqin']}{f['feiShen']['branch']}: {f['feiRelation']}; 月{f['state']['monthGrade']} 日{f['state']['dayRelation']}"
        if f["comesOut"]:
            t += "; out: " + ", ".join(f["comesOut"])
        if f["blocked"]:
            t += "; blocked: " + ", ".join(f["blocked"])
        if f["kongNote"]:
            t += "; 空: " + f["kongNote"]
        L.append(t)
    pt = d["patterns"]
    ps = []
    if pt["liuChong"]:
        ps.append("六沖卦")
    if pt["liuHe"]:
        ps.append("六合卦")
    if pt["transition"]:
        ps.append(pt["transition"])
    if pt["heChong"]:
        ps.append("合冲")
    if pt["fanYin"]["lines"]:
        ps.append(f"反吟 L{_j(pt['fanYin']['lines'])}{' 內卦反吟' if pt['fanYin']['inner'] else ''}{' 外卦反吟' if pt['fanYin']['outer'] else ''}")
    for g in pt["fanYin"]["gua"]:
        ps.append(f"卦反吟 {'內' if g['trigram'] == 'inner' else '外'} {g['from']}→{g['to']} ({'後天' if g['houtian'] else ''}{'/' if g['houtian'] and g['xiantian'] else ''}{'先天' if g['xiantian'] else ''})")
    for g in pt["guaHuaKe"]:
        ps.append(f"卦化克 {'內' if g['trigram'] == 'inner' else '外'} {g['from']}→{g['to']} (凶 whatever the 用神, 增刪)")
    for g in pt["guaHuaSheng"]:
        ps.append(f"卦化生 {'內' if g['trigram'] == 'inner' else '外'} {g['from']}→{g['to']}")
    if pt["fuYin"]["lines"]:
        ps.append(f"伏吟 L{_j(pt['fuYin']['lines'])}{' 內卦伏吟' if pt['fuYin']['inner'] else ''}{' 外卦伏吟' if pt['fuYin']['outer'] else ''}")
    for hh in pt["sanHe"]:
        ps.append(f"三合 {hh['frame']}{hh['element']} {hh['status']}")
    for xx in pt["sanXing"]:
        ps.append("刑 " + xx + " (secondary)")
    if pt["duFa"]:
        ps.append(f"獨發 L{pt['duFa']['line']} ({pt['duFa']['kind']})")
    if pt["duJing"]:
        ps.append(f"獨靜 L{pt['duJing']}")
    if pt["jinJing"]:
        ps.append("尽靜")
    if pt["jinFa"]:
        ps.append("尽發")
    L.append("")
    L.append("格局: " + ("; ".join(ps) if ps else "—"))
    L.append("間爻: " + ", ".join(f"L{j['line']} {j['liuqin']}{' (動)' if j['moving'] else ''}" for j in pt["jianYao"]))
    y = d["yongShen"]
    if y:
        L.append("")
        t = f"用神 ({y['topic'] if y['topic'] is not None else '--yongshen'}): {y['target']}{' = ' + y['liuqin'] if y['target'] != y['liuqin'] else ''} {y['element']}"
        if y["chosen"] is not None:
            t += f" L{y['chosen']} ({y['reason']})"
        elif y["changedLines"] and not y["dayMonth"]:
            t += f" 變 L{',L'.join(str(n) for n in y['changedLines'])} ({y['reason']})"
        elif y["fuShen"]:
            t += f" 伏 L{',L'.join(str(n) for n in y['fuShen'])} ({y['reason']})"
        else:
            t += f" ({y['reason']})"
        if y["dayMonth"]:
            t += " " + ", ".join(y["dayMonth"])
        L.append(t)
        for os_ in y["otherSchools"]:
            if os_["chosen"] != y["chosen"]:
                L.append(f"  {os_['school']}: L{os_['chosen']} ({os_['reason']})")

        def rl(k, r):
            return (f"{k} {r['element']} {r['liuqin']}{' L' + ',L'.join(str(n) for n in r['lines']) if r['lines'] else ' —'}"
                    f"{' (動 L' + ',L'.join(str(n) for n in r['moving']) + ')' if r['moving'] else ''}")
        L.append(f"  {rl('原神', y['yuanShen'])}; {rl('忌神', y['jiShen'])}; {rl('仇神', y['chouShen'])}")
        for n in y["notes"]:
            L.append("  " + n)
    if d["timing"]:
        L.append("")
        L.append("應期 candidates:")
        for tm in d["timing"]:
            t = f"  {tm['rule']} {tm['subject']}: {' '.join(tm['branches'])}"
            if tm["nextDays"]:
                t += " (" + ", ".join(f"{n['ganzhi']} {n['date']}" for n in tm["nextDays"]) + ")"
            L.append(t)
    L.append("")
    L.append(f"周易 ({d['zhouyi']['read']}): {d['zhouyi']['ben']['text']}")
    for yl in d["zhouyi"]["lines"]:
        L.append("  " + yl["text"])
    if d["zhouyi"]["bian"] and d["zhouyi"]["movingCount"] >= 2:
        L.append("  " + d["zhouyi"]["bian"]["text"])
    return "\n".join(L) + "\n"
