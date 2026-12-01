# 擇日 (almanac day selection): 建除十二值, 黃道/黑道 十二神, 二十八宿, 沖/煞, 歲破/月破, 四離/四絕, 楊公忌日, 天德/月德/天赦 …,
# a purpose score, and optional personal checks against the asker's 八字. Rules, sources and the scoring: ../../zeri.md.
# Port of ts/src/zeri.ts.
import math
from functools import cmp_to_key
from .calendar import STEMS, BRANCHES, gz, fourPillars, lunarFromDay, termsBetween
from western.core.time import calendarFromJd, localToJdUt
from western.jscompat import js_round, pad_start


def MOD(n, m):
    return n % m


ZERI_PURPOSES = ["general", "marriage", "move", "travel", "opening", "contract", "medical", "construction",
                 "bed", "engagement", "school", "worship", "consecration", "beam", "offspring"]
PURPOSE_ZH = {"general": "諸事", "marriage": "嫁娶", "move": "移徙/入宅", "travel": "出行", "opening": "開市", "contract": "立券/交易", "medical": "求醫/治病", "construction": "動土/修造",
              "bed": "安床", "engagement": "訂盟/納采", "school": "入學", "worship": "祭祀/祈福", "consecration": "開光", "beam": "上樑", "offspring": "求嗣"}
JC = ["建", "除", "滿", "平", "定", "執", "破", "危", "成", "收", "開", "閉"]
JC_FIT = {
    "general": ["", ""], "marriage": ["除定危開", ""], "move": ["除定危", "建"], "travel": ["建定危", "收"], "opening": ["滿成開", "建執收閉"],
    "contract": ["滿危成", "執"], "medical": ["除破成", ""], "construction": ["除定成開", "建滿平收"],
    "bed": ["滿定危", ""], "engagement": ["定危成開", ""], "school": ["除開", ""], "worship": ["定執開", "滿"], "consecration": ["除滿定成開", "閉"], "beam": ["除成", ""], "offspring": ["定開", ""],
}
STAT_ONLY = {
    "bed": "安床", "engagement": "訂盟/納采", "school": "入學 (sparse: listed on at most 10% of days, weak signal)", "worship": "祭祀/祈福",
    "consecration": "開光", "beam": "上樑 (the 動土/修造 rules of construction also apply to the build itself)", "offspring": "求嗣 (a prayer rite; not conception or delivery timing)",
}
GODS = ["青龍", "明堂", "天刑", "朱雀", "金匱", "天德", "白虎", "玉堂", "天牢", "玄武", "司命", "勾陳"]
HUANG = {"青龍", "明堂", "金匱", "天德", "玉堂", "司命"}
GOD_START = [8, 10, 0, 2, 4, 6, 8, 10, 0, 2, 4, 6]
XIU = "角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫"
XIU_FULL = ["角木蛟", "亢金龍", "氐土貉", "房日兔", "心月狐", "尾火虎", "箕水豹", "斗木獬", "牛金牛", "女土蝠", "虛日鼠", "危月燕", "室火豬", "壁水貐",
            "奎木狼", "婁金狗", "胃土雉", "昴日雞", "畢月烏", "觜火猴", "參水猿", "井木犴", "鬼金羊", "柳土獐", "星日馬", "張月鹿", "翼火蛇", "軫水蚓"]
XIU_GOOD = "角房尾箕斗室壁婁胃畢參井張軫"
ANIMALS = ["鼠", "牛", "虎", "兔", "龍", "蛇", "馬", "羊", "猴", "雞", "狗", "豬"]
SHA = ["南", "東", "北", "西"]
TIANDE = [-1, 6, 3, -1, 8, 7, -1, 0, 9, -1, 2, 1]
TIANDE_HE = [-1, 1, 8, -1, 3, 2, -1, 5, 4, -1, 7, 6]
TIANDE_RULES = ["almanac", "yuanhai", "kaoyuan"]
GUA_TD = {0: ["巽", "坤"], 3: ["坤", "巽"], 6: ["乾", "艮"], 9: ["艮", "乾"]}
GUA_BR = {"yuanhai": {"坤": 8, "乾": 11, "巽": 5, "艮": 2}, "kaoyuan": {"坤": 7, "乾": 10, "巽": 4, "艮": 1}}
RULE_ZH = {"yuanhai": "淵海", "kaoyuan": "考原"}
YUEDE, YUEDE_HE, YUEKONG, YIMA, YUESHA = [8, 6, 2, 0], [3, 1, 7, 5], [2, 0, 8, 6], [2, 11, 8, 5], [7, 4, 1, 10]
TIANSHE = [14, 30, 44, 0]
SIFEI = [[56, 57], [48, 59], [50, 51], [42, 53]]
WANGWANG = [10, 1, 2, 5, 8, 11, 3, 6, 9, 0, 4, 7]
GUIJI = [2, 0, 1]
FUDUAN = [10, 7, 12, 9, 6, 3, 0, 25, 22, 19, 16, 13]
STEM_EL, BRANCH_EL = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
EL = ["木", "火", "土", "金", "水"]
TIANYI = [[1, 7], [0, 8], [11, 9], [11, 9], [1, 7], [0, 8], [1, 7], [6, 2], [5, 3], [5, 3]]
LU = [2, 3, 5, 6, 5, 6, 8, 9, 11, 0]
XING2 = [[2, 5], [5, 8], [8, 2], [1, 10], [10, 7], [7, 1], [0, 3]]


def isXing(a, b):
    return (a == b and a in (4, 6, 9, 11)) or any((x == a and y == b) or (x == b and y == a) for x, y in XING2)


HAI = [[0, 7], [1, 6], [2, 5], [3, 4], [8, 11], [9, 10]]


def isHai(a, b):
    return any((x == a and y == b) or (x == b and y == a) for x, y in HAI)


def CHONG_S(a, b):
    return abs(a - b) == 6


def zeriDay(y, m, d, tz, lon, lunarText):
    """Almanac inputs for one local civil date: day pillar of the date, month/year pillar with the 節/立春 counted from the day it falls on."""
    r = localToJdUt(y, m, d, 12, 0, 0, tz, lon)
    noon = r["jdUt"]
    localDay = js_round(noon + r["offsetMinutes"] / 1440)
    nx, nx2 = calendarFromJd(localDay + 1), calendarFromJd(localDay + 2)
    end = localToJdUt(nx["year"], nx["month"], nx["day"], 0, 0, 0, tz, lon)["jdUt"]
    end2 = localToJdUt(nx2["year"], nx2["month"], nx2["day"], 0, 0, 0, tz, lon)["jdUt"]
    pn, pe = fourPillars(noon, localDay, 12), fourPillars(end - 1 / 86400, localDay, 12)
    siLi, siJue = "", ""
    for t in termsBetween(end, end2):
        if t["k"] % 6 == 0:
            siLi = t["name"]  # 春分 夏至 秋分 冬至 fall tomorrow
        if t["k"] % 6 == 3:
            siJue = t["name"]  # 立夏 立秋 立冬 立春
    l = lunarFromDay(localDay)
    return {"localDay": localDay, "date": f"{y}-{pad_start(m, 2, '0')}-{pad_start(d, 2, '0')}", "pillars": {"year": pe["yearIdx"], "month": pe["monthIdx"], "day": pn["dayIdx"]},
            "lunar": {"month": l["month"], "day": l["day"], "leap": l["leap"], "text": lunarText(l["month"], l["day"], l["leap"])}, "siLi": siLi, "siJue": siJue}


def almanac(z, tiande="almanac"):
    """The almanac of a day (no scoring)."""
    mb, yb, di = z["pillars"]["month"] % 12, z["pillars"]["year"] % 12, z["pillars"]["day"]
    ds, db, g = di % 10, di % 12, mb % 4
    season = math.floor(MOD(mb - 2, 12) / 3)
    jc, god, xiu = MOD(db - mb, 12), GODS[MOD(db - GOD_START[mb], 12)], MOD(z["localDay"] + 11, 28)
    good, bad = [], []
    if di == TIANSHE[season]:
        good.append("天赦")
    if ds == TIANDE[mb]:
        good.append("天德")
    if ds == TIANDE_HE[mb]:
        good.append("天德合")
    tdNote, tdVariants = {}, []
    if mb in GUA_TD:
        gua, guaHe = GUA_TD[mb]
        for rule in ("yuanhai", "kaoyuan"):
            for name, gg in (("天德", gua), ("天德合", guaHe)):
                if db != GUA_BR[rule][gg]:
                    continue
                label = f"{name} ({RULE_ZH[rule]}: {gg}→{BRANCHES[db]})"
                if rule == tiande:
                    good.append(name)
                    tdNote[name] = label
                else:
                    tdVariants.append(label)
    if ds == YUEDE[g]:
        good.append("月德")
    if ds == YUEDE_HE[g]:
        good.append("月德合")
    if ds == YUEKONG[g]:
        good.append("月空")
    if db == YIMA[g]:
        good.append("驛馬")
    if db % 4 == g and db != mb:
        good.append("三合")
    if db == MOD(13 - mb, 12):
        good.append("六合")
    if db == MOD(yb + 6, 12):
        bad.append("歲破")
    if jc == 6:
        bad.append("月破")
    if z["siLi"]:
        bad.append("四離")
    if z["siJue"]:
        bad.append("四絕")
    lm, ld = z["lunar"]["month"], z["lunar"]["day"]
    if not z["lunar"]["leap"] and ((ld == 15 - 2 * lm or (lm == 7 and ld == 29)) if lm <= 7 else ld == 43 - 2 * lm):
        bad.append("楊公忌日")
    if di in SIFEI[season]:
        bad.append("四廢")
    if db == WANGWANG[mb]:
        bad.append("往亡")
    if db == GUIJI[mb % 3]:
        bad.append("歸忌")
    if db == MOD(12 - mb, 12):
        bad.append("月厭")
    if db == MOD(18 - mb, 12):
        bad.append("厭對")
    if db == YUESHA[g]:
        bad.append("月煞")
    if FUDUAN[db] == xiu:
        bad.append("伏斷")
    return {"mb": mb, "yb": yb, "ds": ds, "db": db, "jc": jc, "god": god, "xiu": xiu, "good": good, "bad": bad, "tdNote": tdNote, "tdVariants": tdVariants}


def CLOCK(h):
    return "23:00–01:00" if h == 0 else f"{pad_start(2 * h - 1, 2, '0')}:00–{pad_start(2 * h + 1, 2, '0')}:00"


def KE(a, b):
    return MOD(b - a, 5) == 2  # element a 克 element b


def _sgn(n):
    return f"{'+' if n > 0 else ''}{n}"


def zeriSelect(days, purpose, top, person, shichen, tiande="almanac"):
    yi, ji = JC_FIT[purpose]
    out = []
    taiSui = []
    for z in days:
        a = almanac(z, tiande)
        score, rejected, reasons = 0, False, []

        def add(n, r):
            nonlocal score
            score += n
            reasons.append(f"{_sgn(n)} {r}")

        def R(r):
            nonlocal rejected
            rejected = True
            reasons.append(f"R {r}")

        def has(s):
            return s in a["bad"] or s in a["good"]
        if has("歲破"):
            R(f"歲破 (day branch {BRANCHES[a['db']]} 沖 the 太歲 {BRANCHES[a['yb']]})")
        if has("月破") and purpose != "medical":
            R("月破 (破日; 諸事不宜)")
        if has("四離"):
            R(f"四離 (eve of {z['siLi']})")
        if has("四絕"):
            R(f"四絕 (eve of {z['siJue']})")
        jcs = JC[a["jc"]]
        if jcs in yi:
            add(2, f"建除 {jcs} 宜{PURPOSE_ZH[purpose]}")
        if jcs in ji:
            add(-3, f"建除 {jcs} 忌{PURPOSE_ZH[purpose]}")
        if purpose == "travel":
            tg = GODS[a["jc"]]
            if tg in HUANG:
                add(1, f"{jcs}為{tg} 黃道 (出行歌訣)")
            else:
                add(-1, f"{jcs}為{tg} 黑道 (出行歌訣)")
        if a["god"] in HUANG:
            add(1, f"黃道 {a['god']}")
        else:
            add(-1, f"黑道 {a['god']}")
        if XIU[a["xiu"]] in XIU_GOOD:
            add(1, f"{XIU[a['xiu']]}宿 吉")
        else:
            add(-1, f"{XIU[a['xiu']]}宿 凶")
        if has("天赦"):
            add(2, "天赦")
        if has("天德"):
            add(2, a["tdNote"].get("天德", "天德"))
        if has("月德"):
            add(2, "月德")
        if has("天德合"):
            add(1, a["tdNote"].get("天德合", "天德合"))
        for v in a["tdVariants"]:
            reasons.append(f"0 {v}: not scored under --tiande {tiande} (zeri.md §2)")
        if has("月德合"):
            add(1, "月德合")
        if has("月空"):
            add(1, "月空")
        if has("驛馬") and (purpose == "travel" or purpose == "move"):
            add(1, "驛馬")
        if has("三合") and (purpose == "marriage" or purpose == "contract"):
            add(1, "三合 (day + month branch)")
        if has("六合") and (purpose == "marriage" or purpose == "contract"):
            add(1, "六合 (day + month branch)")
        if has("楊公忌日"):
            add(-2, "楊公忌日")
        if has("四廢"):
            add(-2, "四廢 (作事無成)")
        if has("往亡") and purpose in ("travel", "move", "marriage"):
            add(-2, "往亡")
        if has("歸忌") and (purpose == "travel" or purpose == "move"):
            add(-1, "歸忌")
        if has("月厭"):
            add(-3 if purpose == "marriage" else -1, "月厭")
        if has("厭對") and purpose == "marriage":
            add(-2, "厭對")
        if has("月煞"):
            add(-1, "月煞")
        if has("伏斷"):
            add(-2 if purpose in ("travel", "marriage", "construction") else -1, "伏斷")
        personFlags = None
        if person:
            personFlags = []
            ps = 0

            def pa(n, r):
                nonlocal ps
                ps += n
                personFlags.append(f"{_sgn(n)} {r}")
            P = person["pillars"]
            pyb, pdb, pds, pys = P["year"] % 12, P["day"] % 12, P["day"] % 10, P["year"] % 10
            for nm, b, s in (("年支", pyb, pys), ("日支", pdb, pds)):
                if a["db"] == MOD(b + 6, 12):
                    pa(-3, f"日沖{nm} {BRANCHES[b]}")
                    if CHONG_S(a["ds"], s):
                        pa(-2, f"天剋地沖 {nm[0:1]}柱 {gz(P['year'] if nm == '年支' else P['day'])}")
                if isXing(a["db"], b):
                    pa(-1, f"日刑{nm} {BRANCHES[b]}")
                if isHai(a["db"], b):
                    pa(-1, f"日害{nm} {BRANCHES[b]}")
                if a["db"] == MOD(13 - b, 12):
                    pa(1, f"日合{nm} {BRANCHES[b]} (六合)")
                if a["db"] % 4 == b % 4 and a["db"] != b:
                    pa(1, f"日合{nm} {BRANCHES[b]} (三合)")
            if len(person["favourable"]):
                se, be = EL[STEM_EL[a["ds"]]], EL[BRANCH_EL[a["db"]]]
                if se == person["favourable"][0]:
                    pa(2, f"日干 {STEMS[a['ds']]}{se} = 用神 (扶抑)")
                elif se in person["favourable"]:
                    pa(1, f"日干 {STEMS[a['ds']]}{se} = 喜神 (扶抑)")
                elif se in person["unfavourable"]:
                    pa(-1, f"日干 {STEMS[a['ds']]}{se} = 忌神 (扶抑)")
                if be in person["favourable"]:
                    pa(1, f"日支 {BRANCHES[a['db']]}{be} = 喜用")
                elif be in person["unfavourable"]:
                    pa(-1, f"日支 {BRANCHES[a['db']]}{be} = 忌神")
            if a["db"] in TIANYI[pds]:
                pa(1, f"天乙貴人日 ({STEMS[pds]} → {BRANCHES[a['db']]})")
            if LU[pds] == a["db"]:
                pa(1, f"祿日 ({STEMS[pds]}祿在{BRANCHES[a['db']]})")
            score += ps
            ty = gz(z["pillars"]["year"])
            if not any(t["year"] == ty for t in taiSui):
                rel = "值太歲" if pyb == a["yb"] else "沖太歲" if pyb == MOD(a["yb"] + 6, 12) else "刑太歲" if isXing(pyb, a["yb"]) else "害太歲" if isHai(pyb, a["yb"]) else "none"
                taiSui.append({"year": ty, "branch": BRANCHES[a["yb"]], "relation": rel})
        goodHours = None
        if shichen:
            goodHours = []
            for h in range(12):
                hs, hg = ((a["ds"] % 5) * 2 + h) % 10, GODS[MOD(h - GOD_START[a["db"]], 12)]
                if hg not in HUANG or h == MOD(a["db"] + 6, 12):
                    continue  # 黃道 hours; skip the hour that 沖 the day (日破時)
                if KE(STEM_EL[hs], STEM_EL[a["ds"]]) and hs % 2 == a["ds"] % 2:
                    continue  # 五不遇時
                if person and (h == MOD(person["pillars"]["year"] % 12 + 6, 12) or h == MOD(person["pillars"]["day"] % 12 + 6, 12)):
                    continue
                goodHours.append({"branch": BRANCHES[h] + "時", "ganzhi": STEMS[hs] + BRANCHES[h], "clock": CLOCK(h), "god": hg})
        rating = "忌" if rejected else "吉" if score >= 3 else "凶" if score <= -2 else "平"
        cs, cb = MOD(a["ds"] + 4, 10), MOD(a["db"] + 6, 12)
        obj = {
            "date": z["date"], "lunar": z["lunar"]["text"], "pillars": {"year": gz(z["pillars"]["year"]), "month": gz(z["pillars"]["month"]), "day": gz(z["pillars"]["day"])},
            "jianchu": jcs, "huangdao": {"god": a["god"], "type": "黃道" if a["god"] in HUANG else "黑道"},
            "xiu": {"name": XIU[a["xiu"]], "full": XIU_FULL[a["xiu"]], "luck": "吉" if XIU[a["xiu"]] in XIU_GOOD else "凶"},
            "chong": {"ganzhi": STEMS[cs] + BRANCHES[cb], "animal": ANIMALS[cb]}, "sha": SHA[a["db"] % 4],
            "spirits": {"good": a["good"], "bad": a["bad"]}, "score": score, "rating": rating, "rejected": rejected, "reasons": reasons,
        }
        if personFlags is not None:
            obj["personFlags"] = personFlags
        if goodHours is not None:
            obj["goodHours"] = goodHours
        out.append({"rejected": rejected, "score": score, "date": z["date"], "obj": obj})

    def cmp(x, y):
        r = 0 if x["rejected"] == y["rejected"] else 1 if x["rejected"] else -1
        if r:
            return r
        r = y["score"] - x["score"]
        if r:
            return r
        return -1 if x["date"] < y["date"] else 1
    out.sort(key=cmp_to_key(cmp))
    res = {"purpose": purpose, "purposeZh": PURPOSE_ZH[purpose], "tiande": tiande, "jianchuFit": {"yi": list(yi), "ji": list(ji)}}
    if purpose in STAT_ONLY:
        res["purposeNote"] = f"{STAT_ONLY[purpose]}: 建除 fit derived from lunar-javascript 宜/忌 statistics only; not from any book in the library (zeri.md §3.1)"
    if person:
        pp = person["pillars"]
        pl = {"year": gz(pp["year"]), "month": gz(pp["month"]), "day": gz(pp["day"])}
        if pp.get("hour") is not None:
            pl["hour"] = gz(pp["hour"])
        res["person"] = {"birth": person["birth"], "sex": "male" if person["male"] else "female", "pillars": pl,
                         "dayMaster": STEMS[pp["day"] % 10], "usefulElements": {"verdict": person["fuyiVerdict"], "favourable": person["favourable"], "unfavourable": person["unfavourable"],
                                                                                "basis": "扶抑 用神 candidates of the engine's bazi (usefulGodCandidates.fuyi)"},
                         "tianYi": "".join(BRANCHES[b] for b in TIANYI[pp["day"] % 10]), "lu": BRANCHES[LU[pp["day"] % 10]], "taiSui": taiSui}
    res["evaluated"] = len(days)
    res["rejected"] = len([x for x in out if x["rejected"]])
    res["days"] = [x["obj"] for x in out[0:top]]
    src = {
        "jianchu": "建除十二值 sequence: 奇門遁甲全書 p.28, 秘笈大全 p.61 (counted from the 月建 to the day branch; the 節 day takes the new month)",
        "huangdao": "黃道/黑道 十二神: 秘笈大全 卷二十 黃黑道日時 p.74 (days and hours); 出行歌訣 建除→十二神: 秘笈 p.81",
        "xiu": "二十八宿 值日: seven-day cycle (房虛昴星 = Sunday), names 秘笈 p.58; 吉/凶 per the 通書 tradition as in lunar-javascript (no library source)",
        "spirits": "天德/月德/月德合: 淵海子平 pp.50-53; 天德合/月空/月厭/月煞/天赦: 三命通會 卷三; 天赦/四廢: 淵海; 月厭/厭對: 秘笈 p.24; 伏斷: 秘笈 p.73; 四離/四絕: 紫微斗數案例 p.6; 歲破: 李羽宸 陰盤 p.143 (不選與太歲相沖的日子); 往亡/歸忌 named in 秘笈 p.97, rules and 驛馬/三合/六合 day rules from the 協紀辨方 tradition (validated with lunar-javascript); 楊公忌日: folk almanac rule, no library source",
        "purposeFit": "建除 宜/忌 by purpose: a rule-based summary of the 協紀辨方 宜忌 tables as encoded by lunar-javascript (not a book in the library; zeri.md §3). The full 宜忌 lists need 協紀辨方's large lookup tables and are not reproduced",
    }
    if person:
        src["person"] = "日沖/刑/害/合 年支·日支: 李羽宸 陰盤 p.143 (年命不能與四綱年月日時相刑克); 三命通會 (日時與太歲刑沖); 用神: bazi usefulGodCandidates (扶抑); 天乙貴人/祿: 淵海 / 陸致極 表7.4"
    res["sources"] = src
    res["note"] = "Reference only. Almanac lore ranks days; it does not guarantee outcomes, and medical, legal and safety decisions come first. Burial/funeral dates are not scored (no library source); see fortune-telling/shared/zeri.md."
    return res


def hourGods(dayBranch):
    """黃道/黑道 god of each 時辰 子..亥 of a day (秘笈 p.74; tests and the oracle comparison)."""
    return [GODS[MOD(h - GOD_START[dayBranch], 12)] for h in range(12)]


ALMANAC_NAMES = {"JC": JC, "XIU": XIU, "ANIMALS": ANIMALS, "SHA": SHA}
