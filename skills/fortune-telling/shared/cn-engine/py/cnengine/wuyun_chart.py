# 五運六氣圖: standalone SVG drawn from the `wuyun` JSON.  Port of ts/src/wuyun_chart.ts (byte-identical SVG): integer geometry
# (tenths of a degree, integer sine table, times as integer seconds from the ISO strings), shared text-width estimates.
import re
from .svg_util import xmlEsc, w100, wrapText
from western.jscompat import js_str

W, M, CX, CY, RC = 960, 30, 480, 560, 128
SIN = [0, 17452, 34899, 52336, 69756, 87156, 104528, 121869, 139173, 156434, 173648, 190809, 207912, 224951, 241922, 258819, 275637, 292372, 309017,
       325568, 342020, 358368, 374607, 390731, 406737, 422618, 438371, 453990, 469472, 484810, 500000, 515038, 529919, 544639, 559193, 573576, 587785, 601815,
       615661, 629320, 642788, 656059, 669131, 681998, 694658, 707107, 719340, 731354, 743145, 754710, 766044, 777146, 788011, 798636, 809017, 819152, 829038,
       838671, 848048, 857167, 866025, 874620, 882948, 891007, 898794, 906308, 913545, 920505, 927184, 933580, 939693, 945519, 951057, 956305, 961262, 965926,
       970296, 974370, 978148, 981627, 984808, 987688, 990268, 992546, 994522, 996195, 997564, 998630, 999391, 999848, 1000000]
EL = ["木", "火", "土", "金", "水"]
STEP_QI = ["初之氣", "二之氣", "三之氣", "四之氣", "五之氣", "終之氣"]
STEP_YUN = ["初", "二", "三", "四", "終"]
TERMS_DAHAN = ["大寒", "春分", "小滿", "大暑", "秋分", "小雪"]
TERMS_LICHUN = ["立春", "清明", "芒種", "立秋", "寒露", "大雪"]
MONTHS_ZY = ["正月", "三月", "五月", "七月", "九月", "十一月"]
FONT = "'PingFang TC','Noto Sans CJK TC','Microsoft JhengHei','Source Han Sans TC',sans-serif"
THEMES = {
    "light": {"bg": "#f6f1e7", "cen": "#fffdf8", "line": "#b8a98f", "fg": "#2a2118", "mu": "#7a6d5c", "key": "#a3192e", "pt": "#d1495b",
              "fill": ["#dcefd9", "#f9dcd6", "#f3e7c4", "#ebe9e4", "#d9e4f2"], "ink": ["#2e7d32", "#c0392b", "#8a6100", "#5f5a52", "#1f4f96"]},
    "dark": {"bg": "#13151a", "cen": "#1c1f26", "line": "#4b5261", "fg": "#ece7de", "mu": "#a39b8e", "key": "#ff8f8f", "pt": "#ff6b81",
             "fill": ["#22392a", "#43262a", "#3d3622", "#33343a", "#1f2d42"], "ink": ["#6fcf7a", "#ff7b6b", "#e0b44a", "#c9c4bb", "#7fb2ff"]},
}
_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})([+-])(\d{2}):(\d{2})\Z", re.ASCII)


def _s(x):
    return x if isinstance(x, str) else ""


def _arr(x):
    return x if isinstance(x, list) else []


def _o(x):
    return x if isinstance(x, dict) else {}


def elIdx(s):
    return EL.index(s) if s in EL else -1


def fit(s, fs, maxPx):
    w = w100(s)
    if w * fs > maxPx * 100:
        fs = maxPx * 100 // w
        if fs < 9:
            fs = 9
    return fs


def q1(x):
    i, f = x // 10, x % 10
    return SIN[90] if i >= 90 else SIN[i] + (SIN[i + 1] - SIN[i]) * f // 10


def sinT(a):
    a = a % 3600
    q, r = a // 900, a % 900
    return q1(r) if q == 0 else q1(900 - r) if q == 1 else -q1(r) if q == 2 else -q1(900 - r)


def rdiv(a, b):
    return (a + b // 2) // b if a >= 0 else -((-a + b // 2) // b)


def px(r, a):
    return CX + rdiv(r * sinT(a), 1000000)


def py(r, a):
    return CY - rdiv(r * sinT(a + 900), 1000000)


def secs(s):
    m = _ISO.match(s)
    if not m:
        return 0
    y, mo = int(m[1]), int(m[2])
    if mo <= 2:
        y -= 1
        mo += 12
    days = 365 * y + y // 4 - y // 100 + y // 400 + (153 * (mo - 3) + 2) // 5 + int(m[3]) - 1
    off = (int(m[8]) * 60 + int(m[9])) * (-1 if m[7] == "-" else 1)
    return days * 86400 + int(m[4]) * 3600 + int(m[5]) * 60 + int(m[6]) - off * 60


def md(s):
    return s[5:10]


def hm(s):
    return s[0:10] + " " + s[11:16]


def renderWuyunChart(d, sp):
    T = THEMES["dark"] if sp["dark"] else THEMES["light"]
    out = []
    P = out.append
    yy, sy, st, zq, cv = _o(d.get("yunqiYear")), _o(d.get("suiYun")), _o(d.get("siTian")), _o(d.get("zaiQuan")), _o(d.get("conventions"))
    zy, ky, zh, kq = _arr(d.get("zhuYun")), _arr(d.get("keYun")), _arr(d.get("zhuQi")), _arr(d.get("keQi"))
    view = sp["view"]
    showYun, showQi = view != "liuqi", view != "wuyun"
    S, E = secs(_s(yy.get("start"))), secs(_s(yy.get("end")))
    span = E - S if E - S > 0 else 1
    k3 = kq[2] if len(kq) > 2 else {}
    mid = (secs(_s(k3.get("start"))) + secs(_s(k3.get("end")))) // 2

    def ang(t):
        return ((t - mid) * 3600 // span) % 3600

    def sector(r0, r1, a0, a1, fill):
        lg = 1 if a1 - a0 > 1800 else 0
        P(f'<path d="M{px(r1, a0)} {py(r1, a0)}A{r1} {r1} 0 {lg} 1 {px(r1, a1)} {py(r1, a1)}L{px(r0, a1)} {py(r0, a1)}A{r0} {r0} 0 {lg} 0 {px(r0, a0)} {py(r0, a0)}Z" '
          f'fill="{fill}" stroke="{T["line"]}" stroke-width="1"/>')

    def label(r0, r1, a0, a1, lines, maxW):
        am, rm = (a0 + a1) // 2, (r0 + r1) // 2
        x = px(rm, am)
        tot = 0
        for ln in lines:
            tot += ln[1] + 3
        y = py(rm, am) - (tot - 3) // 2
        for t, fs, cls in lines:
            y += fs
            P(f'<text x="{x}" y="{y - 2}" font-size="{fit(t, fs, maxW)}" class="m{cls}">{xmlEsc(t)}</text>')
            y += 3

    def span2(o):
        a0 = ang(secs(_s(o.get("start"))))
        a1 = ang(secs(_s(o.get("end"))))
        if a1 <= a0:
            a1 += 3600
        return a0, a1

    def inkCls(e):
        i = elIdx(e)
        return f" e{i}" if i >= 0 else ""

    def fillOf(e):
        i = elIdx(e)
        return T["fill"][i] if i >= 0 else T["cen"]

    # header
    tf = 26
    tw = w100(sp["title"])
    if tw * tf > (W - 2 * M) * 100:
        tf = (W - 2 * M) * 100 // tw
        if tf < 10:
            tf = 10
    P(f'<text x="{W >> 1}" y="46" font-size="{tf}" class="m b">{xmlEsc(sp["title"])}</text>')
    yv = yy.get("year")
    h1 = f"{js_str(yv) if yv is not None else ''}年 {_s(yy.get('ganzhi'))} · {_s(sy.get('label'))} · 司天 {_s(st.get('qi'))} · 在泉 {_s(zq.get('qi'))}"
    P(f'<text x="{W >> 1}" y="78" font-size="{fit(h1, 16, W - 2 * M)}" class="m">{xmlEsc(h1)}</text>')
    ss, ee = _s(yy.get("start")), _s(yy.get("end"))
    h2 = f"運氣年 {hm(ss)} – {hm(ee)}（UTC{ss[19:]}）· {'立春' if _s(cv.get('yearStart')) == 'lichun' else '正月朔' if _s(cv.get('yearStart')) == 'zhengyue' else '大寒'}交司"
    P(f'<text x="{W >> 1}" y="100" font-size="12" class="m mu">{xmlEsc(h2)}</text>')
    rings = []
    if showQi:
        rings += ["客氣", "主氣"]
    if showYun:
        rings += ["客運", "主運"]
    lg = "外→內："
    for i, r in enumerate(rings):
        lg += (" · " if i else "") + r
    P(f'<text x="{M}" y="132" font-size="12" class="mu">{xmlEsc(lg)}</text>')

    # rings
    RY = [[RC + 6, 250], [250, 370]] if view == "wuyun" else [[RC + 4, 198], [198, 264]]
    RQ = [[RC + 6, 262], [262, 392]] if view == "liuqi" else [[276, 340], [340, 404]]
    ROUT = RQ[1][1] if showQi else RY[1][1]
    if showYun:
        for i in range(min(len(zy), 5)):
            z = _o(zy[i])
            a0, a1 = span2(z)
            el = _s(z.get("element"))
            sector(RY[0][0], RY[0][1], a0, a1, fillOf(el))
            label(RY[0][0], RY[0][1], a0, a1, [[f"主運·{STEP_YUN[i]}", 11, " mu"], [f"{_s(z.get('taiShao'))}{_s(z.get('yin'))} {el}", 15, " b" + inkCls(el)],
                                               [f"{md(_s(z.get('start')))} 起", 11, " mu"]], 120)
        for i in range(min(len(ky), 5)):
            z = _o(ky[i])
            a0, a1 = span2(z)
            el = _s(z.get("element"))
            sector(RY[1][0], RY[1][1], a0, a1, fillOf(el))
            label(RY[1][0], RY[1][1], a0, a1, [[f"客運·{STEP_YUN[i]}", 11, " mu"], [f"{_s(z.get('taiShao'))}{_s(z.get('yin'))} {el}", 15, " b" + inkCls(el)]], 120)
    if showQi:
        for i in range(min(len(zh), 6)):
            z = _o(zh[i])
            a0, a1 = span2(z)
            el = _s(z.get("element"))
            sector(RQ[0][0], RQ[0][1], a0, a1, fillOf(el))
            label(RQ[0][0], RQ[0][1], a0, a1, [["主氣", 11, " mu"], [_s(z.get("qi")), 14, " b" + inkCls(el)]], 110)
        for i in range(min(len(kq), 6)):
            z = _o(kq[i])
            a0, a1 = span2(z)
            el = _s(z.get("element"))
            sector(RQ[1][0], RQ[1][1], a0, a1, fillOf(el))
            label(RQ[1][0], RQ[1][1], a0, a1, [[STEP_QI[i], 11, " mu"], [_s(z.get("qi")), 15, " b" + inkCls(el)], [_s(z.get("relation")), 11, ""]], 110)
        TN = TERMS_LICHUN if _s(cv.get("yearStart")) == "lichun" else MONTHS_ZY if _s(cv.get("yearStart")) == "zhengyue" else TERMS_DAHAN
        for i in range(min(len(zh), 6)):
            st0 = _s(_o(zh[i]).get("start"))
            a = ang(secs(st0))
            P(f'<line x1="{px(RQ[0][0], a)}" y1="{py(RQ[0][0], a)}" x2="{px(ROUT + 8, a)}" y2="{py(ROUT + 8, a)}" stroke="{T["fg"]}" stroke-width="2"/>')
            x, y = px(ROUT + 26, a), py(ROUT + 26, a)
            P(f'<text x="{x}" y="{y - 2}" font-size="12" class="m b">{TN[i]}</text>')
            P(f'<text x="{x}" y="{y + 12}" font-size="12" class="m mu">{md(st0)}</text>')
        TAG = ["在泉左間", "司天右間", "", "司天左間", "在泉右間", ""]
        for i in range(min(len(kq), 6)):
            z = _o(kq[i])
            a0, a1 = span2(z)
            am = (a0 + a1) // 2
            x, y = px(ROUT + 24, am), py(ROUT + 24, am)
            if i == 2:
                P(f'<text x="{x}" y="{y}" font-size="15" class="m b k">司天 {xmlEsc(_s(z.get("qi")))}</text>')
            elif i == 5:
                P(f'<text x="{x}" y="{y + 10}" font-size="15" class="m b k">在泉 {xmlEsc(_s(z.get("qi")))}</text>')
            else:
                P(f'<text x="{x}" y="{y + 4}" font-size="12" class="m mu">{TAG[i]}</text>')
    if showYun and not showQi:
        for i in range(min(len(zy), 5)):
            a = ang(secs(_s(_o(zy[i]).get("start"))))
            P(f'<line x1="{px(RY[0][0], a)}" y1="{py(RY[0][0], a)}" x2="{px(ROUT + 8, a)}" y2="{py(ROUT + 8, a)}" stroke="{T["fg"]}" stroke-width="2"/>')
    # centre
    P(f'<circle cx="{CX}" cy="{CY}" r="{RC}" fill="{T["cen"]}" stroke="{T["line"]}" stroke-width="1"/>')
    P(f'<text x="{CX}" y="{CY - 44}" font-size="38" class="m b">{xmlEsc(_s(yy.get("ganzhi")))}年</text>')
    P(f'<text x="{CX}" y="{CY - 8}" font-size="22" class="m b{inkCls(_s(sy.get("element")))}">{xmlEsc(_s(sy.get("label")))}</text>')
    P(f'<text x="{CX}" y="{CY + 16}" font-size="13" class="m mu">{xmlEsc(_s(sy.get("yin")) + " · " + _s(sy.get("ji")))}</text>')
    yt = ""
    for t in _arr(d.get("yearType")):
        yt += ("·" if yt != "" else "") + _s(t)
    ytd = "—" if yt == "" else yt
    P(f'<text x="{CX}" y="{CY + 42}" font-size="{fit(ytd, 16, 2 * RC - 24)}" class="m b k">{xmlEsc(ytd)}</text>')
    ping = sy.get("pingQi") is True
    P(f'<text x="{CX}" y="{CY + 66}" font-size="14" class="m">{xmlEsc(_s(d.get("nanBeiZheng")) + (" · 平氣" if ping else ""))}</text>')
    cur = d.get("current")
    inp = _o(d.get("input"))
    if cur:
        a = ang(secs(_s(inp.get("local"))))
        P(f'<line x1="{px(RC, a)}" y1="{py(RC, a)}" x2="{px(ROUT + 6, a)}" y2="{py(ROUT + 6, a)}" stroke="{T["pt"]}" stroke-width="3"/>')
        P(f'<circle cx="{px(ROUT + 6, a)}" cy="{py(ROUT + 6, a)}" r="6" fill="{T["pt"]}"/>')

    # footer
    y = CY + 470
    lines = []
    if showYun:
        a, b = "主運　", "客運　"
        for i in range(min(len(zy), 5)):
            z = _o(zy[i])
            a += (" · " if i else "") + f"{STEP_YUN[i]}運 {_s(z.get('taiShao'))}{_s(z.get('yin'))}({_s(z.get('element'))}) {md(_s(z.get('start')))}"
        for i in range(min(len(ky), 5)):
            z = _o(ky[i])
            b += (" · " if i else "") + f"{STEP_YUN[i]}運 {_s(z.get('taiShao'))}{_s(z.get('yin'))}({_s(z.get('element'))})"
        lines += [[a, ""], [b, ""]]
    if showQi:
        for i in range(min(len(kq), 6)):
            z = _o(kq[i])
            lines.append([f"{STEP_QI[i]} {md(_s(z.get('start')))}–{md(_s(z.get('end')))}　主氣 {_s(z.get('zhuQi'))}　客氣 {_s(z.get('qi'))}　{_s(z.get('relation'))}", ""])
        jq = _o(d.get("jianQi"))
        js, jz = _o(jq.get("siTian")), _o(jq.get("zaiQuan"))
        lines.append([f"間氣　司天左間 {_s(_o(js.get('left')).get('qi'))} · 司天右間 {_s(_o(js.get('right')).get('qi'))} · 在泉左間 {_s(_o(jz.get('left')).get('qi'))} · "
                      f"在泉右間 {_s(_o(jz.get('right')).get('qi'))}", ""])
    lines.append([f"年型　{ytd}　·　{_s(d.get('nanBeiZheng'))}　·　平氣：{_s(sy.get('pingQiReason')) if ping else '否'}", ""])
    sj, sf = _o(d.get("shengJiang")), _o(d.get("sanYinFormula"))
    sjt = (f"升不前 {sj['shengBuQian']}" if isinstance(sj.get("shengBuQian"), str) else "") + (f"降不下 {sj['jiangBuXia']}" if isinstance(sj.get("jiangBuXia"), str) else "")
    zg = d.get("zaiGong")
    lines.append([f"災宮　{zg if isinstance(zg, str) else '—'}　·　升降　{'—' if sjt == '' else sjt}　·　三因司天方　{_s(sf.get('yun'))} + {_s(sf.get('siTian'))}", ""])
    if cur:
        qs = cur.get("qiStep")
        lines.append([f"● {hm(_s(inp.get('local')))}（{_s(inp.get('tz'))}）：主運/客運 第{js_str(cur.get('zhuYunStep'))}運 · 第{js_str(qs)}步 "
                      f"{STEP_QI[qs - 1] if isinstance(qs, int) and 1 <= qs <= 6 else ''}", " pt"])
    lines.append([f"交司 {_s(cv.get('yearStart'))} · 運 {_s(cv.get('yunSteps'))} · 客運太少 {_s(cv.get('keyunTaishao'))} · 平氣 {_s(cv.get('pingqi'))} · 中運 {_s(cv.get('zhongyunShift'))}　（參考用）", " mu"])
    for t, cls in lines:
        for ln in wrapText(t, 13, W - 2 * M):
            P(f'<text x="{M}" y="{y}" font-size="13" class="{"fg" if cls == "" else cls[1:]}">{xmlEsc(ln)}</text>')
            y += 20
    H = y + 10
    ink = "".join(f".e{i}{{fill:{T['ink'][i]}}}" for i in range(5))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{sp["size"]}" height="{sp["size"] * H // W}" viewBox="0 0 {W} {H}">\n'
            f'<title>{xmlEsc(sp["title"])}</title>\n'
            f'<style>text{{font-family:{FONT};fill:{T["fg"]}}}.m{{text-anchor:middle}}.b{{font-weight:bold}}.mu{{fill:{T["mu"]}}}.k{{fill:{T["key"]}}}'
            f'.pt{{fill:{T["pt"]}}}.fg{{fill:{T["fg"]}}}{ink}</style>\n'
            f'<rect width="{W}" height="{H}" fill="{T["bg"]}"/>\n'
            + "\n".join(out) + "\n</svg>\n")
