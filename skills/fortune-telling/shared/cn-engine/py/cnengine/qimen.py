# 奇門遁甲 時家 chart (排盤). Default: 轉盤 + 拆補 起局 + 中五寄坤二 (validated rule, see qimen-dunjia/references/paipan-rules.md).
# Port of ts/src/qimen.ts.
import math
from functools import cmp_to_key
from .calendar import STEMS, BRANCHES, gz, fourPillars, termAround, lunarFromDay, sunLonTT
from western.core.time import ttFromUt, isoFromJd, calendarFromJd
from western.core.math import norm360
from western.jscompat import UNDEF, js_mod
from .qimen_jia import fajiaoBoard, yinGanBoard, jiPalace, juYear, juMonth, juDay, CENTER_LABEL


def MOD(n, m):
    return n % m


def _idx(a, v):
    return a.index(v) if v in a else -1


TRIGRAM = ["", "坎", "坤", "震", "巽", "中", "乾", "兌", "艮", "離"]
DIRECTION = ["", "北", "西南", "東", "東南", "中", "西北", "西", "東北", "南"]
PALACE_ELEMENT = ["", "水", "土", "木", "木", "土", "金", "金", "土", "火"]
PALACE_BRANCHES = ["", "子", "未申", "卯", "辰巳", "", "戌亥", "酉", "丑寅", "午"]
STAR_HOME = ["", "天蓬", "天芮", "天沖", "天輔", "天禽", "天心", "天柱", "天任", "天英"]
GATE_HOME = ["", "休門", "死門", "傷門", "杜門", "", "開門", "驚門", "生門", "景門"]
GATE_ELEMENT = {"休門": "水", "生門": "土", "傷門": "木", "杜門": "木", "景門": "火", "死門": "土", "驚門": "金", "開門": "金"}
RING = [1, 8, 3, 4, 9, 2, 7, 6]  # Clockwise ring of the eight outer palaces starting north.
YI_QI = ["戊", "己", "庚", "辛", "壬", "癸", "丁", "丙", "乙"]  # 三奇六儀 order laid on the earth plate.
XUN_YI = ["戊", "己", "庚", "辛", "壬", "癸"]  # 甲子戊 甲戌己 甲申庚 甲午辛 甲辰壬 甲寅癸
DEITIES = ["值符", "螣蛇", "太陰", "六合", "白虎", "玄武", "九地", "九天"]
DEITIES_NINE = ["值符", "螣蛇", "太陰", "六合", "勾陳", "朱雀", "九地", "九天"]  # 唐頤 飛盤 九神 naming (陽遁)

# 局 numbers [上, 中, 下] for each solar term.
JU_TABLE = {
    "冬至": [1, 7, 4], "小寒": [2, 8, 5], "大寒": [3, 9, 6], "立春": [8, 5, 2], "雨水": [9, 6, 3], "驚蟄": [1, 7, 4], "春分": [3, 9, 6], "清明": [4, 1, 7], "穀雨": [5, 2, 8], "立夏": [4, 1, 7], "小滿": [5, 2, 8], "芒種": [6, 3, 9],
    "夏至": [9, 3, 6], "小暑": [8, 2, 5], "大暑": [7, 1, 4], "立秋": [2, 5, 8], "處暑": [1, 4, 7], "白露": [9, 3, 6], "秋分": [7, 1, 4], "寒露": [6, 9, 3], "霜降": [5, 8, 2], "立冬": [6, 9, 3], "小雪": [5, 8, 2], "大雪": [4, 7, 1],
}
YANG_TERMS = {"冬至", "小寒", "大寒", "立春", "雨水", "驚蟄", "春分", "清明", "穀雨", "立夏", "小滿", "芒種"}
YUAN = ["上元", "中元", "下元"]


def juChaibu(jdUt, dayIdx):
    """拆補: term in force at the moment + 元 from the day's 符頭 (latest 甲/己 day)."""
    term = termAround(jdUt)["prev"]
    futou = dayIdx - (dayIdx % 5)
    fb = futou % 12
    yuan = 0 if fb in (0, 6, 3, 9) else 1 if fb in (2, 8, 5, 11) else 2
    return {"term": term["name"], "termUtc": isoFromJd(term["jdUt"]), "yuan": yuan, "ju": JU_TABLE[term["name"]][yuan], "yang": term["name"] in YANG_TERMS, "futou": gz(futou)}


def juMaoshan(jdUt):
    """茅山: each 元 lasts 5 days (60 時辰) counted from the exact moment of the term; after 15 days the 下元 continues."""
    term = termAround(jdUt)["prev"]
    yuan = min(2, math.floor((jdUt - term["jdUt"]) / 5))
    return {"term": term["name"], "termUtc": isoFromJd(term["jdUt"]), "yuan": yuan, "ju": JU_TABLE[term["name"]][yuan], "yang": term["name"] in YANG_TERMS, "futou": None}


TERM_SEQ = ["冬至", "小寒", "大寒", "立春", "雨水", "驚蟄", "春分", "清明", "穀雨", "立夏", "小滿", "芒種", "夏至", "小暑", "大暑", "立秋", "處暑", "白露", "秋分", "寒露", "霜降", "立冬", "小雪", "大雪"]


def juZhirun(jdUt, dayIdx, offsetDays, localDayAdj, lateZi):
    """置閏 (see qimen.ts)."""
    ta = termAround(jdUt)
    prev, nxt = ta["prev"], ta["next"]
    termClock = prev["jdUt"] + offsetDays + 0.5  # local clock time of the 交節 (in days)
    termDay = math.floor(termClock) + (1 if not lateZi and math.fmod(termClock, 1) * 24 >= 23 else 0)
    daysSince = localDayAdj - termDay
    jieDayGz = MOD(dayIdx - daysSince, 60)
    chao = 0
    for o in range(61):
        g = MOD(jieDayGz - o, 60)
        if (g % 10 == 0 or g % 10 == 5) and g % 12 in (0, 3, 6, 9):
            chao = o
            break
    sinceFu = daysSince + chao
    prevName = TERM_SEQ[MOD(_idx(TERM_SEQ, prev["name"]) - 1, 24)]
    curRun = (prev["name"] == "芒種" or prev["name"] == "大雪") and chao > 9
    prevRun = (prevName == "芒種" or prevName == "大雪") and chao > 9
    cycle = 30 if curRun or prevRun else 15
    term, days = prev["name"], sinceFu
    if prevRun and not curRun:
        term = prevName
    elif sinceFu >= cycle:
        term = nxt["name"]
        days = sinceFu - cycle
    yuan = math.floor(js_mod(js_mod(days, cycle), 15) / 5)
    return {"term": term, "termUtc": isoFromJd(prev["jdUt"]), "yuan": min(2, yuan), "ju": JU_TABLE[term][min(2, yuan)], "yang": term in YANG_TERMS,
            "futou": gz(MOD(jieDayGz - chao, 60)), "chaoShenDays": chao, "zhiRun": curRun or prevRun}


def board(yang, ju, hourIdx, dayIdx, plate, ji=2):
    """Build the board for a given 遁/局 and driving pillar (hour pillar for 時家). `ji` = palace hosting the 中五 (寄宮)."""
    step = 1 if yang else -1
    # 地盤: 戊 at the 局 palace, then 己庚辛壬癸丁丙乙 in numeric order (陽順陰逆)
    earth = [""] * 10
    for i in range(9):
        earth[MOD(ju - 1 + step * i, 9) + 1] = YI_QI[i]
    xun = math.floor(hourIdx / 10)
    xunYi = XUN_YI[xun]
    xunPalace = _idx(earth, xunYi)
    hourStem = STEMS[hourIdx % 10]
    stemForHour = xunYi if hourStem == "甲" else hourStem  # 甲 hides under its 旬首儀
    hoursSinceXun = hourIdx - xun * 10
    if plate == "fajiao":
        f = fajiaoBoard(yang, earth, xunYi, stemForHour, hoursSinceXun, ji)
        return {"shiRaw": f["shiRaw"], "earth": earth, "heaven": f["heaven"], "star": f["star"], "gate": f["gate"], "deity": f["deity"], "extraHeaven": "", "qinPalace": 0,
                "zhiFuStar": STAR_HOME[xunPalace], "zhiShiGate": f["zhiShiGate"], "fuTarget": f["luo"], "shiTarget": f["shi"], "xunYi": xunYi, "xunPalace": xunPalace,
                "hourStem": hourStem, "home": xunPalace, "gateHome": f["gateHome"], "ji": ji}
    fuTarget = _idx(earth, stemForHour)
    zhiFuStar = STAR_HOME[xunPalace]
    zhiShiGate = GATE_HOME[ji if xunPalace == 5 else xunPalace]
    if fuTarget == 5:
        fuTarget = ji  # 中五寄坤二 (default) or the chosen 寄宮
    homeForRing = ji if xunPalace == 5 else xunPalace
    # 天盤: rotate the eight stars (天禽 rides with the star of the 寄宮) so the 值符 star sits on fuTarget
    shift = _idx(RING, fuTarget) - _idx(RING, homeForRing)
    star, heaven = [""] * 10, [""] * 10
    extraHeaven, qinPalace = "", 0
    for i in range(8):
        frm, to = RING[i], RING[MOD(i + shift, 8)]
        star[to] = STAR_HOME[frm]
        heaven[to] = earth[frm]
        if frm == ji:
            qinPalace = to
            extraHeaven = earth[5]  # center stem travels with the 寄宮 star (天禽寄坤)
    # 值使: from the 旬首 palace, advance one palace per hour since the 旬首 in numeric order (陽順陰逆, 5 included)
    shiTarget = MOD(xunPalace - 1 + step * hoursSinceXun, 9) + 1
    shiRaw = shiTarget
    if shiTarget == 5:
        shiTarget = ji  # 中五寄坤二 (validated against 唐頤 figures)
    gshift = _idx(RING, shiTarget) - _idx(RING, homeForRing)
    gate = [""] * 10
    for i in range(8):
        gate[RING[MOD(i + gshift, 8)]] = GATE_HOME[RING[i]]
    # 八神: from the 值符 landing palace, clockwise for 陽遁, counter-clockwise for 陰遁
    names = DEITIES_NINE if plate == "fei" and yang else DEITIES
    deity = [""] * 10
    di = _idx(RING, fuTarget)
    for i in range(8):
        deity[RING[MOD(di + step * i, 8)]] = names[i]
    return {"shiRaw": shiRaw, "earth": earth, "heaven": heaven, "star": star, "gate": gate, "deity": deity, "extraHeaven": extraHeaven, "qinPalace": qinPalace,
            "zhiFuStar": zhiFuStar, "zhiShiGate": zhiShiGate, "fuTarget": fuTarget, "shiTarget": shiTarget, "xunYi": xunYi, "xunPalace": xunPalace, "hourStem": hourStem,
            "home": homeForRing, "gateHome": homeForRing, "ji": ji}


# markers
def VOID_BY_XUN(xun):
    return [BRANCHES[MOD(10 - 2 * xun, 12)], BRANCHES[MOD(11 - 2 * xun, 12)]]


HORSE = {"申": "寅", "子": "寅", "辰": "寅", "寅": "申", "午": "申", "戌": "申", "巳": "亥", "酉": "亥", "丑": "亥", "亥": "巳", "卯": "巳", "未": "巳"}
BRANCH_PALACE = {"子": 1, "丑": 8, "寅": 8, "卯": 3, "辰": 4, "巳": 4, "午": 9, "未": 2, "申": 2, "酉": 7, "戌": 6, "亥": 6}
JIXING = {"戊": 3, "己": 2, "庚": 8, "辛": 9, "壬": 4, "癸": 4}  # 六儀擊刑
# 十干入墓 palace (method.md §7.3)
TOMB = {"甲": 2, "乙": 6, "丙": 6, "丁": 8, "戊": 6, "己": 8, "庚": 8, "辛": 4, "壬": 4, "癸": 2}
KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}


def STEM_ELEMENT(s):
    return ["木", "木", "火", "火", "土", "土", "金", "金", "水", "水"][_idx(STEMS, s)]


def BRANCH_ELEMENT(b):
    return ["水", "土", "木", "木", "土", "火", "火", "土", "金", "金", "土", "水"][_idx(BRANCHES, b)]


# 三甲 (符應經, 全書 p.81) by the branch of the 天顯 hour: 子午 仲甲, 寅申 孟甲, 辰戌 季甲.
SANJIA = {
    "子": "仲甲 刑德在門 (符應經 三甲: 關格, 主客並凶, 利以逃亡; 唐頤 tables)", "午": "仲甲 刑德在門 (符應經 三甲: 關格, 主客並凶, 利以逃亡; 唐頤 tables)",
    "寅": "孟甲 (符應經 三甲: 陽氣在內, 利主不利客)", "申": "孟甲 (符應經 三甲: 陽氣在內, 利主不利客)",
    "辰": "季甲 (符應經 三甲: 陽氣在外, 利客不利主)", "戌": "季甲 (符應經 三甲: 陽氣在外, 利客不利主)",
}
GATE_HOME_PALACE = {"休門": 1, "死門": 2, "傷門": 3, "杜門": 4, "開門": 6, "驚門": 7, "生門": 8, "景門": 9}

SCOPE_ZH = {"hour": "時家", "day": "日家", "month": "月家", "year": "年家"}
DRIVER = {"hour": "hour", "day": "day", "month": "month", "year": "year"}


def _opt(o, k):
    v = o.get(k, UNDEF)
    return UNDEF if v is None else v


def qimenChart(jdUt, localDay, hours, o, info):
    """o: options dict (method, plate, system, lateZi, ju, dun, center, scope, yuejia, birthYear, male, hiddenStems; absent/None/UNDEF = default)."""
    p = fourPillars(jdUt, localDay, hours, o["lateZi"])
    scope = _opt(o, "scope") or "hour"
    curTerm = termAround(jdUt)["prev"]["name"]
    if _opt(o, "ju"):
        yang = (_opt(o, "dun") or "yang") == "yang"
        ju = o["ju"]
        meta = {"method": "manual"}
    elif scope == "year":
        cy = calendarFromJd(jdUt)["year"]
        ly = cy if MOD(cy - 4, 60) == p["yearIdx"] else cy - 1
        r = juYear(ly)
        yang, ju = r["yang"], r["ju"]
        meta = {"method": "年家", "yuan": r["yuan"], "rule": r["rule"]}
    elif scope == "month":
        cy = calendarFromJd(jdUt)["year"]
        ly = cy if MOD(cy - 4, 60) == p["yearIdx"] else cy - 1
        r = juMonth(ly, p["monthIdx"] % 12, p["monthIdx"], _opt(o, "yuejia") or "fajiao")
        yang, ju = r["yang"], r["ju"]
        meta = {"method": "月家", "yuan": r["yuan"], "blockYear": r["blockYear"], "rule": r["rule"]}
    elif scope == "day":
        r = juDay(curTerm)
        yang, ju = r["yang"], r["ju"]
        meta = {"method": "日家", "term": curTerm, "yuan": r["yuan"], "rule": r["rule"]}
    elif o.get("system") == "yin":
        # 陰盤 (王鳳麟/李羽宸 style): 局 = (年支序 + 農曆月 + 農曆日 + 時支序) mod 9 (0 -> 9); 遁 by solstice half-year
        day = localDay + (1 if hours >= 23 and not o["lateZi"] else 0)
        l = lunarFromDay(day)
        yb, hb = (p["yearIdx"] % 12) + 1, (p["hourIdx"] % 12) + 1  # year branch of the 立春 year (李羽宸)
        ju = MOD(yb + l["month"] + l["day"] + hb, 9) or 9
        lon = sunLonTT(ttFromUt(jdUt))
        yang = norm360(lon - 270) < 180  # 冬至 -> 夏至
        meta = {"method": "陰盤 sum", "lunar": f"{l['month']}月{l['day']}日", "formula": f"({yb}+{l['month']}+{l['day']}+{hb}) mod 9"}
    else:
        offsetDays = localDay + hours / 24 - 0.5 - jdUt  # clock time minus UT
        dayAdj = localDay + (1 if hours >= 23 and not o["lateZi"] else 0)
        method = o.get("method")
        r = juMaoshan(jdUt) if method == "maoshan" else juZhirun(jdUt, p["dayIdx"], offsetDays, dayAdj, o["lateZi"]) if method == "zhirun" else juChaibu(jdUt, p["dayIdx"])
        yang, ju = r["yang"], r["ju"]
        meta = {"method": "茅山" if method == "maoshan" else "置閏" if method == "zhirun" else "拆補", "term": r["term"], "termUtc": r["termUtc"], "yuan": YUAN[r["yuan"]], "futou": r["futou"]}
        if "chaoShenDays" in r:
            meta["chaoShenDays"] = r["chaoShenDays"]
            meta["zhiRun"] = r["zhiRun"]
    plate = o.get("plate")
    center = _opt(o, "center")
    if center is UNDEF:
        center = "gen-kun" if plate == "fajiao" else "kun2"
    ji = jiPalace(center, yang, curTerm)
    drvIdx = p["hourIdx"] if scope == "hour" else p["dayIdx"] if scope == "day" else p["monthIdx"] if scope == "month" else p["yearIdx"]
    fa = plate == "fajiao"
    b = board(yang, ju, drvIdx, p["dayIdx"], plate, ji)
    xun = math.floor(drvIdx / 10)
    voids, dayVoids = VOID_BY_XUN(xun), VOID_BY_XUN(math.floor(p["dayIdx"] / 10))
    horse = HORSE[BRANCHES[drvIdx % 12]]
    # 陰盤 隱干 (paipan-rules §6.3): only on 時家 陰盤 boards built by 轉盤 rules (not 法竅)
    hfor = b["xunYi"] if b["hourStem"] == "甲" else b["hourStem"]
    yg = yinGanBoard(yang, b["earth"], b["heaven"], b["extraHeaven"], b["qinPalace"], hfor, b["shiTarget"], ji) if o.get("system") == "yin" and scope == "hour" and not fa else None
    hidden = bool(_opt(o, "hiddenStems"))
    palaces = []
    for n in range(1, 10):
        flags = []
        if n == b["fuTarget"]:
            flags.append("值符")
        if n == b["shiTarget"]:
            flags.append("值使")
        if PALACE_BRANCHES[n] and any(x in voids for x in PALACE_BRANCHES[n]):
            flags.append("旬空")
        if BRANCH_PALACE[horse] == n:
            flags.append("驛馬")
        extraH = (b["heaven"][5] if n == ji else "") if fa else (b["extraHeaven"] if n == b["qinPalace"] else "")
        hs = [x for x in [b["heaven"][n] if fa or n != 5 else "", extraH] if x]
        for s in hs:
            if JIXING.get(s) == n:
                flags.append(f"{s}擊刑")
        for s in hs:
            if TOMB.get(s) == n:
                flags.append(f"{s}入墓")
        if b["gate"][n] and KE[GATE_ELEMENT[b["gate"][n]]] == PALACE_ELEMENT[n]:
            flags.append("門迫")
        if b["star"][n] and b["star"][n] == STAR_HOME[n]:
            flags.append("星伏吟")
        if b["star"][n] and n != 5 and b["star"][n] == STAR_HOME[10 - n]:
            flags.append("星反吟")
        if b["gate"][n] and b["gate"][n] == GATE_HOME[n]:
            flags.append("門伏吟")
        if b["gate"][n] and b["gate"][n] == GATE_HOME[10 - n]:
            flags.append("門反吟")
        q = {"palace": n, "trigram": TRIGRAM[n], "direction": DIRECTION[n], "element": PALACE_ELEMENT[n], "branches": PALACE_BRANCHES[n],
             "earthStem": b["earth"][n], "heavenStem": "" if n == 5 and not fa else b["heaven"][n]}
        if extraH:
            q["extraHeavenStem"] = extraH
        if n == ji:
            q["extraEarthStem"] = b["earth"][5]
        q["star"] = "" if n == 5 and not fa else b["star"][n] + ("(禽)" if not fa and n == b["qinPalace"] else "")
        if fa and n == ji:
            q["extraStar"] = b["star"][5]
        q["gate"] = b["gate"][n]
        q["deity"] = b["deity"][n]
        if yg and yg["stem"][n]:
            q["yinGan"] = yg["stem"][n]
            if yg["extra"][n]:
                q["extraYinGan"] = yg["extra"][n]
        if hidden and b["gate"][n]:
            q["hiddenStem"] = b["earth"][GATE_HOME_PALACE[b["gate"][n]]]
        q["flags"] = flags
        palaces.append(q)
    # global patterns
    glob = []
    ds, hs_ = STEMS[p["dayIdx"] % 10], STEMS[p["hourIdx"] % 10]
    if scope == "hour":
        if KE[STEM_ELEMENT(hs_)] == STEM_ELEMENT(ds) and STEMS.index(hs_) % 2 == STEMS.index(ds) % 2:
            glob.append("五不遇時 (時干克日干, 同性)")
        if p["hour"] in ("丙戌", "戊戌", "壬辰", "癸未", "丁丑", "己丑"):
            glob.append("時干入墓 (classical six hours)")
        need = ["甲子", "甲申", "甲午", "甲辰", "甲寅"][(p["dayIdx"] % 10) % 5]
        if p["hour"] == need or (p["dayIdx"] % 5 == 0 and p["hour"] == "甲戌"):
            glob.append("天顯時格 (旬首 hour that combines with the day stem; 伏吟 read as auspicious)")
            glob.append(SANJIA.get(p["hour"][1], UNDEF))
        if KE[STEM_ELEMENT(hs_)] == BRANCH_ELEMENT(p["day"][1]):
            glob.append(f"時干克日支 (法竅 論日干時支: 賤犯貴; weigh 旺衰{'; 甲日尤甚' if ds == '甲' else ''})")
    if b["fuTarget"] == b["home"]:
        glob.append("伏吟 (值符在本宮)")
    if b["home"] != 5 and b["fuTarget"] == 10 - b["home"]:
        glob.append("反吟 (值符在對宮)")
    if b["shiTarget"] == b["gateHome"]:
        glob.append("門伏吟 (值使在本宮: all gates at home)")
    if b["shiTarget"] == 10 - b["gateHome"]:
        glob.append("門反吟 (值使在對宮: all gates opposite)")
    if not fa and b["shiRaw"] == 5:
        glob.append(f"值使寄宮 (值使 in 中五, lodged in {TRIGRAM[ji]}{ji}: 「寄宮終非正位」 全書; 符應經 避五)")
    pillarName = p[DRIVER[scope]]
    centerNote = None
    if fa:
        notes = []
        if b["xunPalace"] == 5:
            notes.append(f"旬首 at the center: 值符 天禽, 值使 = the 寄宮 gate {b['zhiShiGate']}, counted from 5 (法竅 is under-specified here: experimental)")
        if b["shiRaw"] == 5:
            notes.append(f"值使 count reached the center: 不入中五, {'逾六 → 乾6' if yang else '逾四 → 巽4'} (法竅 起時奇法)")
        if b["fuTarget"] == 5:
            notes.append(f"值符 star flew into the center; 八神 start from the 寄宮 {TRIGRAM[ji]}{ji}")
        if notes:
            centerNote = "; ".join(notes)
    elif b["shiRaw"] == 5:
        centerNote = "值使 reached the center palace and is lodged in 坤二 (中五寄坤二; validated against 唐頤 figures)" if ji == 2 and center == "kun2" \
            else f"值使 reached the center palace and is lodged in {TRIGRAM[ji]}{ji} ({CENTER_LABEL[center]})"
    # 年命 = 本命 + 行年 (全書 遁甲神機賦 p.22; 張志春 開悟 p.115)
    nianMing = None
    birthYear = _opt(o, "birthYear")
    if birthYear is not UNDEF:
        cy = calendarFromJd(jdUt)["year"]
        chartYear = cy if MOD(cy - 4, 60) == p["yearIdx"] else cy - 1
        male = o.get("male")
        age, bIdx, sgn = chartYear - birthYear + 1, MOD(birthYear - 4, 60), (1 if male else -1)
        if age < 1:
            raise ValueError("--birth-year is after the chart's year")

        def locate(idx):
            stem = STEMS[idx % 10]
            sym = XUN_YI[math.floor(idx / 10)] if stem == "甲" else stem
            br = BRANCHES[idx % 12]
            return {"ganzhi": gz(idx), "symbol": sym, "heavenPalaces": [q["palace"] for q in palaces if q["heavenStem"] == sym or q.get("extraHeavenStem") == sym],
                    "branchPalace": BRANCH_PALACE[br]}
        fixedStart = 2 if male else 8
        xunStart = fixedStart + 10 * math.floor(bIdx / 10)
        x1 = {"rule": "全書: 男 1歲 丙寅 順, 女 1歲 壬申 逆 (張志春 method 1)"}
        x1.update(locate(MOD(fixedStart + sgn * (age - 1), 60)))
        x2 = {"rule": "張志春 method 2: start by the birth 旬 (甲子旬 丙寅/壬申, 甲戌旬 丙子/壬午 …), 男順女逆"}
        x2.update(locate(MOD(xunStart + sgn * (age - 1), 60)))
        nianMing = {
            "birthYear": birthYear, "sex": "male" if male else "female", "nominalAge": age, "chartYear": chartYear,
            "benMing": locate(bIdx),
            "xingNian": [x1, x2],
            "note": "symbol = the stem looked up on the 天盤 (甲 → its 旬首儀); 虛歲 counted from the 立春 year of the chart; 行年 is a secondary marker (method.md §3.3)",
        }
    out = {"input": info}
    if scope != "hour":
        out["scope"] = f"{SCOPE_ZH[scope]}奇門 (符 follows the {DRIVER[scope]} stem, 使 the {DRIVER[scope]} branch: {pillarName})"
    out["pillars"] = {"year": p["year"], "month": p["month"], "day": p["day"], "hour": p["hour"]}
    juo = {"dun": "陽遁" if yang else "陰遁", "number": ju}
    juo.update(meta)
    out["ju"] = juo
    out["plate"] = "飛盤 (唐頤 九神 naming; board = 轉盤)" if plate == "fei" else "法竅飛盤 (飛宮: 九星 fly in 洛書 order incl. 中五; 八門 skip 中五; 八神 by 卦位)" if fa else "轉盤"
    if _opt(o, "center") or fa:
        out["center"] = {"rule": CENTER_LABEL[center], "palace": ji}
    out["xunShou"] = gz(xun * 10) + b["xunYi"]
    if scope == "hour":
        out["voids"] = {"hour": voids, "day": dayVoids}
    else:
        vd = {}
        vd[DRIVER[scope]] = voids
        vd["day"] = dayVoids
        out["voids"] = vd
    out["horse"] = horse
    out["zhiFu"] = {"star": b["zhiFuStar"], "palace": b["fuTarget"], "homePalace": b["xunPalace"]}
    zs = {"gate": b["zhiShiGate"], "palace": b["shiTarget"]}
    if hidden:
        zs["hiddenStem"] = b["earth"][GATE_HOME_PALACE[b["zhiShiGate"]]]
    out["zhiShi"] = zs
    out["globalPatterns"] = glob
    if nianMing:
        out["nianMing"] = nianMing
    out["palaces"] = palaces
    out["layout"] = "Luo Shu grid (south at top): [4 9 2] / [3 5 7] / [8 1 6]"
    if centerNote:
        out["centerNote"] = centerNote
    if hidden:
        out["hiddenStemNote"] = "暗干 (法竅 論暗干): each gate carries the 地盤 stem of its home palace (休1 死2 傷3 杜4 開6 驚7 生8 景9); only 暗庚 and 暗奇 under the main star's gate are read. 經典/秘笈 call it 飛干 (method.md §8, §19)"
    if yg:
        if yg["fuYin"]:
            out["yinGanNote"] = (f"隱干 伏吟 (李羽宸 第九節): the 引干 would repeat the 天/地盤 {hfor} of the 值使宮 {TRIGRAM[b['shiTarget']]}{b['shiTarget']}, so it starts at 中五 "
                                 f"(寄{TRIGRAM[ji]}{ji}) with {hfor} and 戊己庚辛壬癸丁丙乙 fly {'陽順 5→6→7→8→9→1→2→3→4' if yang else '陰逆 5→4→3→2→1→9→8→7→6'} (paipan-rules §6.3)")
        else:
            hz = f"甲 (旬首儀 {hfor})" if b["hourStem"] == "甲" else hfor
            out["yinGanNote"] = (f"隱干 (陰盤 引干; 李羽宸 第九節, 李聖湘 第十節): 時干 {hz} on the 值使宮 {TRIGRAM[b['shiTarget']]}{b['shiTarget']}, then the other 天盤 stems "
                                 f"clockwise in their 天盤 ring order; the 中五 stem moves with its partner as one unit (paipan-rules §6.3)")
    return out


# ------------------------------------------------------------------ 擇時擇方 scan (qimen-dunjia/references/timing-selection.md)
PURPOSE_GATE = {"travel": "開門", "business": "開門", "job": "開門", "request": "休門", "romance": "休門", "money": "生門", "move": "生門", "exam": "景門", "publicity": "景門",
                "contract": "景門", "hide": "杜門", "debt": "傷門", "competition": "傷門", "legal": "驚門", "general": ""}
ACTIVE = {"travel", "business", "job", "exam", "legal", "debt", "competition", "move", "publicity"}
TACTIC = {"travel": ["九天"], "business": ["九天"], "publicity": ["九天"], "hide": ["太陰", "九地"], "romance": ["六合"], "request": ["值符"], "move": ["九地"]}
SEVERE = {"庚癸": "大格", "庚己": "刑格", "庚丙": "太白入熒", "丙庚": "熒入太白", "乙辛": "青龍逃走", "辛乙": "白虎猖狂", "丁癸": "朱雀投江", "癸丁": "螣蛇夭矯"}
GEN = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
MONTH_EL = ["水", "土", "木", "木", "土", "火", "火", "土", "金", "金", "土", "水"]  # by month branch
YUNU = ["庚午", "己卯", "戊子", "丁酉", "丙午", "乙卯"]
PURPOSES = list(PURPOSE_GATE.keys())
FACTORS = ["hourstem", "qigong", "guxu", "shike", "jigong"]
SHIJIA = {"甲": "一開一闔", "乙": "與神俱出", "丙": "萬兵莫往", "丁": "出幽入冥", "戊": "乘龍萬里", "己": "如神所使", "庚": "抱木而行", "辛": "行逢死人", "壬": "為吏所禁", "癸": "眾人莫視"}
OUTWARD = {"travel", "job", "exam", "business", "money", "move", "romance"}


def _incl(s, x):
    """JS String.prototype.includes for a (possibly empty) search string."""
    return x in s


def hourStemFit(stem, purpose, zhiFuStar):
    tag = f"時加{stem} {SHIJIA[stem]}"
    if _incl("乙丙丁戊", stem):
        return [1, f"{tag} (fits {purpose})"] if purpose in OUTWARD else None
    if stem == "己":
        return [1, f"{tag} (private matters)"] if purpose == "hide" else [-1, f"{tag} (only private matters)"] if purpose in ("publicity", "job", "exam", "romance") else None
    if _incl("庚辛壬", stem):
        return [-1, f"{tag} (avoid {purpose})"] if purpose in ("travel", "job", "exam", "legal", "romance") else None
    if stem == "癸":
        return [1, f"{tag} (hiding)"] if purpose == "hide" else [-1, f"{tag} (withdrawal only)"] if purpose in ACTIVE else None
    if purpose == "hide":
        return None
    return [1, f"{tag}: 陽星 {zhiFuStar} 開"] if zhiFuStar in ("天蓬", "天任", "天沖", "天輔", "天禽") else [-1, f"{tag}: 陰星 {zhiFuStar} 闔"]


QI_PALACE = {
    "乙": {3: [1, "日出扶桑"], 4: [1, "金烏乘風"], 9: [1, "當陽"], 2: [-1, "損日/入墓"], 1: [1, "飲泉"], 8: [1, "步青雲"]},
    "丙": {9: [1, "升殿"], 3: [1, "月入雷門"], 4: [1, "火行風起"], 2: [1, "子居母腹 (slow)"], 6: [-1, "入墓"], 1: [-1, "火入水池"]},
    "丁": {7: [1, "升殿"], 4: [1, "臨帝旺"], 9: [1, "乘旺"], 2: [1, "遊地戶"], 6: [1, "遊天門"], 8: [-1, "遊鬼門/入墓"], 1: [-1, "朱雀投江"]},
}


def OPP_BRANCH(b):
    return BRANCHES[(_idx(BRANCHES, b) + 6) % 12]


XING_TO = [3, 10, 5, 0, 4, 8, 6, 1, 2, 9, 7, 11]
BAD_GATE, GOOD_GATE = ["傷門", "驚門", "死門"], ["開門", "休門", "生門"]


def js_slice_end(n):
    """End index of Array.prototype.slice(0, n) for a JS number n (truncated toward zero; Infinity = all)."""
    if n != n:
        return 0
    if n == math.inf:
        return None
    if n == -math.inf:
        return 0
    return int(n)


def _sgn(n):
    return f"{'+' if n > 0 else ''}{n}"


def qimenSelect(charts, purpose, top, direction=None, dayScope=False, factors=(), person=None):
    """charts: list of {"chart", "jdUt", "clock"}; person: dict (basis, birth?, male, day?, year, birthYear, hourKnown?) or None."""
    out = []
    F = set(factors)
    rejected = 0
    pg = PURPOSE_GATE.get(purpose, "")
    for ch in charts:
        c, jdUt, clock = ch["chart"], ch["jdUt"], ch["clock"]
        hf = []
        hs = 0
        reject = False
        g = " ".join("" if x is None or x is UNDEF else x for x in c["globalPatterns"])
        hour = c["pillars"]["day"] if dayScope else c["pillars"]["hour"]
        hstem = hour[0]
        if dayScope:  # 日家: only the board-level checks apply
            if "伏吟" in g:
                hs -= 2
                hf.append("-2 伏吟 (quiet matters only)")
            if "反吟" in g:
                pp = -1 if purpose == "travel" else -2
                hs += pp
                hf.append(f"{pp} 反吟")
        else:
            if "五不遇時" in g:
                reject = True
                hf.append("R 五不遇時")
            if hour == "癸亥" and c["xunShou"].startswith("甲寅"):
                reject = True
                hf.append("R 天網四張")
            elif hstem == "癸":
                hs -= 1
                hf.append("-1 天網 (六癸時)")
            tianxian, zhongjia = "天顯時格" in g, "仲甲" in g
            txBonus = tianxian and (not zhongjia or purpose == "hide")
            if txBonus:
                hs += 2
                hf.append("+2 天顯時 (仲甲: kept for hide, 利以逃亡)" if zhongjia else "+2 天顯時")
            elif tianxian:
                hf.append("0 刑德在門 (仲甲): no 天顯 bonus, withdrawal only")
            if "孟甲" in g:
                hf.append("0 孟甲 利主 (hold, defend)")
            if "季甲" in g:
                hf.append("0 季甲 利客 (move, act)")
            if "時干入墓" in g:
                hs -= 3
                hf.append("-3 時墓")
            if "伏吟" in g and not txBonus:
                hs -= 2
                hf.append("-2 伏吟 (quiet matters only)")
            if "反吟" in g:
                pp = -1 if purpose == "travel" else -2
                hs += pp
                hf.append(f"{pp} 反吟")
        xunYi = c["xunShou"][2:]
        if JIXING.get(xunYi) == c["zhiFu"]["palace"]:
            hs -= 3
            hf.append("-3 值符擊刑")
        if not dayScope:
            if hour in YUNU and (purpose == "romance" or purpose == "general"):
                hs += 2
                hf.append("+2 玉女守門")
            if (hstem == "甲" or hstem == "丙") and purpose in ACTIVE:
                hs += 1
                hf.append("+1 威德之時")
            yangHour = _incl("甲乙丙丁戊", hstem)
            if purpose in ACTIVE and yangHour:
                hs += 1
                hf.append("+1 五陽時 (active)")
            if purpose == "hide" and not yangHour:
                hs += 1
                hf.append("+1 五陰時 (defensive)")
            if "hourstem" in F:
                r = hourStemFit(hstem, purpose, c["zhiFu"]["star"])
                if r:
                    hs += r[0]
                    hf.append(f"{_sgn(r[0])} {r[1]}")
            if "shike" in F and "時干克日支" in g:
                hs -= 1
                hf.append("-1 時干克日支")
        if "jigong" in F and "值使寄宮" in g:
            hs -= 1
            hf.append("-1 值使寄宮 (避五)")
        if reject:
            rejected += 1
            continue
        # Stage D: the asker's 日干 / 年命 (and 行年) on this board
        ps = 0
        pf = []
        selves = []
        ppal = {}
        if person:
            def padd(n, r):
                nonlocal ps
                ps += n
                pf.append(f"{_sgn(n)} {r}")
            cy = calendarFromJd(jdUt)["year"]
            yi, bi = STEMS.index(c["pillars"]["year"][0]), BRANCHES.index(c["pillars"]["year"][1])
            chartYearIdx = MOD(6 * yi - 5 * bi, 60)
            chartYear = cy if MOD(cy - 4, 60) == chartYearIdx else cy - 1
            age = chartYear - person["birthYear"] + 1
            roles = ([["日干", person["day"]]] if person.get("day") is not None else []) + [["年命", person["year"]]]
            if age >= 1:
                roles.append(["行年", MOD((2 if person["male"] else 8) + (1 if person["male"] else -1) * (age - 1), 60)])
            for role, idx in roles:
                sym = XUN_YI[math.floor(idx / 10)] if idx % 10 == 0 else STEMS[idx % 10]
                q = next((x for x in c["palaces"] if x["palace"] != 5 and (x["heavenStem"] == sym or x.get("extraHeavenStem") == sym)), None)
                if not q:
                    continue
                ppal[role] = q["palace"]
                tag = f"{role} {gz(idx)}{'(' + sym + ')' if sym != STEMS[idx % 10] else ''}@{q['trigram']}{q['palace']}"
                major = role != "行年"
                if "旬空" in q["flags"]:
                    padd(-2 if major else -1, f"{tag} 空亡")
                if TOMB.get(sym) == q["palace"]:
                    padd(-2 if major else -1, f"{tag} 入墓")
                if not major:
                    continue
                xt = XING_TO[idx % 12]
                if BRANCHES[xt] in q["branches"]:
                    padd(-2, f"{tag} 擊刑 ({BRANCHES[idx % 12]}刑{BRANCHES[xt]})")
                if "門迫" in q["flags"]:
                    padd(-1, f"{tag} 門迫")
                if q["gate"] in GOOD_GATE:
                    padd(1, f"{tag} 吉門 {q['gate']}")
                if q["gate"] in BAD_GATE:
                    padd(-1, f"{tag} 凶門 {q['gate']}")
                if role == "日干" and q["deity"] in ("白虎", "螣蛇", "玄武"):
                    padd(-1, f"{tag} 凶神 {q['deity']} (李羽宸)")
                selves.append({"role": role, "palace": q, "w": [2, -3] if role == "日干" else [1, -2]})
        monthEl = MONTH_EL[BRANCHES.index(c["pillars"]["month"][1])]
        gu = c["voids"]["day"] if dayScope else c["voids"]["hour"]
        xu = [OPP_BRANCH(x) for x in gu]
        guxu = "guxu" in F and purpose == "competition"
        best = []
        for p in c["palaces"]:
            if p["palace"] == 5 or (direction and p["palace"] != direction):
                continue
            ex = []
            if "旬空" in p["flags"]:
                ex.append("空亡")
            if "門迫" in p["flags"]:
                ex.append("門迫")
            if any(f.endswith("擊刑") for f in p["flags"]):
                ex.append("擊刑")
            heavens = [x for x in [p["heavenStem"], p.get("extraHeavenStem")] if x]
            qi = [s for s in heavens if _incl("乙丙丁", s)]
            if qi and all(f"{s}入墓" in p["flags"] for s in qi):
                ex.append("三奇入墓")
            for h in heavens:
                sv = SEVERE.get(h + p["earthStem"])
                if sv:
                    ex.append(sv)
            if p["heavenStem"] == "庚" and p["earthStem"] == xunYi:
                ex.append("伏宮格")
            if p["heavenStem"] == xunYi and p["earthStem"] == "庚":
                ex.append("飛宮格")
            if ex:
                continue
            if any(KE[p["element"]] == x["palace"]["element"] and p["gate"] in BAD_GATE for x in selves):
                continue
            s = 0
            why = []

            def add(n, r):
                nonlocal s
                s += n
                why.append(f"{_sgn(n)} {r}")
            for x in selves:
                at = f"{x['role']}宮 ({x['palace']['trigram']}{x['palace']['palace']})"
                if GEN[p["element"]] == x["palace"]["element"]:
                    add(x["w"][0], f"宮生{at}")
                elif p["element"] == x["palace"]["element"]:
                    add(x["w"][0], f"比和{at}")
                elif KE[p["element"]] == x["palace"]["element"]:
                    add(x["w"][1], f"宮克{at}")
            gate = p["gate"]
            if gate in ("開門", "休門", "生門"):
                add(4, f"吉門 {gate}")
            elif gate == pg:
                add(3, f"purpose gate {gate}")
            elif gate in ("傷門", "驚門", "死門"):
                add(-4, f"凶門 {gate}")
            if qi:
                add(2, f"三奇 {''.join(qi)}")
            ge = 0
            if "戊" in heavens and p["earthStem"] == "丙":
                ge += 2
            if "丙" in heavens and p["earthStem"] == "戊":
                ge += 2
            if ge:
                add(min(4, ge), "青龍返首" if ge and "戊" in heavens else "飛鳥跌穴")
            good = p["deity"] in ("太陰", "六合", "九地", "九天", "值符")
            bad = p["deity"] in ("白虎", "玄武", "螣蛇", "勾陳", "朱雀")
            if good:
                add(1, f"吉神 {p['deity']}")
            if bad:
                add(-1, f"凶神 {p['deity']}")
            if p["deity"] in TACTIC.get(purpose, ()):
                add(1, f"{p['deity']} suits the purpose")
            star = p["star"].replace("(禽)", "", 1)
            if star in ("天心", "天任", "天輔", "天禽"):
                add(1, f"吉星 {star}")
            if star in ("天蓬", "天芮", "天柱"):
                add(-1, f"凶星 {star}")
            gEl = GATE_ELEMENT.get(gate)
            if gEl == monthEl or GEN[monthEl] == gEl:
                add(1, "gate 旺相 (得時)")
            else:
                add(-1, "gate 休囚死")
            if GEN[p["element"]] == gEl:
                add(1, "宮生門 (得地)")
            if KE[p["element"]] == gEl:
                add(-1, "宮克門")
            if "驛馬" in p["flags"] and (purpose == "travel" or purpose == "move"):
                add(1, "驛馬")
            if qi and gate in ("開門", "休門", "生門") and good:
                add(2, "三奇之靈 (奇+吉門+吉神)")
            if "qigong" in F:
                for q in qi:
                    r = QI_PALACE[q].get(p["palace"])
                    if r:
                        add(r[0], f"三奇臨宮 {q}@{p['trigram']} {r[1]}")
            if guxu and any(x in xu for x in p["branches"]):
                add(1, f"背孤擊虛 (face 虛 {''.join(xu)}, back to 孤 {''.join(gu)})")
            best.append({"score": s, "palace": p["palace"], "direction": p["direction"], "trigram": p["trigram"], "gate": gate, "star": p["star"], "deity": p["deity"],
                         "heaven": "".join(heavens), "earth": p["earthStem"], "reasons": why,
                         "recommended": s >= 6 and (gate in ("開門", "休門", "生門") or gate == pg),
                         "mark": "門奇俱得" if qi and gate in ("開門", "休門", "生門") else "得門不得奇" if gate in ("開門", "休門", "生門") else ""})
        best.sort(key=lambda x: -x["score"])
        if not best:
            rejected += 1
            continue
        if dayScope:
            e = {"date": clock, "utc": isoFromJd(jdUt), "day": hour, "ju": f"{c['ju']['dun']}{c['ju']['number']}局", "score": best[0]["score"] + hs + ps, "dayFlags": hf}
        else:
            e = {"time": clock, "utc": isoFromJd(jdUt), "hour": hour, "ju": f"{c['ju']['dun']}{c['ju']['number']}局", "score": best[0]["score"] + hs + ps, "hourFlags": hf}
        if person:
            e["personPalaces"] = ppal
            e["personFlags"] = pf
        e["best"] = best[0:2]
        out.append(e)
    out.sort(key=cmp_to_key(lambda a, b: (b["score"] - a["score"]) or (-1 if a["utc"] < b["utc"] else 1)))
    res = {"purpose": purpose, "purposeGate": pg or "(any 吉門)"}
    if factors:
        res["factors"] = list(factors)
    if person:
        po = {"basis": person["basis"]}
        if person.get("birth"):
            po["birth"] = person["birth"]
        po["sex"] = "male" if person["male"] else "female"
        if person.get("day") is not None:
            d = person["day"]
            po["dayPillar"] = gz(d)
            po["dayStem"] = {"stem": STEMS[d % 10], "symbol": XUN_YI[math.floor(d / 10)] if d % 10 == 0 else STEMS[d % 10]}
        y = person["year"]
        po["yearPillar"] = gz(y)
        po["nianMing"] = {"stem": STEMS[y % 10], "symbol": XUN_YI[math.floor(y / 10)] if y % 10 == 0 else STEMS[y % 10]}
        po["birthYear"] = person["birthYear"]
        po["rules"] = "personPalaces = where the 日干 / 年命 / 行年 (全書: 男1歲丙寅順, 女1歲壬申逆) stand on the 天盤 (甲 → 旬首儀). personFlags (whole candidate): 日干/年命 空亡 -2, 入墓 -2, 擊刑 (own branch's 刑, = 六儀擊刑 for 甲) -2, 門迫 -1, 吉門 +1 / 凶門 -1, 日干 with 白虎/螣蛇/玄武 -1; 行年 空亡/入墓 -1. Direction palaces: 生 or 比和 the 日干宮 +2 (年命宮 +1), 克 it -3 (年命 -2), 克 + 凶門 → excluded (秘笈 占出行 p.31; 李羽宸 p.143; 全書 遁甲神機賦 p.21-22; timing-selection.md §6)"
        if person["basis"] == "--birth-year":
            po["note"] = "no 日干 with --birth-year: give --birth DATE for the day stem"
        elif not person.get("hourKnown"):
            po["note"] = "birth time not given: the day pillar is taken at 12:00 (a birth after 23:00 belongs to the next day)"
        res["person"] = po
    res["evaluated"] = len(charts)
    res["rejected"] = rejected
    res["candidates"] = out[0:js_slice_end(top)]
    res["note"] = ("Heuristic per qimen-dunjia/references/timing-selection.md (Stages B-D); Stage D uses the asker's 日干/年命/行年 above. Directions are bearings from the starting point. Reference only."
                   if person else
                   "Heuristic per qimen-dunjia/references/timing-selection.md (Stages B-C). Personalise with the asker's 日干/年命 palace (Stage D) before recommending; directions are bearings from the starting point.")
    return res
