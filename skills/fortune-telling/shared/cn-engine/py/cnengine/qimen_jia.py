# 奇門遁甲 extensions: 年家/月家/日家 局 rules, 中五 寄宮 variants, and the 法竅 真飛盤 (飛宮) board.
# Rules and book citations: qimen-dunjia/references/paipan-rules.md §4.6, §5.3 and §7.  Port of ts/src/qimen_jia.ts.
import math
from western.jscompat import UNDEF


def MOD(n, m):
    return n % m


# 寄四維 by season (法竅 論寄宮): 立春 → 艮8 (生門), 立夏 → 巽4 (杜門), 立秋 → 坤2 (死門), 立冬 → 乾6 (開門).
SIWEI = {}
for _p, _ts in ((8, "立春 雨水 驚蟄 春分 清明 穀雨"), (4, "立夏 小滿 芒種 夏至 小暑 大暑"), (2, "立秋 處暑 白露 秋分 寒露 霜降"), (6, "立冬 小雪 大雪 冬至 小寒 大寒")):
    for _t in _ts.split(" "):
        SIWEI[_t] = _p


def jiPalace(center, yang, term):
    """Palace that hosts the 中五 (寄宮) under a center rule; `term` = the solar term in force at the moment."""
    return SIWEI.get(term, UNDEF) if center == "siwei" else (8 if yang else 2) if center == "gen-kun" else 2


CENTER_LABEL = {"kun2": "寄坤二 (both 遁)", "gen-kun": "陽遁寄艮八 / 陰遁寄坤二", "siwei": "寄四維 by season (立春艮 立夏巽 立秋坤 立冬乾; 法竅 論寄宮)"}

TERM_SEQ = ["冬至", "小寒", "大寒", "立春", "雨水", "驚蟄", "春分", "清明", "穀雨", "立夏", "小滿", "芒種", "夏至", "小暑", "大暑", "立秋", "處暑", "白露", "秋分", "寒露", "霜降", "立冬", "小雪", "大雪"]
YUAN = ["上元", "中元", "下元"]


def juYear(year):
    """年家: always 陰遁; 60-year 元 from 1864 甲子 (上元 陰1, 1924 中元 陰4, 1984 下元 陰7). `year` = 立春 year."""
    y = math.floor(MOD(year - 1864, 180) / 60)
    return {"yang": False, "ju": [1, 4, 7][y], "yuan": YUAN[y], "rule": "年家三元: 1864/1924/1984 甲子 → 陰1/陰4/陰7 (全書; 法竅 論年奇法)"}


def juMonth(lichunYear, monthBranch, monthIdx, rule):
    """月家: always 陰遁; a 元 = 60 months from a 甲子 month, labelled by the 甲/己 year that follows."""
    abs_ = lichunYear * 12 + MOD(monthBranch - 2, 12)  # months counted from 寅 of the 立春 year
    blockYear = math.floor((abs_ - monthIdx) / 12) + 1  # the 甲子 month is 子 of the year before the 甲/己 year
    b = MOD(blockYear - 4, 12)
    g = 0 if b in (0, 3, 6, 9) else 1 if b in (2, 5, 8, 11) else 2  # 仲 孟 季
    T = {
        "fajiao": [[1, 4, 7], ["上元", "中元", "下元"], "法竅 論月奇法: 子午卯酉 → 陰1, 寅申巳亥 → 陰4, 辰戌丑未 → 陰7"],
        "quanshu": [[7, 1, 4], ["中元", "上元", "下元"], "全書 月家奇門: 甲己 year on 四孟 → 陰1, 四仲 → 陰7, 四季 → 陰4"],
        "tangyi": [[4, 1, 7], ["中元", "上元", "下元"], "唐頤 吉凶: 四孟 → 陰1, 四仲 → 陰4, 四季 → 陰7"],
    }
    ju, yn, label = T[rule]
    return {"yang": False, "ju": ju[g], "yuan": yn[g], "blockYear": blockYear, "rule": label}


def juDay(term):
    """日家 (法竅 論日奇法): 冬至 → 陽遁 1/7/4, 夏至 → 陰遁 9/3/6; one 元 = 4 terms (~60 days), switched at the term (拆補)."""
    s = TERM_SEQ.index(term) if term in TERM_SEQ else -1
    yang = s < 12
    g = math.floor((s % 12 if s >= 0 else -((-s) % 12)) / 4)
    return {"yang": yang, "ju": ([1, 7, 4] if yang else [9, 3, 6])[g], "yuan": YUAN[g], "rule": "法竅 論日奇法: 冬至/雨水/穀雨 → 陽1/7/4, 夏至/處暑/霜降 → 陰9/3/6 (元 = 4 terms, switched at the term)"}


STAR_HOME = ["", "天蓬", "天芮", "天沖", "天輔", "天禽", "天心", "天柱", "天任", "天英"]
GATE_HOME = ["", "休門", "死門", "傷門", "杜門", "", "開門", "驚門", "生門", "景門"]
RING = [1, 8, 3, 4, 9, 2, 7, 6]  # 坎艮震巽離坤兌乾: 八神 path
OUTER = [1, 2, 3, 4, 6, 7, 8, 9]  # numeric order without 5: 八門 ring of the flying plate
DEI_YANG = ["值符", "螣蛇", "太陰", "六合", "勾陳", "朱雀", "九地", "九天"]
DEI_YIN = ["值符", "螣蛇", "太陰", "六合", "白虎", "玄武", "九地", "九天"]


def _idx(a, v):
    return a.index(v) if v in a else -1


def fajiaoBoard(yang, earth, xunYi, stemFor, k, ji):
    """法竅 真飛盤 (錫孟樨《奇門法竅》): see qimen_jia.ts."""
    fuHome, luo, step = _idx(earth, xunYi), _idx(earth, stemFor), (1 if yang else -1)
    star, heaven = [""] * 10, [""] * 10
    for h in range(1, 10):
        to = MOD(h - 1 + luo - fuHome, 9) + 1
        star[to] = STAR_HOME[h]
        heaven[to] = earth[h]
    shiRaw = MOD(fuHome - 1 + step * k, 9) + 1
    shi = (6 if yang else 4) if shiRaw == 5 else shiRaw
    gateHome = ji if fuHome == 5 else fuHome
    gs, gate = _idx(OUTER, shi) - _idx(OUTER, gateHome), [""] * 10
    for i in range(8):
        gate[OUTER[MOD(i + gs, 8)]] = GATE_HOME[OUTER[i]]
    deity, names, di = [""] * 10, (DEI_YANG if yang else DEI_YIN), _idx(RING, ji if luo == 5 else luo)
    for i in range(8):
        deity[RING[MOD(di + step * i, 8)]] = names[i]
    return {"star": star, "heaven": heaven, "gate": gate, "deity": deity, "fuHome": fuHome, "luo": luo, "shi": shi, "shiRaw": shiRaw, "gateHome": gateHome, "zhiShiGate": GATE_HOME[gateHome]}


YI_QI = ["戊", "己", "庚", "辛", "壬", "癸", "丁", "丙", "乙"]


def yinGanBoard(yang, earth, heaven, extraHeaven, qinPalace, hfor, shi, ji):
    """陰盤 隱干 (引干; 李羽宸 第九節, 李聖湘 第十節; paipan-rules.md §6.3) on a 轉盤 board (see qimen_jia.ts)."""
    stem, extra = [""] * 10, [""] * 10
    frm = next((i for i, q in enumerate(RING) if heaven[q] == hfor or (q == qinPalace and extraHeaven == hfor)), -1)
    d = _idx(RING, shi) - frm
    fuYin = d == 0 and heaven[shi] == earth[shi]
    if fuYin:
        s0, step = _idx(YI_QI, hfor), (1 if yang else -1)
        for i in range(9):
            stem[MOD(4 + step * i, 9) + 1] = YI_QI[(s0 + i) % 9]
        extra[ji] = stem[5]
    else:
        for i in range(8):
            src, dst = RING[i], RING[MOD(i + d, 8)]
            stem[dst] = heaven[src]
            if src == qinPalace:
                extra[dst] = extraHeaven
    return {"stem": stem, "extra": extra, "fuYin": fuYin}


def qimenOptions(a, select=False):
    """Validate and collect the 奇門 board options shared by `qimen` and `qimen-select` (bad values are rejected, not defaulted)."""
    def pick(k, allowed, default):
        v = a.get(k, UNDEF)
        if v is UNDEF:
            return default
        if not isinstance(v, str) or v not in allowed:
            raise ValueError(f"--{k} {'|'.join(allowed)}")
        return v
    scope = pick("scope", ["hour", "day"] if select else ["hour", "day", "month", "year"], "hour")
    o = {
        "method": pick("method", ["chaibu", "zhirun", "maoshan"], "chaibu"), "plate": pick("plate", ["zhuan", "fei", "fajiao"], "zhuan"),
        "system": pick("system", ["yang", "yin"], "yang"), "lateZi": bool(a.get("late-zi", False)), "scope": scope,
        "center": UNDEF if "center" not in a else pick("center", ["kun2", "gen-kun", "siwei"], "kun2"),
        "yuejia": UNDEF if "yuejia" not in a else pick("yuejia", ["fajiao", "quanshu", "tangyi"], "fajiao"),
    }
    if scope != "hour" and ("method" in a or "system" in a):
        raise ValueError("--method/--system apply to 時家 (--scope hour) only")
    if o["yuejia"] and scope != "month":
        raise ValueError("--yuejia needs --scope month")
    return o
