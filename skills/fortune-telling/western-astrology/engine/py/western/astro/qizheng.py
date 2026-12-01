# 七政四餘 (Seven Governors and Four Remainders) chart. Port of ts/src/astro/qizheng.ts (same JSON and text).
import math as _m
from ..jscompat import js_round, js_mod, js_str, pad_start
from ..core.ephem import position, earthHelio, lonAt
from ..core.time import ttFromUt, isoFromJd, gmst, julianDay, calendarFromJd
from ..core.math import J2000, LIGHT_TIME_DAYS_PER_AU, norm360, norm180, cosd, sind, atan2d, sph2vec, vec2sph, vadd, vscale, vsub, separation
from ..core.frames import precessEquatorialJ2000ToDate, eqToEcl, eclToEq, meanObliquity, nutation
from ..core.search import nextCrossing


def r4(x): return js_round(x * 10000) / 10000
def r2(x): return js_round(x * 100) / 100
def pmod(a, n): return js_mod(js_mod(a, n) + n, n)


YEAR = 365.24219
DU = 360 / 365.2575

BR = "子丑寅卯辰巳午未申酉戌亥"
ST = "甲乙丙丁戊己庚辛壬癸"
XIU = "角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫"
CI = ["玄枵", "星紀", "析木", "大火", "壽星", "鶉尾", "鶉火", "鶉首", "實沈", "大梁", "降婁", "娵訾"]
GONGZHU = "土土木火金水日月水金火木"
DUZHU = "木金土日月火水"
PALACES = ["命宮", "財帛", "兄弟", "田宅", "男女", "奴僕", "夫妻", "疾厄", "遷移", "官祿", "福德", "相貌"]
STRONG = [1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0]
XIAN_YEARS = [0, 10, 11, 15, 8, 7, 11, 4.5, 4.5, 4.5, 5, 5]
KEYS = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "rahu", "ketu", "ziqi", "yuebei"]
NAMES = "日月水金火木土羅計炁孛"
FULL = ["太陽", "太陰", "水星", "金星", "火星", "木星", "土星", "羅睺", "計都", "紫炁", "月孛"]
ELEM = "火水水金火木土火土木水"
MEAN_SPEED = [0, 0, 0.9856, 0.9856, 0.524, 0.0831, 0.0335]
GONGJIE = [[0, 9, 2.1309], [11, 11, 12.2615], [10, 14, 1.5996], [9, 16, 3.6378], [8, 18, 7.1759], [7, 21, 9.064],
           [6, 23, 4.0021], [5, 25, 14.8403], [4, 27, 9.2784], [3, 2, 1.1165], [2, 5, 3.1546], [1, 7, 4.0928]]
LT_WIDTH = [640, 636, 1070, 292, 495, 911, 536, 1434, 460, 701, 598, 1204, 941, 797, 691, 778, 750, 543, 913, 59, 636, 1828, 274, 1019, 506, 1083, 1019, 786]
SHOUSHI_W = [12.10, 9.20, 16.30, 5.60, 6.50, 19.10, 10.40, 25.20, 7.20, 11.35, 8.9575, 15.40, 17.10, 8.60, 16.60, 11.80, 15.60, 11.30, 17.40, 0.05, 11.10, 33.30, 2.20, 13.30, 6.30, 17.25, 18.75, 17.30]
XIU_STARS = [
    # XIU-STARS-BEGIN
    [5056, "alf Vir", 201.298333333, -11.1613888889, -0.041, -0.028, 0.98],
    [5315, "kap Vir", 213.224166667, -10.2736111111, 0.008, 0.14, 4.19],
    [5531, "alf2 Lib", 222.719583333, -16.0416666667, -0.106, -0.067, 2.75],
    [5944, "pi Sco", 239.712916667, -26.1141666667, -0.011, -0.026, 2.89],
    [6084, "sig Sco", 245.297083333, -25.5927777778, -0.01, -0.021, 2.89],
    [6247, "mu1 Sco", 252.9675, -38.0475, -0.011, -0.025, 3.08],
    [6746, "gam2 Sgr", 271.452083333, -30.4241666667, -0.053, -0.185, 2.99],
    [7039, "phi Sgr", 281.414166667, -26.9908333333, 0.053, 0, 3.17],
    [7776, "bet Cap", 305.252916667, -14.7813888889, 0.042, 0.002, 3.08],
    [7950, "eps Aqr", 311.919166667, -9.49583333333, 0.035, -0.034, 3.77],
    [8232, "bet Aqr", 322.889583333, -5.57111111111, 0.021, -0.008, 2.91],
    [8414, "alf Aqr", 331.445833333, -0.319722222222, 0.02, -0.01, 2.96],
    [8781, "alf Peg", 346.190416667, 15.2052777778, 0.063, -0.042, 2.49],
    [39, "gam Peg", 3.30916666667, 15.1836111111, 0.003, -0.012, 2.83],
    [215, "zet And", 11.8345833333, 24.2672222222, -0.1, -0.083, 4.06],
    [553, "bet Ari", 28.66, 20.8080555556, 0.096, -0.111, 2.64],
    [801, "35 Ari", 40.8629166667, 27.7072222222, 0.008, -0.012, 4.66],
    [1142, "17 Tau", 56.21875, 24.1133333333, 0.019, -0.046, 3.7],
    [1409, "eps Tau", 67.1541666667, 19.1802777778, 0.107, -0.038, 3.53],
    [1879, "lam Ori", 83.7845833333, 9.93416666667, 0, -0.006, 3.54],
    [1852, "del Ori", 83.0016666667, -0.299166666667, 0.001, -0.002, 2.23],
    [2286, "mu Gem", 95.74, 22.5136111111, 0.054, -0.111, 2.88],
    [3357, "the Cnc", 127.89875, 18.0944444444, -0.061, -0.058, 5.35],
    [3410, "del Hya", 129.414166667, 5.70361111111, -0.066, -0.007, 4.16],
    [3748, "alf Hya", 141.896666667, -8.65861111111, -0.014, 0.033, 1.98],
    [3903, "ups1 Hya", 147.869583333, -14.8466666667, 0.017, -0.026, 4.12],
    [4287, "alf Crt", 164.94375, -18.2988888889, -0.46, 0.13, 4.08],
    [4662, "gam Crv", 183.951666667, -17.5419444444, -0.161, 0.023, 2.59],
    # XIU-STARS-END
]
HUA_SEQ = "火孛木金土月水炁計羅"
HUA_ROLES = ["天祿", "天暗", "天福", "天耗", "天廕", "天貴", "天刑", "天印", "天囚", "天權"]
HUA_EXTRA = [["天官", "炁水羅計孛火金木月土"], ["生官", "月土炁水羅計孛火金木"], ["傷官", "金木月土炁水羅計孛火"], ["祿元", "木火水日水日水金木土"], ["仁元", "木木火火土土金金水水"]]
STEM_STARS = [["文星", "羅計金火金炁木土日月"], ["魁星", "月日羅計火金水孛炁水"], ["官星", "炁水羅計孛火金木月土"], ["印星", "木日火月土羅金計水孛"],
              ["催官", "金水日羅木炁孛土月計"], ["祿神", "木水計羅土火金炁日月"], ["喜神", "羅計炁水月土金木孛火"], ["科名", "木木火火土土金金水水"]]
STEM_PALACES = [["祿勳", "寅卯巳午巳午申酉亥子"], ["陽刃", "卯辰午未午未酉戌子丑"], ["飛刃", "酉戌子丑子丑卯辰午未"], ["國印", "戌亥丑寅丑寅辰巳未申"],
                ["天乙", "未申酉亥丑子丑寅卯巳"], ["玉堂", "丑子亥酉未申未午巳卯"], ["文昌", "巳午申酉申酉亥戌寅卯"], ["天廚", "巳午子巳午申寅午酉亥"]]
# 文昌 and 爵星 follow the verse (星學大成 卷一); --wenchang table = 張果 卷一's table
WENCHANG_TABLE = "巳午申酉申酉戌亥寅卯"; JUEXING_TABLE = "土水木炁孛木水火火金金水"
BRANCH_STARS = [["爵星", "土水木炁孛木水火土金金火"], ["天馬", "火計水木火計水木火計水木"], ["地驛", "木水金火木水金火木水金火"],
                ["血支", "木土土木火金水日月水金火"], ["血忌", "日土土月木水火金金火水木"], ["產星", "金水木火金水木火金水木火"]]
BRANCH_PALACES = [["驛馬", "寅亥申巳寅亥申巳寅亥申巳"], ["劫殺", "巳寅亥申巳寅亥申巳寅亥申"], ["亡神", "亥申巳寅亥申巳寅亥申巳寅"],
                  ["的殺", "巳丑酉巳丑酉巳丑酉巳丑酉"], ["咸池", "酉午卯子酉午卯子酉午卯子"], ["大殺", "申酉戌巳午未寅卯辰亥子丑"], ["孤辰", "寅寅巳巳巳申申申亥亥亥寅"],
                  ["寡宿", "戌戌丑丑丑辰辰辰未未未戌"], ["六害", "未午巳辰卯寅丑子亥戌酉申"], ["紅鸞", "卯寅丑子亥戌酉申未午巳辰"], ["天喜", "酉申未午巳辰卯寅丑子亥戌"],
                  ["血刃", "戌酉申未午巳辰卯寅丑子亥"], ["地解", "未未申申酉酉戌戌亥亥午午"], ["天哭", "午巳辰卯寅丑子亥戌酉申未"], ["披頭", "辰卯寅丑子亥戌酉申未午巳"],
                  ["黃旛", "辰丑戌未辰丑戌未辰丑戌未"], ["豹尾", "戌未辰丑戌未辰丑戌未辰丑"]]
JIAQIAN = [["太歲", "劍鋒", "伏屍"], ["天空"], ["喪門", "地雌", "地喪", "孝服"], ["貫索", "勾神"], ["官符", "五鬼", "飛符", "年符"], ["死符", "小耗", "月德"],
           ["歲破", "大耗", "闌干"], ["暴敗", "天厄"], ["白虎", "天雄"], ["天德", "絞殺", "卷舌"], ["弔客", "天狗"], ["病符", "驀越"]]
MONTH_PALACES = [["月廉", "申酉戌亥子丑寅卯辰巳午未"], ["月殺", "戌巳午未寅卯辰亥子丑申酉"], ["天耗", "子寅辰午申戌子寅辰午申戌"],
                 ["地耗", "酉亥丑卯巳未酉亥丑卯巳未"], ["月符", "午未申酉戌亥子丑寅卯辰巳"], ["注受", "子亥戌酉戌亥子丑寅卯寅丑"]]
ZHINAN = "日日月月火羅水孛木炁金金"
LU = "寅卯巳午巳午申酉亥子"
GUA = "亥申寅酉子午卯巳亥申"
BR_ELEM = "水土木木土火火土金金土水"
ST_ELEM = "木木火火土土金金水水"
NAYIN = "金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
CHANGSHENG = ["長生", "沐浴", "冠帶", "臨官", "帝旺", "衰", "病", "死", "墓", "絕", "胎", "養"]
CS_START = {"木": 11, "火": 2, "土": 8, "水": 8, "金": 5}
RUYUAN = {"日": "午", "月": "未", "木": "寅亥", "火": "卯戌", "土": "子丑", "金": "辰酉", "水": "巳申"}
RUMIAO = {"土": "丑", "羅": "寅午", "火": "卯", "金": "辰", "計": "巳亥", "水": "午", "孛": "未", "炁": "申", "日": "戌", "月": "戌", "木": "亥"}
CHENGWANG = {"水": "子巳", "火": "丑", "孛": "寅", "土": "卯辰", "羅": "卯", "計": "卯", "日": "巳戌", "金": "午亥", "木": "未亥", "炁": "申", "月": "酉"}
XIGONG = {"日": "寅", "月": "卯", "水": "辰", "金": "巳", "土": "午", "木": "未", "火": "申", "羅": "午", "計": "子", "炁": "戌", "孛": "辰"}
DIANYUAN = {"日": "子午卯酉", "月": "子午卯酉", "土": "子午卯酉", "木": "辰戌丑未", "水": "寅申巳亥", "火": "寅申巳亥", "羅": "卯酉", "計": "卯酉", "孛": "寅申", "炁": "寅申"}
SHIXIAN = {"火": "酉", "水": "戌", "土": "巳", "木": "子", "金": "寅"}
GEN = "木火土金水"
ELEM_STARS = {"木": "木炁", "火": "火羅", "土": "土計", "金": "金", "水": "水孛"}


# ---------------------------------------------------------------- frame
def xiuStarCoords(jdTt):
    yrs = (jdTt - J2000) / 365.25
    eps0 = meanObliquity(jdTt); nut = nutation(jdTt); eps = eps0 + nut["deps"]
    dt = 0.005
    vE = vscale(vsub(earthHelio(jdTt + dt), earthHelio(jdTt - dt)), 1 / (2 * dt))
    lon, ra = [], []
    for _hr, _b, ra0, dec0, pmra, pmdec, _v in XIU_STARS:
        dec1 = dec0 + pmdec * yrs / 3600
        cd = cosd(dec0)
        ra1 = ra0 + (pmra * yrs / 3600) / (cd if cd > 1e-9 else 1e-9)
        eq = precessEquatorialJ2000ToDate(ra1, dec1, jdTt)
        ecl = eqToEcl(eq["ra"], eq["dec"], eps0)
        s = vec2sph(vadd(sph2vec(ecl["lon"], ecl["lat"], 1), vscale(vE, LIGHT_TIME_DAYS_PER_AU)))
        l = norm360(s["lon"] + nut["dpsi"])
        lon.append(l); ra.append(eclToEq(l, s["lat"], eps)["ra"])
    return lon, ra


def fixZui(s):
    w = 0.05 * DU; d = norm180(s[20] - s[19])
    if d < w:
        s[19] = norm360(s[20] - w)


def makeFrame(kind, jdUt):
    gong = [0] * 12
    if kind == "liangtian":
        y = 2000 + (jdUt - J2000) / 365.25
        drift = (y - 1864) * 52 if y <= 1912 else 48 * 52 + (y - 1912) * 50.3
        xiu = [0] * 28
        m = 16163
        for k in range(28):
            i = (6 + k) % 28; xiu[i] = norm360(m / 60 + drift / 3600); m += LT_WIDTH[i]
        for b in range(12):
            gong[b] = 30 * pmod(10 - b, 12)
        return {"kind": kind, "xiu": xiu, "gong": gong}
    if kind == "zheng":
        y = 2000 + (jdUt - J2000) / 365.25
        A = 13.766 + (y - 2000) * 50.29 / 3600
        xiu = [0] * 28
        m = A - 1.5996 * DU
        for k in range(28):
            i = (14 + k) % 28; xiu[i] = norm360(m); m += SHOUSHI_W[i] * DU
        for b, i, off in GONGJIE:
            gong[b] = norm360(xiu[i] + off * DU)
        return {"kind": kind, "xiu": xiu, "gong": gong}
    lon, ra = xiuStarCoords(ttFromUt(jdUt))
    if kind == "tropical":
        xiu = lon[:]; fixZui(xiu)
        for b in range(12):
            gong[b] = 30 * pmod(10 - b, 12)
        return {"kind": kind, "xiu": xiu, "gong": gong}
    xiu = ra[:]; fixZui(xiu)
    for b, i, off in GONGJIE:
        gong[b] = norm360(xiu[i] + off * DU)
    return {"kind": kind, "xiu": xiu, "gong": gong}


def palaceOf(F, x):
    b = 0; bo = 1e9
    for k in range(12):
        o = norm360(x - F["gong"][k])
        if o < bo:
            bo = o; b = k
    width = norm360(F["gong"][(b + 11) % 12] - F["gong"][b])
    return {"b": b, "off": bo, "width": width, "deg": 30 * bo / width}


def xiuOf(F, x):
    i = 0; bo = 1e9
    for k in range(28):
        o = norm360(x - F["xiu"][k])
        if o < bo:
            bo = o; i = k
    return {"i": i, "off": bo, "width": norm360(F["xiu"][(i + 1) % 28] - F["xiu"][i])}


def coordAt(F, b, d): return norm360(F["gong"][b] + d / 30 * norm360(F["gong"][(b + 11) % 12] - F["gong"][b]))
def polarLon(ra, eps): return norm360(atan2d(sind(ra), cosd(ra) * cosd(eps)))


def xiuJson(F, off, i):
    o = {"xiu": XIU[i], "xiuDeg": r4(off)}
    if F["kind"] == "classical" or F["kind"] == "zheng":
        o["xiuDu"] = r4(off / DU)
    return o


def placeJson(F, x, eps):
    p = palaceOf(F, x); q = xiuOf(F, x)
    o = {"palace": BR[p["b"]], "palaceDeg": r4(p["deg"])}
    o.update(xiuJson(F, q["off"], q["i"]))
    if F["kind"] == "classical":
        o["polarLon"] = r4(polarLon(x, eps))
    o["gongZhu"] = GONGZHU[p["b"]]; o["duZhu"] = DUZHU[q["i"] % 7]
    edge = []
    if p["off"] < DU or p["width"] - p["off"] < DU:
        edge.append("palace")
    if q["off"] < DU or q["width"] - q["off"] < DU:
        edge.append("xiu")
    if edge:
        o["edge"] = edge
    return o


# ---------------------------------------------------------------- helpers
def sunLonUt(t): return lonAt("sun", ttFromUt(t))
def lichunJd(y): return nextCrossing(sunLonUt, 315, julianDay(y, 1, 10), 2, 60)
def dateOf(jd): return isoFromJd(jd)[:10]
def huaStar(stem, role): return HUA_SEQ[(role + stem) % 10]
def wuhu(stem, b): return ((stem % 5) * 2 + 2 + pmod(b - 2, 12)) % 10
def mother(e): return GEN[(GEN.index(e) + 4) % 5]
def child(e): return GEN[(GEN.index(e) + 1) % 5]
def killer(e): return GEN[(GEN.index(e) + 3) % 5]
def victim(e): return GEN[(GEN.index(e) + 2) % 5]
def ma(b): return [2, 11, 8, 5][b % 4]


def enYong(star):
    if star == "日":
        return {"star": star, "en": "金水", "nan": "木炁", "chou": None, "yong": None, "note": "日喜金水, 日怕木炁 (星度指南 / 張果 §1.9 version 1); no 仇/用 given for 日"}
    if star == "月":
        return {"star": star, "en": "火羅", "nan": "土計", "chou": None, "yong": None, "note": "月喜火羅, 月怕土計 (星度指南 / 張果 §1.9 version 1); no 仇/用 given for 月"}
    e = ELEM[NAMES.index(star)]
    return {"star": star, "element": e, "en": ELEM_STARS[mother(e)], "nan": ELEM_STARS[killer(e)], "chou": ELEM_STARS[victim(e)], "yong": ELEM_STARS[child(e)]}


def kongWang(yn, mode):
    kStart = yn - (yn % 10) if mode == "jia" else 36 + 10 * (pmod(yn - 36, 60) // 10)
    return (kStart % 12 + 10 + ((yn % 10) % 2)) % 12


def mingBranch(sunB, hb, target=3): return pmod(sunB + target - hb, 12)
def xiaoXian(ming, birthBr, yearBr): return pmod(ming - (yearBr - birthBr), 12)


def derivedStars(ys, ybr, ming, sunB, moonB, day, mbr, hb, ny):
    gua = BR.index(GUA[ys])
    guan = (ming + 3) % 12
    st0 = wuhu(ys, ming); stG = wuhu(ys, guan)
    zhi = (ys + pmod(ming - gua, 12)) % 10
    gqT = sunB if day else moonB
    di = (ys + pmod(gua - ming, 12)) % 10; gq = (ys + pmod(gua - gqT, 12)) % 10
    return [
        {"name": "天元祿", "star": huaStar(st0, 0), "rule": f"五虎遁 命 {ST[st0]}{BR[ming]} → 化祿"},
        {"name": "地元祿", "star": ST_ELEM[di], "rule": f"卦 {BR[gua]} 起 {ST[ys]} 逆數至命 → {ST[di]}"},
        {"name": "人元祿", "star": killer(ST_ELEM[stG]), "rule": f"五虎遁 官祿 {ST[stG]}{BR[guan]} → 尅其干者"},
        {"name": "天經", "star": ST_ELEM[st0], "rule": f"五虎遁 命 {ST[st0]}"},
        {"name": "地緯", "star": BR_ELEM[ming], "rule": f"命 {BR[ming]} 正五行"},
        {"name": "天馬", "star": BR_ELEM[BR.index(LU[stG])], "rule": f"官祿 {ST[stG]} 祿 {LU[stG]} (果老)"},
        {"name": "地驛", "star": BR_ELEM[ma(guan)], "rule": f"官祿 {BR[guan]} 驛馬 {BR[ma(guan)]} (果老)"},
        {"name": "職元", "star": huaStar(zhi, 0), "rule": f"卦 {BR[gua]} 起 {ST[ys]} 順數至命 → {ST[zhi]} 化祿"},
        {"name": "局主", "star": huaStar((zhi + 5) % 10, 0), "rule": f"{ST[zhi]} 合 {ST[(zhi + 5) % 10]} → 化祿"},
        {"name": "卦氣", "palace": LU[gq], "rule": f"卦 {BR[gua]} 起 {ST[ys]} 逆數至{'日' if day else '月'} {BR[gqT]} → {ST[gq]} 祿"},
        {"name": "斗標", "palace": BR[pmod(mbr + hb - 10, 12)], "rule": "戌 加月建 順數至生時"},
        {"name": "祿元", "star": GONGZHU[BR.index(LU[ys])], "rule": f"年干 祿 {LU[ys]} 宮主"},
        {"name": "馬元", "star": GONGZHU[ma(ybr)], "rule": f"年支 驛馬 {BR[ma(ybr)]} 宮主"},
        {"name": "仁元", "star": ST_ELEM[ys], "rule": "年干 五行"},
        {"name": "壽元", "star": ny, "rule": "年 納音"},
        {"name": "令元", "star": BR_ELEM[mbr], "rule": "月建 五行"},
        {"name": "科甲", "star": GONGZHU[(ming + 6) % 12], "rule": "命 對宮 宮主"},
    ]


def qizheng(jdUt, lat, lon, o, year=None):
    jdTt = ttFromUt(jdUt)
    F = makeFrame(o["frame"], jdUt)
    nut = nutation(jdTt); eps = meanObliquity(jdTt) + nut["deps"]
    classical = o["frame"] == "classical"
    P = []
    for b in ("sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"):
        p = position(b, jdUt); P.append({"lon": p["lon"], "lat": p["lat"], "ra": p["ra"], "speed": p["speed"]})
    nd = position("trueNode" if o["node"] == "true" else "meanNode", jdUt)
    north = {"lon": nd["lon"], "lat": 0, "ra": eclToEq(nd["lon"], 0, eps)["ra"], "speed": nd["speed"]}
    sl = norm360(nd["lon"] + 180)
    south = {"lon": sl, "lat": 0, "ra": eclToEq(sl, 0, eps)["ra"], "speed": nd["speed"]}
    if o["nodes"] == "qing":
        P += [north, south]
    else:
        P += [south, north]
    zl = norm360(341.45 + 360 / 10228 * (jdUt - 2435409.75))
    P.append({"lon": zl, "lat": 0, "ra": eclToEq(zl, 0, eps)["ra"], "speed": 360 / 10228})
    ap = position("meanLilith", jdUt)
    P.append({"lon": ap["lon"], "lat": ap["lat"], "ra": ap["ra"], "speed": ap["speed"]})
    coord = (lambda p: p["ra"]) if classical else (lambda p: p["lon"])
    cy = calendarFromJd(jdUt)["year"]
    lc0 = lichunJd(cy)
    yb = cy if jdUt >= lc0 else cy - 1
    L0 = lc0 if yb == cy else lichunJd(yb)
    ys = pmod(yb - 4, 10); ybr = pmod(yb - 4, 12); yn = pmod(yb - 4, 60)
    mf = norm360(P[0]["lon"] - 315) / 30; monthNo = _m.floor(mf) + 1; mbr = (monthNo + 1) % 12
    if o["hourBasis"] == "mean":
        hours = pmod(js_mod(jdUt + 0.5, 1) * 24 + lon / 15, 24)
    else:
        hours = pmod(norm360(gmst(jdUt) + nut["dpsi"] * cosd(eps) + lon - P[0]["ra"]) / 15 + 12, 24)
    hb = _m.floor(pmod(hours + 1, 24) / 2)
    day = 2 <= hb <= 7
    sunP = palaceOf(F, coord(P[0]))
    target = 3
    if o["mingRule"] == "solstice":
        sl0 = P[0]["lon"]
        if 270 <= sl0 < 285:
            target = 4
        elif 90 <= sl0 < 105:
            target = 2
    ming = mingBranch(sunP["b"], hb, target)
    d = sunP["deg"]
    mingX = coordAt(F, ming, d)
    mq = xiuOf(F, mingX)
    moonP = palaceOf(F, coord(P[1])); moonQ = xiuOf(F, coord(P[1]))
    hua = {}
    starHua = [[] for _ in NAMES]
    for r in range(10):
        s = huaStar(ys, r); hua[HUA_ROLES[r]] = s; starHua[NAMES.index(s)].append(HUA_ROLES[r])
    huaExtra = {k: v[ys] for k, v in HUA_EXTRA}
    ss = []
    for k, v in STEM_STARS:
        ss.append({"name": k, "kind": "stem", "star": v[ys]})
    tbl = o["wenchang"] == "table"
    for k, v in STEM_PALACES:
        ss.append({"name": k, "kind": "stem", "palace": (WENCHANG_TABLE if tbl and k == "文昌" else v)[ys]})
    for k, v in BRANCH_STARS:
        ss.append({"name": k, "kind": "branch", "star": (JUEXING_TABLE if tbl and k == "爵星" else v)[ybr]})
    for k, v in BRANCH_PALACES:
        ss.append({"name": k, "kind": "branch", "palace": v[ybr]})
    jq = [x[:] for x in JIAQIAN]
    if o["tianxiong"] == "verse":
        jq[2][1] = "天雄"; jq[8][1] = "地雌"
    for p_, names in enumerate(jq):
        for n in names:
            ss.append({"name": n, "kind": "jiaqian", "palace": BR[(ybr + p_) % 12]})
    ss.append({"name": "歲殿", "kind": "jiaqian", "palace": BR[(ybr + ys) % 12]})
    kong = kongWang(yn, o["kongwang"])
    ss.append({"name": "空亡", "kind": "year", "palace": BR[kong]})
    if o["kongwang"] == "jia":
        ss.append({"name": "半空", "kind": "year", "palace": BR[kong + 1 if kong % 2 == 0 else kong - 1]})  # the pair's other branch (星學大成 卷八 琴堂 注)
    ss.append({"name": "孤虛", "kind": "year", "palace": BR[(kong + 6) % 12]})
    for k, v in MONTH_PALACES:
        ss.append({"name": k, "kind": "month", "palace": v[monthNo - 1]})
    ss.append({"name": "值難", "kind": "month", "star": ZHINAN[monthNo - 1]})
    ny = NAYIN[yn // 2]
    cs = CS_START[ny]
    derived = derivedStars(ys, ybr, ming, sunP["b"], moonP["b"], day, mbr, hb, ny)
    starsOut = []
    pal = []; palDeg = []
    for k in range(11):
        p = P[k]; x = coord(p); nm = NAMES[k]
        pl = palaceOf(F, x); q = xiuOf(F, x)
        pal.append(pl["b"]); palDeg.append(pl["deg"])
        motion = []
        if k == 1:
            motion.append("疾" if p["speed"] >= 14 * DU else "遲" if p["speed"] <= 13 * DU else "平")
        if 2 <= k <= 6:
            m = MEAN_SPEED[k]
            motion.append("留" if abs(p["speed"]) < 0.1 * m else "逆" if p["speed"] < 0 else "遲" if p["speed"] < m else "速")
            if separation(p["lon"], P[0]["lon"]) < 15:
                motion.append("伏")
        dig = []
        bc = BR[pl["b"]]
        if bc in RUYUAN.get(nm, "\0"):
            dig.append("入垣")
        if k <= 6 and DUZHU[q["i"] % 7] == nm:
            dig.append("升殿")
        if bc in RUMIAO.get(nm, "\0"):
            dig.append("入廟")
        if bc in CHENGWANG.get(nm, "\0"):
            dig.append("乘旺")
        if XIGONG.get(nm) == bc:
            dig.append("喜宮")
        if bc in DIANYUAN.get(nm, "\0"):
            dig.append("殿垣")
        if SHIXIAN.get(nm) == bc:
            dig.append("失陷")
        sh = [s["name"] for s in ss if s.get("star") == nm] + [s["name"] for s in derived if s.get("star") == nm]
        so = {"key": KEYS[k], "name": nm, "fullName": FULL[k], "element": ELEM[k], "lon": r4(p["lon"]), "lat": r4(p["lat"]), "ra": r4(p["ra"]), "speed": r4(p["speed"])}
        so.update(placeJson(F, x, eps))
        so.update({"motion": motion, "dignities": dig, "hua": starHua[k], "shensha": sh})
        starsOut.append(so)
    palaces = []
    for j in range(12):
        b = pmod(ming - j, 12)
        inside = "".join(NAMES[k] for k in range(11) if pal[k] == b)
        shs = [s["name"] for s in ss if s.get("palace") == BR[b]] + [s["name"] for s in derived if s.get("palace") == BR[b]]
        palaces.append({"name": PALACES[j], "branch": BR[b], "ci": CI[b], "gongZhu": GONGZHU[b], "strong": STRONG[j] == 1, "stars": inside, "shensha": shs,
                        "changSheng": CHANGSHENG[pmod(b - cs, 12)]})
    boundaries = []
    for b in range(12):
        q = xiuOf(F, F["gong"][b])
        bo = {"branch": BR[b], "ci": CI[b], "start": r4(F["gong"][b])}; bo.update(xiuJson(F, q["off"], q["i"])); boundaries.append(bo)
    mingDuZhu = DUZHU[mq["i"] % 7]
    mp = o["mingPeriod"]
    if mp == "rows":
        exitJd = L0 + (9 + max(1, _m.ceil(d / 3))) * YEAR
    elif mp == "fixed15":
        exitJd = L0 + 15 * YEAR
    elif mp == "zhongqi":
        a = jdUt - 40; z = jdUt

        def sp(t):
            q = position("sun", t)
            return palaceOf(F, q["ra"] if classical else q["lon"])["b"]
        for _ in range(40):
            m = (a + z) / 2
            if sp(m) == sunP["b"]:
                z = m
            else:
                a = m
        exitJd = jdUt + (10 + (jdUt - z) / 3) * YEAR
    else:
        exitJd = L0 + (9 + d / 3 + mf / 12) * YEAR
    rows = []
    t = exitJd
    rows.append({"b": ming, "start": jdUt, "end": exitJd, "d0": 30 if o["mingSpan"] == "palace" else d})
    for j in range(1, 12):
        b = (ming + j) % 12
        rows.append({"b": b, "start": t, "end": t + XIAN_YEARS[j] * YEAR, "d0": 30}); t += XIAN_YEARS[j] * YEAR

    def ageAt(jd): return r2((jd - L0) / YEAR + 1)
    def degAt(r, jd): return r["d0"] * (r["end"] - jd) / (r["end"] - r["start"])
    xianRows = []
    for j, r in enumerate(rows):
        xs = [{"xiu": XIU[xiuOf(F, coordAt(F, r["b"], r["d0"]))["i"]], "start": dateOf(r["start"])}]
        cand = []
        for i in range(28):
            pq = palaceOf(F, F["xiu"][i])
            if pq["b"] == r["b"] and pq["deg"] < r["d0"] and pq["deg"] > 0:
                cand.append({"pd": pq["deg"], "i": i})
        cand.sort(key=lambda c: -c["pd"])
        for c in cand:
            xs.append({"xiu": XIU[(c["i"] + 27) % 28], "start": dateOf(r["start"] + (r["d0"] - c["pd"]) / r["d0"] * (r["end"] - r["start"]))})
        row = {"palace": PALACES[pmod(ming - r["b"], 12)], "branch": BR[r["b"]], "years": r4((r["end"] - r["start"]) / YEAR), "start": dateOf(r["start"]), "end": dateOf(r["end"]),
               "ageStart": ageAt(r["start"]), "ageEnd": ageAt(r["end"])}
        if j == 0:
            row["degFrom"] = r4(r["d0"])
        row["xiu"] = xs
        xianRows.append(row)
    inp = {"utc": isoFromJd(jdUt), "jdUt": js_round(jdUt * 1e6) / 1e6, "lat": lat, "lon": lon, "frame": o["frame"], "nodes": o["nodes"], "node": o["node"], "hourBasis": o["hourBasis"],
           "mingRule": o["mingRule"], "mingPeriod": o["mingPeriod"], "mingSpan": o["mingSpan"], "kongwang": o["kongwang"], "tianxiong": o["tianxiong"],
           "wenchang": o["wenchang"], "xiaoxianChange": o["xiaoxianChange"]}
    if o["lunarMonth"]:
        inp["lunarMonth"] = o["lunarMonth"]
    fr = o["frame"]
    conv = {
        "frame": ("classical: 授時 star-fixed equatorial palaces (宮界 at fixed 宿 degrees, 大統法原); positions by right ascension of date; 宿度 in 古度 (xiuDu) and degrees" if fr == "classical"
                  else "zheng: MOIRA 鄭氏恆星制 as reconstructed from the books' screenshots: 30° sidereal ecliptic palaces (戌 0° = tropical 13.766° at J2000, +50.29″/yr) carrying the 授時 宿 ruler (宮界 at the 授時 宿 degrees); 宿度 in 古度" if fr == "zheng"
                  else "tropical: 30° tropical palaces (戌 = 0° Aries); 宿 from the ecliptic longitude of the 距星 of date (黃道今制)" if fr == "tropical"
                  else "liangtian: 30° tropical palaces; 宿 from the 民國 量天新尺 (1864 列宿積度表, 52″/yr to 1912, 50.3″/yr after)"),
        "nodes": ("羅睺 = north (ascending) node, 計都 = south (清 時憲曆, 林容瑄, 乾元秘旨)" if o["nodes"] == "qing" else "計都 = north (ascending) node, 羅睺 = south (明 and earlier, 九紫辰, MOIRA, 曹仁麟; 星學大成 卷十三 望斗經 注: 交初為羅㬋 … 自交初至交中月在黃道外, so 羅 = descending)") + f"; {o['node']} node",
        "ziqi": "紫炁: uniform 10228-day cycle, 341.45° tropical at JD 2435409.75 (MOIRA calibration, spec §5.4)",
        "yuebei": "月孛: mean lunar apogee",
        "hour": "時辰 from local mean solar time" if o["hourBasis"] == "mean" else "時辰 from local apparent (true) solar time",
        "year": "year pillar, 化曜 and 神煞 from 立春; months by 節",
        "ming": "命: 時加太陽 數至卯 (辰 冬至–小寒, 寅 夏至–小暑: 果老 眉批)" if o["mingRule"] == "solstice" else "命: 時加太陽 數至卯 (always 卯)",
        "daxian": ("命 period: 果老 rows of 3 度 (相貌 at 虛歲 10 + row)" if mp == "rows" else "命 period: days back to the Sun's palace entry ÷ 3 + 10 years (星度指南)" if mp == "zhongqi"
                   else "命 period: fixed 15 years (洞微百六限)" if mp == "fixed15" else "命 period: 虛歲 10 + Sun's palace degree / 3 + months since 立春 (九紫辰 排盤用制考 p.11)"),
        "xiaoxian": ("小限 and 月限 change at 立春 (張果, 星度指南 give no change date)" if o["xiaoxianChange"] == "lichun"
                     else "小限 changes at the birthday (星學大成 卷三 起小限: 小限者是流年生日後交過宮; 卷七, 卷八), taken as the Sun's return to its birth longitude (the lunar birthday can fall up to about three weeks either side); 月限 listed from the birth month"),
        "kongwang": ("空亡: 庚-decade table (張果 卷一)" if o["kongwang"] == "geng"
                     else "空亡: 甲 旬 by polarity, 陽年 the yang branch, 陰年 the yin one (星學大成 卷三 定空亡); the pair's other branch = 半空 (卷八 琴堂 注)"),
        "wenchang": "文昌 庚 戌 辛 亥, 爵星 申 火 亥 水 (張果 卷一 table)" if o["wenchang"] == "table" else "文昌 庚 亥 辛 戌, 爵星 申 土 亥 火 (the verse = 星學大成 卷一 論文昌, 論地爵)",
    }
    mingO = placeJson(F, mingX, eps)
    mingO.update({"mingZhu": mingDuZhu, "sunPalace": BR[sunP["b"]], "hourBranch": BR[hb]})
    huaO = {"stem": ST[ys], "roles": hua}; huaO.update(huaExtra)
    out = {
        "input": inp, "conventions": conv,
        "pillars": {"year": ST[ys] + BR[ybr], "lichunYear": yb, "lichun": isoFromJd(L0), "monthNo": monthNo, "monthBranch": BR[mbr], "hour": BR[hb], "solarTime": r4(hours), "dayBirth": day, "nayin": ny},
        "stars": starsOut,
        "ming": mingO,
        "shen": {"palace": BR[moonP["b"]], "xiu": XIU[moonQ["i"]], "shenZhu": GONGZHU[moonP["b"]], "shenDuZhu": DUZHU[moonQ["i"] % 7]},
        "palaces": palaces,
        "huaYao": huaO,
        "enYong": {"mingDuZhu": enYong(mingDuZhu), "mingGongZhu": enYong(GONGZHU[ming]), "nanBasha": GONGZHU[(ming + 5) % 12]},
        "shensha": ss, "derived": derived,
        "changSheng": {"nayin": ny, "start": BR[cs]},
        "boundaries": boundaries,
        "daXian": {"mingPeriod": mp, "mingSpan": o["mingSpan"], "exit": dateOf(exitJd), "exitAge": ageAt(exitJd), "rows": xianRows},
    }
    if year is not None:
        t0 = lichunJd(year); t1 = lichunJd(year + 1)
        yS = pmod(year - 4, 10); yB = pmod(year - 4, 12)

        def where(jd):
            r = rows[-1]
            for x in rows:
                if x["start"] <= jd < x["end"]:
                    r = x; break
            dd = max(0, min(r["d0"], degAt(r, jd)))
            x = coordAt(F, r["b"], dd); q = xiuOf(F, x)
            w = {"palace": BR[r["b"]], "palaceName": PALACES[pmod(ming - r["b"], 12)], "palaceDeg": r4(dd)}
            w.update(xiuJson(F, q["off"], q["i"]))
            return w
        hits = []
        for r in rows:
            a = max(t0, r["start"]); z = min(t1, r["end"])
            if a >= z:
                continue
            hi = degAt(r, a); lo = degAt(r, z)
            for k in range(11):
                rel = pmod(pal[k] - r["b"], 12)
                kind = "明頂" if rel == 0 else "對照" if rel == 6 else "三合" if rel in (4, 8) else "四正" if rel in (3, 9) else ""
                if not kind or palDeg[k] > hi or palDeg[k] < lo:
                    continue
                hits.append({"star": NAMES[k], "kind": kind, "palace": BR[pal[k]], "date": dateOf(r["end"] - palDeg[k] / r["d0"] * (r["end"] - r["start"]))})
        xiao = xiaoXian(ming, ybr, yB)
        bm = o["lunarMonth"] or monthNo
        bday = o["xiaoxianChange"] == "birthday"
        yueXian = []
        for i in range(12):  # birthday: the 小限 year runs from the birthday, so the 月限 run from the birth month into the next 立春 year
            k = (bm - 1 + i) % 12 + 1 if bday else i + 1
            e = {"month": k, "palace": BR[pmod(xiao - (k - bm), 12)]}
            if bday:
                e["year"] = year if k >= bm else year + 1
            yueXian.append(e)
        xc = {"xiaoXianChange": o["xiaoxianChange"]}
        if bday:  # the Sun's return to its birth longitude inside this 立春 year
            L = P[0]["lon"]
            ret = nextCrossing(sunLonUt, L, t0 + max(0, norm360(L - 315) / 0.98565 - 8), 2, 20)
            xc["xiaoXianFrom"] = dateOf(ret)
            if year > yb:
                xc["xiaoXianBefore"] = BR[(xiao + 1) % 12]; xc["xiaoXianBeforeName"] = PALACES[pmod(ming - xiao - 1, 12)]
        lhua = {HUA_ROLES[r]: huaStar(yS, r) for r in range(10)}
        out["year"] = {"year": year, "pillar": ST[yS] + BR[yB], "age": year - yb + 1, "from": isoFromJd(t0), "to": isoFromJd(t1),
                       "xianStart": where(t0), "xianEnd": where(t1), "ding": hits, "xiaoXian": BR[xiao], "xiaoXianName": PALACES[pmod(ming - xiao, 12)], **xc,
                       "yueXian": yueXian, "monthBasis": "lunar month (--lunar-month)" if o["lunarMonth"] else "節 month", "liuHua": lhua,
                       "taiSui": [{"palace": BR[(yB + p_) % 12], "names": " ".join(x)} for p_, x in enumerate(JIAQIAN)]}
    return out


# ---------------------------------------------------------------- text form
def f2(x):
    n = js_round(x * 100); a = abs(n)
    return ("-" if n < 0 else "") + js_str(_m.floor(a / 100)) + "." + pad_start(js_str(a % 100), 2, "0")


def qizhengText(c):
    L = []
    i = c["input"]; p = c["pillars"]

    def xd(s): return f"{s['xiu']}{f2(s['xiuDu'] if 'xiuDu' in s else s['xiuDeg'])}"
    L.append(f"七政四餘 {i['utc']} lat {f2(i['lat'])} lon {f2(i['lon'])} | frame {i['frame']} | nodes {i['nodes']} ({i['node']})")
    L.append(f"年 {p['year']} (立春 {p['lichun'][:10]}) | 節月 {p['monthNo']} {p['monthBranch']} | 時 {p['hour']} (solar {f2(p['solarTime'])} h, {'晝' if p['dayBirth'] else '夜'}) | 納音 {p['nayin']}")
    m = c["ming"]
    L.append(f"命宮 {m['palace']} {f2(m['palaceDeg'])} | 命度 {xd(m)} | 命主(度主) {m['mingZhu']} | 命宮主 {m['gongZhu']}")
    L.append(f"身宮 {c['shen']['palace']} | 身度 {c['shen']['xiu']} | 身主 {c['shen']['shenZhu']} | 身度主 {c['shen']['shenDuZhu']}")
    L.append("")
    L.append("星 | 宮 宮度 | 宿度 | 宮主 度主 | 動 | 廟旺 | 化曜 | 神煞")
    for s in c["stars"]:
        L.append(f"{s['name']} | {s['palace']} {f2(s['palaceDeg'])} | {xd(s)} | {s['gongZhu']} {s['duZhu']} | {''.join(s['motion']) or '-'} | {' '.join(s['dignities']) or '-'} | {' '.join(s['hua']) or '-'} | {' '.join(s['shensha']) or '-'}"
                 + (" | 岐 " + ",".join(s["edge"]) if "edge" in s else ""))
    L.append("")
    L.append("宮 | 支 | 宮主 | 星 | 長生 | 神煞")
    for g in c["palaces"]:
        L.append(f"{g['name']}{'*' if g['strong'] else ''} | {g['branch']} {g['ci']} | {g['gongZhu']} | {g['stars'] or '-'} | {g['changSheng']} | {' '.join(g['shensha']) or '-'}")
    L.append("")
    h = c["huaYao"]
    L.append(f"化曜 ({h['stem']}): " + " ".join(f"{k}{v}" for k, v in h["roles"].items()) + f" | 天官{h['天官']} 生官{h['生官']} 傷官{h['傷官']} 祿元{h['祿元']} 仁元{h['仁元']}")

    def ey(e): return f"{e['star']}: 恩{e['en']} 用{e['yong'] if e['yong'] is not None else '-'} 仇{e['chou'] if e['chou'] is not None else '-'} 難{e['nan']}"
    L.append(f"恩用仇難 命度主 {ey(c['enYong']['mingDuZhu'])} | 命宮主 {ey(c['enYong']['mingGongZhu'])} | 難(八殺宮主) {c['enYong']['nanBasha']}")
    L.append("推星: " + " ".join(f"{x['name']}{x['star'] if 'star' in x else x['palace']}" for x in c["derived"]))
    L.append("")
    dx = c["daXian"]
    L.append(f"大限 ({dx['mingPeriod']}, {dx['mingSpan']}): 出限 {dx['exit']} 虛歲 {f2(dx['exitAge'])}")
    for r in dx["rows"]:
        L.append(f"{r['palace']} {r['branch']} | {r['start']} – {r['end']} | 虛歲 {f2(r['ageStart'])}–{f2(r['ageEnd'])} | " + ", ".join(f"{x['xiu']} {x['start']}" for x in r["xiu"]))
    if "year" in c:
        y = c["year"]
        L.append("")
        L.append(f"流年 {y['year']} {y['pillar']} 虛歲 {y['age']} | 限度 {y['xianStart']['palaceName']} {y['xianStart']['palace']} {f2(y['xianStart']['palaceDeg'])} {xd(y['xianStart'])} → {y['xianEnd']['palaceName']} {y['xianEnd']['palace']} {f2(y['xianEnd']['palaceDeg'])} {xd(y['xianEnd'])}")
        L.append("頂: " + (" ".join(f"{x['kind']}{x['star']}({x['palace']} {x['date']})" for x in y["ding"]) or "-"))
        bd = y["xiaoXianChange"] == "birthday"
        xb = (f" from {y['xiaoXianFrom']} (birthday)" + (f"; before: {y['xiaoXianBefore']} {y['xiaoXianBeforeName']}" if "xiaoXianBefore" in y else "")) if bd else ""
        L.append(f"小限 {y['xiaoXian']} {y['xiaoXianName']}{xb} | 月限 ({y['monthBasis']}{', from the birth month' if bd else ''}): " + " ".join(f"{x['month']}月{x['palace']}" for x in y["yueXian"]))
        L.append("流年化曜: " + " ".join(f"{k}{v}" for k, v in y["liuHua"].items()))
        L.append("太歲: " + " | ".join(f"{x['palace']} {x['names']}" for x in y["taiSui"]))
    return "\n".join(L) + "\n"
