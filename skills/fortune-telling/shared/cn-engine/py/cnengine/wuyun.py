# 五運六氣 (Five Movements and Six Qi): 歲運 (中運), 主運/客運 (五音建運, 太少相生), 主氣/客氣 (客主加臨), 司天/在泉/間氣,
# 年型, 平氣, 南政/北政, and the classical layers (刻 instants, 脈不應, 勝復, 化數, 剛柔失守, 化源 ...).
# Port of ts/src/wuyun.ts (byte-identical JSON); rules and book references: ../../README.md ("wuyun").
import math
from .calendar import sunAtLon, bjDay, suiSpans, STEMS, BRANCHES, gz
from western.core.time import julianDay, calendarFromJd, isoFromJd, zoneOffsetAt

WY_EL = ["木", "火", "土", "金", "水"]
WY_YIN = ["角", "徵", "宮", "商", "羽"]
YUN_OF_STEM = [2, 3, 4, 0, 1]
QI = ["厥陰風木", "少陰君火", "太陰濕土", "少陽相火", "陽明燥金", "太陽寒水"]
QI_EL = [0, 1, 2, 1, 3, 4]
ZHU_QI = [0, 1, 3, 2, 4, 5]
JI_TAI = ["發生", "赫曦", "敦阜", "堅成", "流衍"]
JI_SHAO = ["委和", "伏明", "卑監", "從革", "涸流"]
JI_PING = ["敷和", "升明", "備化", "審平", "靜順"]
SUIHUI_EL = [4, 2, -1, 0, 2, -1, 1, 2, -1, 3, 2, -1]
BRANCH_EL = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4]
ZAI_GONG = ["三宮（東）", "九宮（南）", "五宮（中）", "七宮（西）", "一宮（北）"]
ZAI_GONG_STAR = ["天衝", "天英", "天禽（寄二宮坤）", "天柱", "天蓬"]
YUN_FANG = ["附子山茱萸湯", "紫菀湯", "川連茯苓湯", "蓯蓉牛膝湯", "麥門冬湯", "白朮厚朴湯", "牛膝木瓜湯", "五味子湯", "苓朮湯", "黃耆茯神湯"]
QI_FANG = ["敷和湯", "正陽湯", "備化湯", "升明湯", "審平湯", "靜順湯"]
QI_LON = [300, 0, 60, 120, 180, 240]
YUN_LON = [300, 0, 75, 150, 225]
YUN_DAYS = [0, 13, 10, 7, 4]
LUNAO_DAYS = [0, 13, 25, 37, 49]
SHENG = [3, 2, 5, 4, 1]
CHENG = [8, 7, 10, 9, 6]
LUOSHU = [1, 5, 8, 3, 5, 4, 9, 5, 2, 7, 5, 6]
JIGONG = [2, 4, 5, 7, 5, 7, 8, 10, 11, 1]
ZHENG_HUA = [False, False, True, False, False, False, True, True, False, True, True, True]
TIAN_ZHI = ["天衝", "天蓬", "天英", "天芮", "天柱", "天蓬"]
DI_ZHI = ["地阜", "地晶", "地玄", "地蒼", "地玄", "地彤"]
LU_YI = [0, 30, 2, 32, 16, 46, 48, 18, 14, 44]
TUO_LIN = [1, 4, 11, 13, 15, 16, 17, 18, 19, 20, 26, 27, 30, 31, 33, 35, 41, 45, 46, 47]
TIAN_SHA = [28, 58, 0, 30, 2, 32]
GDF_BEFORE = [11, 21, 19, 49, 29]
MONTH_CN = ["正月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "十一月", "十二月"]
SY_STEP = [
    ["+鼠黏子 一分", "+麥門冬 一分,+山藥 一分", "+紫菀 一分", "+澤瀉 一分,+山梔仁 一分", "", ""],
    ["+杏仁 半兩,+升麻 半兩", "+茯苓 半兩,+車前子 半兩", "+杏仁 一分,+麻仁 一分", "+荊芥 一分,+茵陳蒿 一分", "", "+紫蘇子 半兩"],
    ["", "-附子,+天麻 半兩,+防風 半兩", "+澤瀉 三分", "", "", ""],
    ["+白薇 半兩,+玄參 半兩", "+丁香 一錢", "+漏蘆 半兩,+升麻 半兩,+赤芍藥 半兩", "+茯苓 半兩", "", "+五味子 半兩"],
    ["+白茯苓 半兩,+半夏 半兩,+紫蘇 半兩,+生薑 半兩", "+玄參 半兩,+白薇 半兩", "-遠志,-山茱萸,-白朮,+丹參 半兩,+澤瀉 半兩", "-遠志,-白朮,+酸棗仁 半兩,+車前子 半兩", "", ""],
    ["-附子,+枸杞 半兩", "+附子,+枸杞", "-附子,-木瓜,-乾薑,+人參 三分,+枸杞 三分,+地榆 三分,+香白芷 三分,+生薑 三分", "+石榴皮 半兩", "", "-牛膝,+當歸 三分,+芍藥 三分,+阿膠 三分"],
]

WY_VARIANTS = {"year-start": ["dahan", "lichun", "zhengyue"], "yun-steps": ["jieqi", "equal", "lunao"], "keyun-taishao": ["alternate", "zhuyun"],
               "pingqi": ["books", "sitian", "extended", "jinjian", "xuanzhu"], "zhongyun-shift": ["none", "xuanzhu", "xuanzhu-strict"],
               "qi-steps": ["jieqi", "ke", "ke-day"], "yun-hour": ["jieqi", "group"], "gande-hour": ["group", "dahan"], "mai-school": ["lunao", "jinjian"]}


def wyOpts(v):
    """WyOpts from the parsed --flag values (keys of WY_VARIANTS); raises on combinations the books do not define."""
    o = {"yearStart": v["year-start"], "yunSteps": v["yun-steps"], "keyunTaishao": v["keyun-taishao"], "pingqi": v["pingqi"], "zhongyunShift": v["zhongyun-shift"],
         "qiSteps": v["qi-steps"], "yunHour": v["yun-hour"], "ganDeHour": v["gande-hour"], "maiSchool": v["mai-school"]}
    if o["qiSteps"] != "jieqi" and o["yearStart"] != "dahan":
        raise ValueError("--qi-steps ke|ke-day go with --year-start dahan (the 刻 count starts on 大寒 day)")
    if o["yunHour"] == "group" and o["yunSteps"] == "equal":
        raise ValueError("--yun-hour group goes with --yun-steps jieqi|lunao")
    if (o["yunHour"] == "group" or o["yunSteps"] == "lunao") and o["yearStart"] == "lichun":
        raise ValueError("--yun-hour group and --yun-steps lunao do not go with --year-start lichun")
    return o


def MOD(n, m):
    return n % m


def gen(e):
    return (e + 1) % 5


def ke(e):
    return (e + 2) % 5


def pad2(n):
    return str(n).rjust(2, "0")


def termJd(lon, y):
    return sunAtLon(lon, julianDay(y, 1, 20) + ((lon - 300 + 360) % 360) * 365.2422 / 360)


def bjAt(D, mins):
    return D - 0.5 + (mins - 480) / 1440


def isoAt(jd, tz):
    off = int(zoneOffsetAt(jd, tz, 0))
    s = isoFromJd(jd + off / 1440)
    a = abs(off)
    return s[:len(s) - 1] + ("-" if off < 0 else "+") + pad2(a // 60) + ":" + pad2(a % 60)


def core(Y):
    g = MOD(Y - 4, 60)
    s, b = g % 10, g % 12
    si = (b % 6 + 1) % 6
    return {"g": g, "s": s, "b": b, "yun": YUN_OF_STEM[s % 5], "tai": s % 2 == 0, "si": si, "zq": (si + 3) % 6}


def yearTypes(c):
    t = []
    qe, ze = QI_EL[c["si"]], QI_EL[c["zq"]]
    tianfu, suihui = c["yun"] == qe, SUIHUI_EL[c["b"]] == c["yun"]
    if tianfu:
        t.append("天符")
    if suihui:
        t.append("歲會")
    if c["tai"] and c["yun"] == ze:
        t.append("同天符")
    if not c["tai"] and c["yun"] == ze:
        t.append("同歲會")
    if tianfu and suihui:
        t.append("太乙天符")
    t.append("同氣" if tianfu else "順化" if gen(qe) == c["yun"] else "天刑" if ke(qe) == c["yun"] else "小逆" if gen(c["yun"]) == qe else "不和")
    return t


def xzClass(c):
    if c["tai"]:
        return "天刑" if ke(QI_EL[c["si"]]) == c["yun"] else "太過"
    return "平氣運" if c["yun"] == QI_EL[c["si"]] or c["yun"] == QI_EL[c["zq"]] or SUIHUI_EL[c["b"]] == c["yun"] else "不及"


def pingQi(c, Y, rule, gh):
    r = []
    qe = QI_EL[c["si"]]
    if rule == "xuanzhu":
        if xzClass(c) == "平氣運":
            r.append(f"平氣運（天符：{QI[c['si']]}司天）" if c["yun"] == qe else "平氣運（同歲會）" if c["yun"] == QI_EL[c["zq"]] else "平氣運（歲會）")
        if c["g"] == 26:
            r.append("正商（玄珠 卷二）")
    else:
        if c["tai"] and ke(qe) == c["yun"]:
            r.append(f"運太過而被抑（{QI[c['si']]}司天，{WY_EL[qe]}克{WY_EL[c['yun']]}）")
        if not c["tai"] and qe == c["yun"]:
            r.append(f"運不及而得助（{QI[c['si']]}司天，與{WY_EL[c['yun']]}運同氣）")
        if rule == "jinjian" and not c["tai"] and gen(qe) == c["yun"]:
            r.append(f"運不及而得生（{QI[c['si']]}司天，{WY_EL[qe]}生{WY_EL[c['yun']]}）")
    if rule != "sitian" and rule != "jinjian" and not c["tai"]:
        T = termJd(300, Y)
        D0 = bjDay(T)
        he = (c["s"] + 5) % 10
        D, hb = D0, 2 + 3 * (c["b"] % 4)
        if gh == "dahan":
            h = math.floor((T - (D0 - 0.5 - 8 / 24)) * 24)
            hb = math.floor((h + 1) / 2) % 12
            if h >= 23:
                D = D0 + 1
        ds0, ds = MOD(D0 + 49, 60) % 10, MOD(D + 49, 60) % 10
        hs = ((ds % 5) * 2 + hb) % 10
        cd = calendarFromJd(D0)
        dstr = f"{cd['year']}-{pad2(cd['month'])}-{pad2(cd['day'])}"
        if ds0 == he:
            r.append(f"干德符（交運日 {dstr} 大寒，日干{STEMS[ds0]}與年干{STEMS[c['s']]}合）")
        elif hs == he:
            r.append(f"干德符（交運時 {dstr} {BRANCHES[hb]}時，時干{STEMS[hs]}與年干{STEMS[c['s']]}合）")
    if rule == "extended":
        if SUIHUI_EL[c["b"]] == c["yun"]:
            r.append("歲會（氣之平也）")
        if not c["tai"] and c["yun"] == QI_EL[c["zq"]]:
            r.append("同歲會（不及之運得在泉同氣之助）")
        if not c["tai"] and BRANCH_EL[c["b"]] == c["yun"] and SUIHUI_EL[c["b"]] != c["yun"]:
            r.append("年支相佐（論奧：不及之運得同氣年辰相佐）")
    return {"ping": len(r) > 0, "reason": "；".join(r) if r else None}


def relation(k, z):
    if k == z:
        return "同氣·相得·順"
    if k == 1 and z == 3:
        return "君位臣·相得·順"
    if k == 3 and z == 1:
        return "臣位君·相得·逆"
    a, b = QI_EL[k], QI_EL[z]
    if gen(a) == b:
        return "客生主·相得·順"
    if ke(a) == b:
        return "客克主·相得·順"
    if gen(b) == a:
        return "主生客·相得·逆"
    return "主克客·不相得·逆"


def qiHuaShu(q, br):
    return 5 if q == 2 else SHENG[QI_EL[q]] if ZHENG_HUA[br] else CHENG[QI_EL[q]]


def yunShu(yun, tai):
    return 5 if yun == 2 else CHENG[yun] if tai else SHENG[yun]


def keLabel(e2):
    n = e2 % 200
    return f"{n // 2 + 1}刻" if n % 2 == 0 else f"{(n - 1) // 2}刻6分"


def places(a, b, fwd):
    d = MOD(b - a, 12) if fwd else MOD(a - b, 12)
    return 0 if d == 0 else d + 1


def sources(o):
    s = ["歲運/司天/在泉: 《素問》天元紀大論 66、五運行大論 67; 間氣 左右: 五運行大論 67（司天面北、在泉面南而命其位）",
         "主運 太少 (五音建運, 太少相生, 五步推運): 柳少逸《五運六氣三十二講》第六講; 田合祿《五運六氣臨床應用大觀》中編; 《素問》六元正紀大論 71 各年五音"]
    s.append("客運 太少: 逐步太少相間（張介賓《類經圖翼》卷二 五音五運太少相生解、五運客運圖說「太少互生」, 如 甲年 太宮 少商 太羽 少角 太徵; 陈斌《五运六气》第三章「太少相生」; 任應秋《運氣學說六講》p.38 and 附錄 六十年運氣交司表; 《素問》今譯）" if o["keyunTaishao"] == "alternate"
             else "客運 太少: 各運取本年主運該音之太少（《素問》六元正紀大論 71 原文, 如 甲辰甲戌「太宮 少商 太羽終 太角初 少徵」; 《醫宗金鑑·運氣要訣》五音主客太少相生歌「以客取主太少生」; 陸懋修《內經運氣表》表三; 汪機《運氣易覽》卷三 定局; 田合祿; 柳少逸 運氣布政）")
    s.append("交司 立春: 《素問》六節藏象論 9（求其至也，皆歸始春）; 田合祿 表20（斗建分六氣）; all boundaries one 節 (15°) later" if o["yearStart"] == "lichun"
             else "交司 正月朔: 陸懋修《內經運氣表》表七（從高世栻: 客主之氣皆當以正月之朔為始，而以一年十二月分之為最合; 必不始於大寒）, 《內經運氣病釋》卷三「就正月朔日寅時言之」: 六步 = 正二 三四 五六 七八 九十 十一十二月, 各月初一 寅時 03:00 (+08:00); 閏月隨其所閏之月 (陸 不言); 主運/客運 仍依節氣 (陸 不言)" if o["yearStart"] == "zhengyue"
             else "交司 大寒: 柳少逸 第六講（主氣 大寒 春分 小滿 大暑 秋分 小雪; 每年從大寒日交司）; 陳無擇《三因極一病證方論》卷五 六氣凡例（自大寒後天氣主之）、本氣論")
    s.append("運 交司: 每運七十三日零五刻 = 年長五等分（陈斌 第三章）" if o["yunSteps"] == "equal"
             else "運 交司: 大寒日, 春分後十三日, 小滿後二十五日, 大暑後三十七日, 秋分後四十九日（劉溫舒《素問入式運氣論奧》卷下 論嵗中五運第二十三）" if o["yunSteps"] == "lunao"
             else "運 交司: 大寒日, 春分後十三日, 芒種後十日, 處暑後七日, 立冬後四日（柳少逸 第六講、第八講; 《醫宗金鑑·運氣要訣》運氣分主節令歌）")
    if o["yunHour"] == "group":
        s.append("交運時刻: 初運 申子辰 寅初, 巳酉丑 巳初, 寅午戌 申初, 亥卯未 亥初 初刻, 每運後五刻 (72 分): 寅初初刻 寅正一刻 卯初二刻 卯正三刻 辰初四刻（張介賓《類經圖翼》卷二 各年五運交司時日; 論奧 論嵗中五運第二十三 引《天元玉冊》; 汪機《運氣易覽》卷三 三十四; 《素問》六微旨大論 68.38–68.40）; 日期 = 節氣之北京日期 + 日數, 時刻 mod 24 h (圖翼: 亥卯未 三運「芒種後第十一日子初二刻」, 四運「處暑後第七日子正三刻」)")
    if o["qiSteps"] != "jieqi":
        s.append("六氣 交氣刻: 每氣六十日八十七刻半, 初之氣 大寒日 申子辰 水下一刻 (寅初 03:00 +08:00), 巳酉丑 二十六刻, 寅午戌 五十一刻, 亥卯未 七十六刻（論奧 卷上 論交六氣時日第七、論日刻第八; 《素問》六微旨大論 68.38–68.40; 汪機《運氣易覽》卷一 六; 圖翼 卷二 交六氣節令圖解）; "
                 + ("ke: 連續計時 每步 60.875 日 (1 刻 = 14.4 分), 年終於次年初之氣 (大寒不在常日時, 其差入終之氣); 論奧 自謂「但推之歷日依節令交氣」" if o["qiSteps"] == "ke"
                    else "ke-day: 各步取其節氣之北京日期, 時刻 (3 + 6g + 21k) mod 24 h（汪機 卷三 三十八 引《聖濟》 甲子 辛巳 甲戌 丁卯 各年 交氣時辰）"))
    s.append("客氣 六步 / 客主加臨: 《素問》五運行大論 67（氣相得則和，不相得則病）, 六微旨大論 68（君位臣則順，臣位君則逆）, 至真要大論 74（主勝逆，客勝從）; 柳少逸 第六講")
    s.append("年型: 《素問》六微旨大論 68（天符, 歲會, 太一天符）, 六元正紀大論 71（同天符, 同歲會）; 歲會 8 年: 論奧 卷中 論嵗會第十八, 金鑑 天符太乙天符歲會同天符同歲會歌, 陸懋修 表九, 汪機 卷二, 圖翼 卷二; 順化 氣生運, 天刑 氣克運, 小逆 運生氣, 不和 運克氣, 同氣 氣運相同 (天符)（《醫宗金鑑·運氣要訣》六十年運氣上下相臨歌; 陸懋修 表十「同行」; 柳少逸 第六講）")
    pq = o["pingqi"]
    s.append("平氣: 運太過而被抑, 運不及而得助（柳少逸 第十三講; = 《素問》六元正紀大論「同正」之年）" if pq == "sitian"
             else "平氣: 劉溫舒《素問入式運氣論奧》之法 — 歲會「氣之平也…不以陰年陽年」(卷中 論嵗會第十八), 年辰相佐 辛亥 癸巳 (同上; 壬寅 庚申 不為平), 同歲會「亦氣之平」, 赫曦/堅成 被司天所抑 (卷下 論紀運第二十二), 干德符 (卷中 論月建, 卷下 論紀運); 得助 (柳少逸 第十三講); 田合祿 引方藥中/許家松" if pq == "extended"
             else "平氣: 《醫宗金鑑·運氣要訣》五運齊化兼化六氣正化對化歌「太過被克不及助，皆為正化是平年」: 太過被制, 不及 同氣 或 相生 (如 辛卯 燥金司天 金生水); 五運平氣太過不及歌; 無干德符" if pq == "jinjian"
             else "平氣: 《玄珠密語》卷六 陰虧平正紀 平氣運 十三年 (天符不及 乙卯 乙酉 丁巳 丁亥 己丑 己未; 同歲會 癸巳 癸亥 癸卯 癸酉 辛丑 辛未; 歲會 丁卯), 卷二 庚寅「正商」; 干德符 (卷一: 交司之日或時遇年干之合)" if pq == "xuanzhu"
             else "平氣: 運太過而被抑, 運不及而得助（柳少逸 第十三講; 論奧 卷下 論紀運第二十二）; 干德符（《玄珠密語》卷一; 論奧 卷中 論月建: 交運日或交司時辰之干與年干相合）")
    if o["ganDeHour"] == "dahan" and pq != "sitian" and pq != "jinjian":
        s.append("干德符 時辰 (--gande-hour dahan): 取大寒時刻 (北京時間) 所在之時辰, 23:00 起為次日子時（《玄珠密語》卷一「交司之時遇時直符」未言何時; 默認 group = 年支組 寅 巳 申 亥 時）")
    s.append("干德符 月 (ganDeFuMonth): 不及之年 月建之干與年干合 — 丁 壬寅, 乙 庚辰, 癸 戊午, 辛 丙申, 己 甲戌; 勝前得之 (beforeSheng) 即平, 勝復之後得之則還正位（《玄珠密語》卷一、卷二; 論奧 卷下 論紀運第二十二）")
    s.append("南政/北政: 甲己土運為南政, 餘為北政（論奧 卷中 論南北政第二十; 《醫宗金鑑·運氣要訣》南北政年脈不應歌; 圖翼 卷二 南北政說; 汪機 卷二 二十八; 《玄珠密語》卷三 南正/北正; 三因 卷一 六經本脈體; 柳少逸 第三十二講）")
    s.append("脈不應 (maiBuYing, --mai-school jinjian): 少陰所在之部不應 — 南政 司天兩寸 在泉兩尺, 北政反之; 間氣 南政 厥陰司天右寸 太陰司天左寸 厥陰在泉左尺 太陰在泉右尺, 北政 厥陰司天左尺 太陰司天右尺 厥陰在泉右寸 太陰在泉左寸（《醫宗金鑑·運氣要訣》南北政年脈不應歌 = 圖翼 卷二 南北政歌）; 尺寸反 子午卯酉 / 陰陽交 其餘 皆主死" if o["maiSchool"] == "jinjian"
             else "脈不應 (maiBuYing, --mai-school lunao): 少陰所在之部不應 — 南政 司天兩寸 在泉兩尺, 北政反之; 厥陰司天在泉當在右故右不應, 太陰司天在泉當在左故左不應（論奧 卷中 論南北政第二十; 《素問》至真要大論 74）; 尺寸反 子午卯酉 / 陰陽交 其餘 (金鑑之名; 論奧 北政謂之交, 南政謂之反)")
    s.append("災宮: 不及之運 木三 火九 土五 金七 水一 (zaiGongStar: 天衝 天英 天禽 寄二宮坤 天柱 天蓬)（《素問》六元正紀大論 71; 論奧 卷下 論九宫分野第二十六 引《天元玉冊》; 汪機 卷三 三十三; 圖翼 卷二; 柳少逸 第二十四講 引張介賓; 田合祿 表7）")
    s.append("升降: 中運克將升為司天左間之氣 = 升之不前, 中運克將降為在泉左間之氣 = 降之不下（《素問》本病論 73.6/73.8; 陸懋修《內經運氣病釋》遺篇病釋; 柳少逸 第二十五、二十六講 12+12 年）; days: 生數日不降, 成數日而降 (論奧 刺法論注「三日不降，八日降」); labels: 升降之氣 與 天/地 窒星 (圖翼 卷二 五星升降不前解; 是否窒抑 不可預算)")
    s.append("三因司天方: 陳無擇《三因極一病證方論》卷五 五運時氣民病證治、六氣時行民病證治（十運方 + 六氣方）; 方之組成與宋制分兩見 remedies.md §3 — 參考用, 非處方")
    s.append("三因 各步加減 (stepAddition, --date): 三因 卷五 六氣時行民病證治 各方「自大寒至春分…」, 依 qiStep" + ("" if o["yearStart"] == "dahan" and o["qiSteps"] == "jieqi" else " (陳 自以 大寒 春分 小滿 大暑 秋分 小雪 分步; 此處依所選之步)") + "; base = 依正方 無加減 (各步加減皆對正方而言, 不相累加)")
    s.append("司天/在泉 化 (hua): 寅午未酉戌亥 正化, 子丑卯辰巳申 對化（金鑑 五運齊化兼化六氣正化對化歌; 《玄珠密語》卷三; 在泉 依其地甲子之支）; 化數: siTian.huaShu 正化 生數 對化 成數 太陰 五（玄珠 / 論奧 論生成數第十; 《素問》71 辛亥 作 風化八, 異說）, suiYun.huaShu 太 成數 少 生數 土 五（《素問》六元正紀大論 71 中運之數; 陸懋修 表三）")
    if o["zhongyunShift"] == "xuanzhu":
        s.append("中運交接: 太過之運大寒前十三日, 不及之運大寒後十三日, 平氣大寒（《玄珠密語》卷五 占候氣運紀; 柳少逸 第六講 L522、第十四講; 陳遠國 pp.66–67; 《素問》71.84 運有餘其至先）; 平氣 依 --pingqi")
    if o["zhongyunShift"] == "xuanzhu-strict":
        s.append("中運交接 (玄珠 之分類): 太過來早十三日, 不及來晚十三日, 平氣運與司天同日, 天刑運與司天後五日（《玄珠密語》卷五 占候氣運紀; 太過運二十四法 卷五, 天罰有餘紀 天刑運六 卷六, 陰虧平正紀 平氣運十三 不及運十七 卷六; 論奧 遺篇注 只言太過先至十三日）; 地刑運 後六日 不取 (卷七 運通災化紀 謂其交時依前)")
    if o["zhongyunShift"] != "none":
        s.append("玄珠 各層 (xuanzhu): siTianZhiTian 自年干寄宮數至年支 (土運南正順行, 餘北正逆行) 日數, 刻 = 洛書支數 + 運數, 陽年前 陰年後 (卷八 南正順司紀、北正右遷紀; 甲子 甲午 書以君火之數, 依書); yunJoinDays 太過 成數日, 不及 十三 + 生數日 (同上); zaiQuan 司天後一千五百刻 (15 日) 地交, 地甲子 = 年 + 15, 刻 = 洛書 + 地干運數, 治地日數 自地干寄宮 正化順 對化逆, 間物 洛書日 (卷十二–十三 三元配輪紀、地應三元紀); xiaLinDays 司天化數 + 運數 (卷十 正化/對化司天; 乙巳 書八日 不通運數); jianHua 大間/小間 (卷十一 司天間化紀, 卷十五 地土間物紀); 書中異文見 README")
    s.append("勝復 (shengFu): 不及之歲 勝己者來克 (初氣至三氣 勝之常), 子為母復 (四氣至終氣 復之常), 名為少X 而實與 太Y 之歲同（論奧 卷下 論勝復第二十五, 附 五行勝復論; 《素問》氣交變大論 69, 至真要大論 74）")
    s.append("剛柔失守 (ganRouShiShou): 候選年 — 不遷正/不退位 須觀氣候, 不可預算; xuanzhu: 太過之年 (除天刑六年) 後二三年作疫（《玄珠密語》卷五 太過運; 《素問》遺篇 刺法論 72、本病論 73; 論奧 刺法論注「甚即至甲申，微即至乙酉」）; lu: 陸懋修《內經運氣病釋》遺篇病釋 五疫解 十年")
    s.append("脫臨 (tuoLin): 年干之氣或不臨年支, 二十年, 百餘年間或遇一次（《玄珠密語》卷七 運臨超接紀）; 天殺 (tianShaWindow): 太過之運來早, 上年司天未退而克之, 大寒前十三日（同書 卷七 天殺運 壬辰 壬戌 甲子 甲午 丙寅 丙申）")
    s.append("同正 (tongZheng): 太過被司天所克 = 抑平 正其本音, 不及同司天 = 助運, 不及被司天所克 = 兼化 正司天之音, 不及克司天 = 得政 正司天之音（汪機《運氣易覽》卷一 十三; 張介賓《類經圖翼》卷二 五運太少齊兼化逆順圖解; 《素問》六元正紀大論 71 「同正」）")
    s.append("化源 (huaYuan): 先取化源之月 — 太陽司天 九月 水, 陽明 六月 金, 少陰 少陽 三月 火, 太陰 五月 土, 厥陰 年前十二月 木; 月 = 節 至 節（《玄珠密語》, 論奧 卷下 論治法; 汪機《運氣易覽》卷二 二十六）")
    return s


def lunarMonthDay(Y, m):
    for y in (Y, Y + 1):
        for x in suiSpans(y):
            if x["year"] == Y and x["num"] == m and not x["leap"]:
                return x["startDay"]
    raise ValueError(f"no lunar month {Y}-{m}")


def qiStart(Y, o):
    if o["yearStart"] == "zhengyue":
        return bjAt(lunarMonthDay(Y, 1), 180)
    if o["qiSteps"] == "jieqi":
        return termJd(315 if o["yearStart"] == "lichun" else 300, Y)
    return bjAt(bjDay(termJd(300, Y)), (3 + 6 * (core(Y)["b"] % 4)) * 60)


def wuyunStart(Y, o):
    return qiStart(Y, o)


def qiBounds(Y, o):
    g = core(Y)["b"] % 4
    sh = 15 if o["yearStart"] == "lichun" else 0
    ys = qiStart(Y, o)
    if o["yearStart"] == "zhengyue":
        qb = [ys if k == 0 else bjAt(lunarMonthDay(Y, 1 + 2 * k), 180) for k in range(6)]
    elif o["qiSteps"] == "ke":
        qb = [ys + k * 60.875 for k in range(6)]
    elif o["qiSteps"] == "ke-day":
        qb = [ys if k == 0 else bjAt(bjDay(termJd(L, Y)), ((3 + 6 * g + 21 * k) % 24) * 60) for k, L in enumerate(QI_LON)]
    else:
        qb = [ys if i == 0 else termJd((L + sh) % 360, Y) for i, L in enumerate(QI_LON)]
    qb.append(qiStart(Y + 1, o))
    return qb


def yunAnchor(Y, o, i):
    sh = 15 if o["yearStart"] == "lichun" else 0
    lun = o["yunSteps"] == "lunao"
    L = QI_LON[i] if lun else YUN_LON[i]
    days = LUNAO_DAYS[i] if lun else YUN_DAYS[i]
    if o["yunHour"] == "group":
        return bjAt(bjDay(termJd(L, Y)) + days, ((3 + 6 * (core(Y)["b"] % 4)) * 60 + 72 * i) % 1440)
    return termJd((300 + sh) % 360, Y) if i == 0 else termJd((L + sh) % 360, Y) + days


def wuyunBrief(Y, rule):
    c = core(Y)
    p = pingQi(c, Y, rule, "group")
    return {"year": Y, "ganzhi": gz(c["g"]), "suiYun": {"label": f"{WY_EL[c['yun']]}運{'太過' if c['tai'] else '不及'}"}, "siTian": {"qi": QI[c["si"]]},
            "zaiQuan": {"qi": QI[c["zq"]]}, "yearType": yearTypes(c), "pingQi": p["ping"]}


XZ_OFF = {"太過": -13, "天刑": 5, "平氣運": 0, "不及": 13}


def wuyunYear(Y, o, tz, inp, at=None):
    c = core(Y)
    p = pingQi(c, Y, o["pingqi"], o["ganDeHour"])
    si, yun = c["si"], c["yun"]
    qe = QI_EL[si]
    qb = qiBounds(Y, o)
    ys, ye = qb[0], qb[6]

    def shift(cc, yy):
        if o["zhongyunShift"] == "xuanzhu-strict":
            return XZ_OFF[xzClass(cc)]
        return 0 if (o["zhongyunShift"] != "xuanzhu" or pingQi(cc, yy, o["pingqi"], o["ganDeHour"])["ping"]) else -13 if cc["tai"] else 13
    c1 = core(Y + 1)
    y0 = yunAnchor(Y, o, 0) + shift(c, Y)
    y1 = yunAnchor(Y + 1, o, 0) + shift(c1, Y + 1)
    if o["yunSteps"] == "equal":
        yb = [y0 + k * (y1 - y0) / 5 for k in range(5)]
    else:
        yb = [y0 if i == 0 else yunAnchor(Y, o, i) for i in range(5)]
    yb.append(y1)
    zhuTai = (c["s"] + 2) % 10 < 5

    def taiOf(e):
        return zhuTai == (e % 2 == 0)
    state = "太過" if c["tai"] else "不及"
    gq = c["b"] % 4
    qiKe, yunKe = o["qiSteps"] != "jieqi", o["yunHour"] == "group"
    dh = termJd(300, Y)
    up, dn = (si + 1) % 6, (si + 4) % 6
    xzOn = o["zhongyunShift"] != "none"
    suiYun = {"gan": STEMS[c["s"]], "element": WY_EL[yun], "state": state, "label": f"{WY_EL[yun]}運{state}", "yin": ("太" if c["tai"] else "少") + WY_YIN[yun],
              "ji": (JI_PING if p["ping"] else JI_TAI if c["tai"] else JI_SHAO)[yun] + "之紀", "pingQi": p["ping"], "pingQiReason": p["reason"]}
    if xzOn:
        suiYun["xuanzhuClass"] = xzClass(c)
    if c["tai"]:
        suiYun["ganDeFuMonth"] = None
    else:
        he = (c["s"] + 5) % 10
        mb = 2 + MOD(he - (c["s"] % 5) * 2 - 2, 10)
        suiYun["ganDeFuMonth"] = {"month": STEMS[he] + BRANCHES[mb], "start": isoAt(termJd((315 + 30 * (mb - 2)) % 360, Y), tz), "beforeSheng": c["s"] == 3 or c["g"] in GDF_BEFORE}
    suiYun["huaShu"] = yunShu(yun, c["tai"])
    if c["tai"]:
        suiYun["tongZheng"] = {"yin": "正" + WY_YIN[yun], "kind": "抑平"} if ke(qe) == yun else None
    else:
        suiYun["tongZheng"] = ({"yin": "正" + WY_YIN[yun], "kind": "助運"} if qe == yun else {"yin": "正" + WY_YIN[qe], "kind": "兼化"} if ke(qe) == yun
                               else {"yin": "正" + WY_YIN[qe], "kind": "得政"} if ke(yun) == qe else None)
    dj = (c["g"] + 15) % 60
    ds, db = dj % 10, dj % 12
    zaiQuan = {"qi": QI[c["zq"]], "element": WY_EL[QI_EL[c["zq"]]]}
    if xzOn:
        zaiQuan["hua"] = "正化" if ZHENG_HUA[db] else "對化"

    def zhuyun(i):
        r = {"step": i + 1, "element": WY_EL[i], "yin": WY_YIN[i], "taiShao": "太" if taiOf(i) else "少", "start": isoAt(yb[i], tz), "end": isoAt(yb[i + 1], tz)}
        if yunKe:
            r["ke"] = keLabel(50 * gq + 10 * i)
        return r

    def keyun(i):
        e = (yun + i) % 5
        t = (c["tai"] == (i % 2 == 0)) if o["keyunTaishao"] == "alternate" else taiOf(e)
        r = {"step": i + 1, "element": WY_EL[e], "yin": WY_YIN[e], "taiShao": "太" if t else "少", "start": isoAt(yb[i], tz), "end": isoAt(yb[i + 1], tz)}
        if yunKe:
            r["ke"] = keLabel(50 * gq + 10 * i)
        return r

    def zhuqi(i):
        r = {"step": i + 1, "qi": QI[ZHU_QI[i]], "element": WY_EL[QI_EL[ZHU_QI[i]]], "start": isoAt(qb[i], tz), "end": isoAt(qb[i + 1], tz)}
        if qiKe:
            r["ke"] = keLabel(50 * gq + 175 * i)
        return r

    def keqi(i):
        k = (si + 4 + i) % 6
        r = {"step": i + 1, "qi": QI[k], "element": WY_EL[QI_EL[k]], "start": isoAt(qb[i], tz), "end": isoAt(qb[i + 1], tz), "zhuQi": QI[ZHU_QI[i]], "relation": relation(k, ZHU_QI[i])}
        if qiKe:
            r["ke"] = keLabel(50 * gq + 175 * i)
        return r
    out = {
        "input": inp,
        "yunqiYear": {"year": Y, "ganzhi": gz(c["g"]), "start": isoAt(ys, tz), "end": isoAt(ye, tz)},
        "suiYun": suiYun,
        "siTian": {"qi": QI[si], "element": WY_EL[qe], "hua": "正化" if ZHENG_HUA[c["b"]] else "對化", "huaShu": qiHuaShu(si, c["b"])},
        "zaiQuan": zaiQuan,
        "zhuYun": [zhuyun(i) for i in range(5)],
        "keYun": [keyun(i) for i in range(5)],
        "zhuQi": [zhuqi(i) for i in range(6)],
        "keQi": [keqi(i) for i in range(6)],
        "yearType": yearTypes(c),
        "nanBeiZheng": "南政" if c["s"] % 5 == 0 else "北政",
    }
    nan, jj = c["s"] % 5 == 0, o["maiSchool"] == "jinjian"
    if si == 1:
        pos = "兩寸" if nan else "兩尺"
    elif si == 4:
        pos = "兩尺" if nan else "兩寸"
    elif si == 0:
        pos = "右寸" if nan else "左尺" if jj else "右尺"
    elif si == 2:
        pos = "左寸" if nan else "右尺" if jj else "左尺"
    elif si == 3:
        pos = ("左尺" if jj else "右尺") if nan else "右寸"
    else:
        pos = ("右尺" if jj else "左尺") if nan else "左寸"
    out["maiBuYing"] = {"position": pos, "school": o["maiSchool"], "worstSign": "尺寸反" if c["b"] % 3 == 0 else "陰陽交"}
    out["jianQi"] = {"siTian": {"left": {"qi": QI[up], "step": 4}, "right": {"qi": QI[(si + 5) % 6], "step": 2}},
                     "zaiQuan": {"left": {"qi": QI[dn], "step": 1}, "right": {"qi": QI[(si + 2) % 6], "step": 5}}}
    out["zaiGong"] = None if c["tai"] else ZAI_GONG[yun]
    sbq, jbx = ke(yun) == QI_EL[up], ke(yun) == QI_EL[dn]
    be = QI_EL[up] if sbq else QI_EL[dn]
    out["shengJiang"] = {"shengBuQian": QI[up] if sbq else None, "jiangBuXia": QI[dn] if jbx else None, "days": {"wait": SHENG[be], "max": CHENG[be]} if sbq or jbx else None,
                         "labels": {"sheng": {"qi": QI[up], "tianZhi": TIAN_ZHI[c["b"] % 6]}, "jiang": {"qi": QI[dn], "diZhi": DI_ZHI[c["b"] % 6]}}}
    qs = 6
    if at is not None:
        for i in range(5, -1, -1):
            if at < qb[i + 1]:
                qs = i + 1
    sy = {"yun": YUN_FANG[c["s"]], "siTian": QI_FANG[si]}
    if at is not None:
        add, rem, spec = [], [], SY_STEP[si][qs - 1]
        for t in ([] if spec == "" else spec.split(",")):
            if t[0] == "-":
                rem.append(t[1:])
            else:
                sp = t.find(" ")
                add.append({"herb": t[1:], "dose": None} if sp < 0 else {"herb": t[1:sp], "dose": t[sp + 1:]})
        sy["stepAddition"] = {"step": qs, "base": spec == "", "remove": rem, "add": add}
    out["sanYinFormula"] = sy
    if xzOn:
        nan = c["s"] % 5 == 0
        yn, dyn = yunShu(yun, c["tai"]), yunShu(yun, ds % 2 == 0)
        zk = qiHuaShu(1, c["b"]) if c["s"] == 0 and c["b"] % 6 == 0 else yn
        ze = QI_EL[c["zq"]]
        if not ZHENG_HUA[c["b"]]:
            jt = "小間" if yun == qe or gen(yun) == qe else "大間"
        else:
            jt = "小間" if ke(yun) == qe else None
        if not ZHENG_HUA[db]:
            jz = "大間" if ke(yun) == ze else "小間"
        else:
            jz = "小間" if ke(yun) == ze else None
        out["xuanzhu"] = {
            "siTianZhiTian": {"days": places(JIGONG[c["s"]], c["b"], nan), "ke": f"{'前' if c['tai'] else '後'}{LUOSHU[c['b']] + zk}刻"},
            "yunJoinDays": yn if c["tai"] else 13 + yn,
            "zaiQuan": {"start": isoAt(dh + 15, tz), "note": "≈立春", "diJiazi": gz(dj), "ke": f"{'前' if ds % 2 == 0 else '後'}{LUOSHU[db] + dyn}刻",
                        "daysToGovern": places(JIGONG[ds], db, ZHENG_HUA[db]), "jianWuDays": LUOSHU[db]},
            "xiaLinDays": 8 if c["g"] == 41 else qiHuaShu(si, c["b"]) + yn,
            "jianHua": {"siTian": jt, "zaiQuan": jz},
        }
    out["shengFu"] = None if c["tai"] else {"sheng": WY_EL[(yun + 3) % 5], "shengSteps": [1, 2, 3], "fu": WY_EL[gen(yun)], "fuSteps": [4, 5, 6], "likeTai": "太" + WY_YIN[(yun + 3) % 5]}
    out["zaiGongStar"] = None if c["tai"] else ZAI_GONG_STAR[yun]
    sc = []
    if c["tai"] and ke(qe) != yun:
        sc.append("xuanzhu")
    if c["g"] in LU_YI:
        sc.append("lu")
    out["ganRouShiShou"] = {"candidate": True, "schools": sc, "yi": WY_EL[yun] + "疫", "early": Y + 2, "late": Y + 3} if sc else None
    out["tuoLin"] = c["g"] in TUO_LIN
    out["tianShaWindow"] = {"start": isoAt(dh - 13, tz), "end": isoAt(dh, tz)} if c["g"] in TIAN_SHA else None
    m = 9 if si == 5 else 6 if si == 4 else 5 if si == 2 else 12 if si == 0 else 3
    prev = m == 12
    out["huaYuan"] = {"month": ("年前" if prev else "") + MONTH_CN[m - 1], "start": isoAt(termJd((285 + 30 * m) % 360, Y - 1 if prev else Y), tz),
                      "end": isoAt(termJd((315 + 30 * m) % 360, Y), tz), "element": WY_EL[qe]}
    if at is not None:
        ys2 = 6
        for i in range(4, -1, -1):
            if at < yb[i + 1]:
                ys2 = i + 1
        if at < yb[0]:
            ys2 = 0
        out["current"] = {"zhuYunStep": ys2, "keYunStep": ys2, "qiStep": qs, "governs": "天氣" if qs <= 3 else "地氣"}
    out["conventions"] = {"yearStart": o["yearStart"], "yunSteps": o["yunSteps"], "keyunTaishao": o["keyunTaishao"], "pingqi": o["pingqi"], "zhongyunShift": o["zhongyunShift"],
                          "qiSteps": o["qiSteps"], "yunHour": o["yunHour"], "ganDeHour": o["ganDeHour"], "maiSchool": o["maiSchool"]}
    out["sources"] = sources(o)
    return out
