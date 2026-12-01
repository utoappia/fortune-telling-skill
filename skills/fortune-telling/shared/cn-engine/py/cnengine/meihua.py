# 梅花易數 (Plum Blossom numerology): casting arithmetic and the 體用 analysis of one hexagram. Port of ts/src/meihua.ts (same identifiers).
from .meihua_text import ZHOUYI
from .calendar import STEMS, BRANCHES, gz
from .periods import ymdOf

TRI = ["乾", "兌", "離", "震", "巽", "坎", "艮", "坤"]
IMAGE = ["天", "澤", "火", "雷", "風", "水", "山", "地"]
BITS = ["111", "110", "101", "100", "011", "010", "001", "000"]
ELS = ["木", "火", "土", "金", "水"]
TRI_EL = [3, 3, 1, 0, 0, 4, 2, 2]
DIRS = ["西北", "西", "南", "東", "東南", "北", "東北", "西南"]
LUOSHU = [6, 7, 9, 3, 4, 1, 8, 2]
EL_STEMS = ["甲乙", "丙丁", "戊己", "庚辛", "壬癸"]
EL_BRANCHES = ["寅卯", "巳午", "辰戌丑未", "申酉", "亥子"]
SHIXU_BR = ["戌亥", "酉", "午", "卯", "辰巳", "子", "丑寅", "未申"]
SHIXU = ["秋; 九十月之交; 戌亥 年月日時; 一四九 年月日時", "秋八月; 酉 年月日時; 二四九 月日", "夏五月; 午 年月日時; 三二七 日", "春三月; 卯 年月日時; 四三八 月日",
         "春夏之交; 三五八 時月日; 辰巳 月日時", "冬十一月; 子 年月日時; 一六 月日", "冬春之月; 十二月; 丑寅 年月日時; 七五十 月日; 土 年月日時", "辰戌丑未月; 未申 年月日時; 八五十 月日"]
SHUMU = [[1, 4, 9], [4, 2, 9], [3, 2, 7], [4, 8, 3], [5, 3, 8], [1, 6], [5, 7, 10], [8, 5, 10]]
PALACES = [
    [0, ["乾為天", "天風姤", "天山遯", "天地否", "風地觀", "山地剝", "火地晉", "火天大有"]],
    [5, ["坎為水", "水澤節", "水雷屯", "水火既濟", "澤火革", "雷火豐", "地火明夷", "地水師"]],
    [6, ["艮為山", "山火賁", "山天大畜", "山澤損", "火澤睽", "天澤履", "風澤中孚", "風山漸"]],
    [3, ["震為雷", "雷地豫", "雷水解", "雷風恆", "地風升", "水風井", "澤風大過", "澤雷隨"]],
    [4, ["巽為風", "風天小畜", "風火家人", "風雷益", "天雷无妄", "火雷噬嗑", "山雷頤", "山風蠱"]],
    [2, ["離為火", "火山旅", "火風鼎", "火水未濟", "山水蒙", "風水渙", "天水訟", "天火同人"]],
    [7, ["坤為地", "地雷復", "地澤臨", "地天泰", "雷天大壯", "澤天夬", "水天需", "水地比"]],
    [1, ["兌為澤", "澤水困", "澤地萃", "澤山咸", "水山蹇", "地山謙", "雷山小過", "雷澤歸妹"]],
]
PAL_POS = ["本宮", "一世", "二世", "三世", "四世", "五世", "遊魂", "歸魂"]
OBJECT_WORDS = [
    ["父", 0], ["老人", 0], ["老翁", 0], ["馬", 0], ["頭", 0], ["首", 0],
    ["少女", 1], ["羊", 1], ["口", 1], ["白", 1],
    ["中女", 2], ["雉", 2], ["目", 2], ["紅", 2], ["紫", 2], ["赤", 2],
    ["長男", 3], ["龍", 3], ["足", 3], ["青", 3], ["綠", 3],
    ["長女", 4], ["雞", 4], ["股", 4],
    ["中男", 5], ["豕", 5], ["豬", 5], ["耳", 5], ["黑", 5],
    ["少男", 6], ["少年", 6], ["狗", 6], ["犬", 6], ["手", 6],
    ["母", 7], ["老婦", 7], ["牛", 7], ["腹", 7], ["黃", 7],
]
DIR_WORDS = [
    ["西北", 0], ["NW", 0], ["NORTHWEST", 0], ["西", 1], ["W", 1], ["WEST", 1], ["南", 2], ["S", 2], ["SOUTH", 2], ["東", 3], ["东", 3], ["E", 3], ["EAST", 3],
    ["東南", 4], ["东南", 4], ["SE", 4], ["SOUTHEAST", 4], ["北", 5], ["N", 5], ["NORTH", 5], ["東北", 6], ["东北", 6], ["NE", 6], ["NORTHEAST", 6], ["西南", 7], ["SW", 7], ["SOUTHWEST", 7],
]
PIN = ["QIAN", "DUI", "LI", "ZHEN", "XUN", "KAN", "GEN", "KUN"]


def _upper(s):
    """String.prototype.toUpperCase for the ASCII words compared here (non-ASCII letters never match them either way)."""
    return "".join(c.upper() if "a" <= c <= "z" else c for c in s)


def triOf(n):
    return (n - 1) % 8


def lineOf(n):
    return ((n - 1) % 6) + 1


def triByName(s):
    u = _upper(s)
    for i in range(8):
        if s == TRI[i] or s == IMAGE[i] or u == PIN[i]:
            return i
    return -1


def objectTri(s):
    t = triByName(s)
    if t >= 0:
        return t
    for w, i in OBJECT_WORDS:
        if s == w:
            return i
    return -1


def directionTri(s):
    t = triByName(s)
    if t >= 0:
        return t
    u = _upper(s)
    for w, i in DIR_WORDS:
        if u == w:
            return i
    return -1


def triNumber(i, luoshu):
    return LUOSHU[i] if luoshu else i + 1


def hexRow(up, lo):
    for r in ZHOUYI:
        if r[3] == TRI[up] and r[4] == TRI[lo]:
            return r
    raise ValueError("internal: hexagram not found")


def hexByQuery(q):
    s = "无".join(q.split("無"))
    for r in ZHOUYI:
        if str(r[0]) == s or r[1] == s or r[2] == s:
            return [TRI.index(r[3]), TRI.index(r[4])]
    return None


def lineLabel(bits, i):
    yy = "九" if bits[i] == "1" else "六"
    return "初" + yy if i == 0 else "上" + yy if i == 5 else yy + "二三四五"[i - 1]


def rel(x, t):
    if x == t:
        return "比和"
    if (x + 1) % 5 == t:
        return "生體"
    if (x + 2) % 5 == t:
        return "克體"
    if (t + 1) % 5 == x:
        return "體生"
    return "體克"


VERDICT = {
    "生體": ["good", "進益之喜 (gain, help comes to the asker)"], "體克": ["good", "諸事吉 (the asker masters the matter)"], "比和": ["good", "百事順遂 (smooth)"],
    "體生": ["bad", "耗失之患 (loss, drain: 洩氣)"], "克體": ["bad", "諸事凶 (the matter overpowers the asker)"],
}


def seasonOf(b):
    if b == 2 or b == 3:
        return [0, "春"]
    if b == 5 or b == 6:
        return [1, "夏"]
    if b == 8 or b == 9:
        return [3, "秋"]
    if b == 11 or b == 0:
        return [4, "冬"]
    return [2, "四季 (辰戌丑未 months)"]


def qiOf(tri, se):
    e = TRI_EL[tri]
    return "旺" if e == se else "衰" if (se + 2) % 5 == e else "—"


def triObj(i, se):
    o = {"trigram": TRI[i], "image": IMAGE[i], "number": i + 1, "element": ELS[TRI_EL[i]], "bits": BITS[i], "direction": DIRS[i]}
    if se >= 0:
        o["qi"] = qiOf(i, se)
    return o


def hexObj(up, lo):
    r = hexRow(up, lo)
    pal = pel = pos = ""
    for p, l in PALACES:
        if r[2] in l:
            pal, pel, pos = TRI[p], ELS[TRI_EL[p]], PAL_POS[l.index(r[2])]
    return {"kw": r[0], "name": r[1], "longName": r[2], "upper": r[3], "lower": r[4], "lines": BITS[lo] + BITS[up], "palace": pal, "palaceElement": pel,
            "palacePosition": pos, "text": r[5]}


def bitsTri(b):
    return BITS.index(b)


def meihuaAnalysis(up, lo, line, x):
    """本卦 / 互 / 變, 體 / 用, relations, counts, season, 日應, 應期 and the 周易 texts (x: kind, castNumber, monthBranch, day, dayIdx, posture)."""
    L = BITS[lo] + BITS[up]
    flip = L[:line - 1] + ("0" if L[line - 1] == "1" else "1") + L[line:]
    bUp, bLo = bitsTri(flip[3:6]), bitsTri(flip[0:3])
    pure = (up == 0 and lo == 0) or (up == 7 and lo == 7)
    H = flip if pure else L
    huUp, huLo = bitsTri(H[2:5]), bitsTri(H[1:4])
    yongUpper = line >= 4
    ti, yong, bian = (lo, up, bUp) if yongUpper else (up, lo, bLo)
    se = seasonOf(x["monthBranch"])[0] if x["monthBranch"] >= 0 else -1
    tEl = TRI_EL[ti]
    tiHuUp = not yongUpper
    roles = [["用", yong], ["體之互", huUp if tiHuUp else huLo], ["用之互", huLo if tiHuUp else huUp], ["變", bian]]
    relations = []
    for k, (role, t) in enumerate(roles):
        r = rel(TRI_EL[t], tEl)
        o = {"role": role, "trigram": TRI[t], "element": ELS[TRI_EL[t]], "relation": r, "verdict": VERDICT[r][0], "meaning": VERDICT[r][1]}
        if se >= 0:
            o["qi"] = qiOf(t, se)
        o["supportedBy"] = [f"{rl} {TRI[tt]}" for j, (rl, tt) in enumerate(roles) if j != k and (TRI_EL[tt] + 1) % 5 == TRI_EL[t]]
        o["attackedBy"] = [f"{rl} {TRI[tt]}" for j, (rl, tt) in enumerate(roles) if j != k and (TRI_EL[tt] + 2) % 5 == TRI_EL[t]]
        relations.append(o)

    def cnt(r):
        return len([o for o in relations if o["relation"] == r])
    counts = {"shengTi": cnt("生體"), "keTi": cnt("克體"), "tiKe": cnt("體克"), "tiSheng": cnt("體生"), "biHe": cnt("比和"),
              "tiDang": len([1 for _, t in roles[1:] if TRI_EL[t] == tEl]), "yongDang": len([1 for _, t in roles[1:] if TRI_EL[t] == TRI_EL[yong]])}
    out = {}
    out["benGua"] = hexObj(up, lo)
    out["movingLine"] = {"line": line, "label": lineLabel(L, line - 1), "change": "陽→陰" if L[line - 1] == "1" else "陰→陽", "inTrigram": "upper" if yongUpper else "lower",
                         "text": hexRow(up, lo)[6][line - 1]}
    hr = hexRow(huUp, huLo)
    hu_u = triObj(huUp, se)
    hu_u["role"] = "體之互" if tiHuUp else "用之互"
    hu_l = triObj(huLo, se)
    hu_l["role"] = "用之互" if tiHuUp else "體之互"
    out["huGua"] = {"upper": hu_u, "lower": hu_l, "from": "變卦" if pure else "本卦",
                    "rule": "乾坤無互，互其變卦: lines 3-5 / 2-4 of the 變卦 (卷一〈互卦起例〉)" if pure else "lines 3-5 (upper) / 2-4 (lower) of the 本卦 (卷一〈互卦起例〉); judge the two trigrams, the hexagram name is display only",
                    "hexagram": {"kw": hr[0], "name": hr[1], "longName": hr[2]}}
    out["bianGua"] = hexObj(bUp, bLo)
    t_o = triObj(ti, se)
    t_o["position"] = "lower" if yongUpper else "upper"
    y_o = triObj(yong, se)
    y_o["position"] = "upper" if yongUpper else "lower"
    out["tiYong"] = {"ti": t_o, "yong": y_o, "rule": "動者為用，靜者為體: the trigram with the moving line is 用 (the matter), the other 體 (the asker) (附錄; 卷三〈變卦式八則〉)"}
    out["relations"] = relations
    out["counts"] = counts
    if se >= 0:
        sz = seasonOf(x["monthBranch"])
        out["season"] = {"monthBranch": BRANCHES[x["monthBranch"]], "season": sz[1], "element": ELS[se], "wang": [TRI[i] for i in range(8) if TRI_EL[i] == se],
                         "shuai": [TRI[i] for i in range(8) if TRI_EL[i] == (se + 2) % 5], "tiQi": qiOf(ti, se),
                         "rule": "旺 = the season's own element, 衰 = the element it 克s; two grades only (卷一〈卦氣旺〉〈卦氣衰〉; 卷二〈複明時令之應〉)"}
    if x["dayIdx"] >= 0:
        db = x["dayIdx"] % 12
        de = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4][db]
        r = rel(de, tEl)
        out["dayResponse"] = {"dayPillar": gz(x["dayIdx"]), "dayBranch": BRANCHES[db], "element": ELS[de], "relation": r, "verdict": VERDICT[r][0],
                              "rule": "日應: the day branch's element against the 體 (卷三〈占卜十應訣〉)"}
    tm = {}
    if x["castNumber"] > 0:
        N = x["castNumber"]
        tm["castNumber"] = N
        tm["castNumberRule"] = "成卦之數 = the line total before mod 6; the asker walking -> N/2 (行則應速), standing -> N, sitting -> 2N (坐則事應遲) (卷一〈老人有憂色占〉; 卷二〈占卜總訣〉〈動靜〉)"
        tm["byPosture"] = {"walking": N / 2, "standing": N, "sitting": 2 * N}
        if x["posture"]:
            tm["posture"] = {"posture": x["posture"], "value": N / 2 if x["posture"] == "walking" else 2 * N if x["posture"] == "sitting" else N}
    tm["hexagramSum"] = up + 1 + lo + 1
    tm["trigramNumbers"] = [up + 1, lo + 1]
    tm["numbersRule"] = "trigram numbers as days (「巽五日而坤八日，離三朝而坎六朝」): far events the whole hexagram's sum, near events each trigram (卷三〈萬物賦〉)"

    def group(want):
        g = []
        for role, t in roles:
            if rel(TRI_EL[t], tEl) == want:
                e = next((z for z in g if z["t"] == t), None)
                if e:
                    e["roles"].append(role)
                else:
                    g.append({"t": t, "roles": [role]})
        res = []
        for z in g:
            t = z["t"]
            e = TRI_EL[t]
            o = {"trigram": TRI[t], "roles": z["roles"], "number": t + 1, "element": ELS[e], "stems": EL_STEMS[e], "branches": EL_BRANCHES[e], "shixuBranches": SHIXU_BR[t],
                 "shixu": SHIXU[t], "numbers": SHUMU[t]}
            if x["day"] >= 0:
                nd = []
                d = 1
                while d <= 12 and len(nd) < 3:
                    gi = (x["day"] + d + 49) % 60
                    if STEMS[gi % 10] in EL_STEMS[e] or BRANCHES[gi % 12] in EL_BRANCHES[e] or BRANCHES[gi % 12] in SHIXU_BR[t]:
                        nd.append({"date": ymdOf(x["day"] + d), "ganzhi": gz(gi)})
                    d += 1
                o["nextDays"] = nd
            res.append(o)
        return res
    tm["shengTi"] = group("生體")
    tm["keTi"] = group("克體")
    tm["trigramDatesRule"] = "good events on the days / months of the 生體 trigram, bad events on those of the 克體 trigram: its stems and branches by element (卷二〈先天後天論〉; 卷三〈占卜克應之訣〉) or its 時序 (卷一〈八卦萬物屬類〉); nextDays = the next three dates after the cast date with such a stem or branch"
    at = next((rt for rt in roles if rel(TRI_EL[rt[1]], tEl) == "生體"), None)
    firstKe = next((rt for rt in roles if rel(TRI_EL[rt[1]], tEl) == "克體"), None)
    sp = {"shengTiIn": ("變" if at[0] == "變" else "用" if at[0] == "用" else "互") if at else None}
    sp["reading"] = (("at once (a 生體 trigram in the 用)" if at[0] == "用" else "later (the 生體 trigram is in the 變)" if at[0] == "變" else "gradually (the 生體 trigram is in the 互)") if at
                     else "no 生體 trigram and a 克體 one: a hoped-for matter does not come off" if firstKe else "no 生體 and no 克體 trigram: the matter comes off; judge by the 本卦 (生克不逢)")
    if at and firstKe:
        sp["heldUpBy"] = {"trigram": TRI[firstKe[1]], "days": firstKe[1] + 1, "rule": "with both a 生體 and a 克體 trigram the good matter is held up by the 克體 trigram's number in days"}
    sp["rule"] = "卷三〈占卦訣〉"
    tm["speed"] = sp
    tm["units"] = "days for everyday matters; for long-range questions 「以日為月，以月為年」 (卷二〈占卜總訣〉); houses and objects: the cast number in years, months or days by durability (卷二〈屋宅之占訣〉〈器物占〉); short-lived things (flowers) by 理, not by count"
    out["timing"] = tm
    out["textWeight"] = ("後天 cast (image first): read the moving line's 爻辭 first, then the trigrams (卷二〈先天後天論〉〈占卜總決〉)" if x["kind"] == "後天"
                         else "先天 cast (number first): judged by the trigrams' 生克; the 周易 texts are colour only (「不甚用《易》之爻辭」, 卷二〈先天後天論〉)" if x["kind"] == "先天"
                         else "given hexagram: for a 先天 cast the trigrams decide, for a 後天 cast the 爻辭 come first (卷二〈先天後天論〉)")
    if counts["shengTi"] == 0 and counts["keTi"] == 0:
        out["noRelation"] = "生克不逢，則止以本卦而論之: nothing 生s or 克s the 體; judge by the 本卦 itself (卷二〈體用總訣〉)"
    return out


MH_SOURCES = {
    "reduction": "梅 卷一〈卦以八除〉〈爻以六除〉: trigram = n mod 8 (0 = 8 坤), line = n mod 6 (0 = 6, by analogy; the book is silent)",
    "numbers": "先天 numbers 乾1 兌2 離3 震4 巽5 坎6 艮7 坤8 for every cast (梅 卷一〈周易卦數〉; 卷二〈先天後天論〉); directions 後天 (附錄)",
    "huGua": "梅 卷一〈互卦起例〉; 體之互 / 用之互: 卷三〈體用互變之訣〉",
    "tiYong": "梅 附錄; 卷二〈體用總訣〉; 卷三〈變卦式八則〉",
    "relations": "梅 卷二〈體用總訣〉〈占卜總決〉〈體用〉 (體黨 / 用黨, second-order 生克)",
    "season": "梅 卷一〈卦氣旺〉〈卦氣衰〉; 卷二〈衰旺論〉〈複明時令之應〉 (month branch by 節 by default)",
    "palace": "梅 卷一〈八卦萬物屬類〉 (京房 order; 本宮 … 歸魂 are 京房's terms); 梅 never judges by the palace",
    "timing": "梅 卷一〈老人有憂色占〉; 卷二〈占卜總訣〉〈先天後天論〉〈屋宅之占訣〉; 卷三〈占卦訣〉〈萬物賦〉〈占卜克應之訣〉",
    "text": "周易, jicheng.tw (阮刻本《周易注疏》, 中華書局 1936); slips corrected: 泰 / 否 long names, 乾 九二 在田, 蒙's label, 既濟 上六 colon",
}
