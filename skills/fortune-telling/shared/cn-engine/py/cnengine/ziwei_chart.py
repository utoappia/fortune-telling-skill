# 紫微斗數 命盤 picture: a standalone SVG of the classic square chart, drawn from the `ziwei` JSON (the command's own output).
# Port of ts/src/ziwei_chart.ts (byte-identical SVG): all geometry is integer, numbers printed as ints.
from .svg_util import xmlEsc, w100, chars
from western.jscompat import UNDEF, js_str, js_mod

W, PAD, CS = 960, 10, 235
COL, ROW = [2, 1, 0, 0, 0, 0, 1, 2, 3, 3, 3, 3], [3, 3, 3, 2, 1, 0, 0, 0, 0, 1, 2, 3]
BR = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
SH = ["祿", "權", "科", "忌"]
LUCKY = ["左輔", "右弼", "文昌", "文曲", "天魁", "天鉞", "祿存", "天馬"]
MONTH_ZH = ["正月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "冬月", "臘月"]
DIG = "一二三四五六七八九十"
FONT = "'PingFang TC','Noto Sans CJK TC','Microsoft JhengHei','Source Han Sans TC',sans-serif"
THEMES = {
    "light": {"bg": "#f6f1e7", "cell": "#fffdf8", "line": "#b8a98f", "fg": "#2a2118", "mu": "#7a6d5c", "mj": "#a3192e", "ax": "#1f4f96", "ml": "#4d4a46", "mn": "#5c6b40",
              "br": "#9a7432", "pm": "#c0392b", "dec": "#d48a00", "yr": "#e0f1ec", "yrs": "#2a9d8f", "bt": "#ffffff", "sh": ["#1e8a4c", "#8338c8", "#1f6fd1", "#d23a3a"]},
    "dark": {"bg": "#13151a", "cell": "#1c1f26", "line": "#4b5261", "fg": "#ece7de", "mu": "#a39b8e", "mj": "#ff8f8f", "ax": "#8ab8ff", "ml": "#c9c4bb", "mn": "#a9c08a",
             "br": "#d8b47a", "pm": "#ff7b6b", "dec": "#f0a830", "yr": "#183a3d", "yrs": "#4fd1c5", "bt": "#111318", "sh": ["#3fcf7f", "#c18cff", "#5aa8ff", "#ff6e6e"]},
}


def dayZh(d):
    return "初" + DIG[d - 1] if d <= 10 else "十" + DIG[d - 11] if d < 20 else "二十" if d == 20 else "廿" + DIG[d - 21] if d < 30 else "三十"


def pad2(n):
    return ("0" if n < 10 else "") + js_str(n)


def str_(x):
    return x if isinstance(x, str) else ""


def _get(d, k):
    """d.k for a JSON object (None if absent / undefined)."""
    if not isinstance(d, dict):
        return None
    v = d.get(k)
    return None if v is UNDEF else v


def _idx(a, v):
    return a.index(v) if v in a else -1


def renderZiweiChart(d, sp):
    """sp: {size, dark, title, options}."""
    T = THEMES["dark"] if sp["dark"] else THEMES["light"]
    out = []
    P = out.append
    hz = _get(d, "horoscope")
    dec = _get(hz, "decadal") if hz else None
    yr = hz["yearly"] if hz else None
    decB = _idx(BR, str_(dec["palace"])) if dec else -1
    yrB = _idx(BR, str_(yr["palace"])) if yr else -1
    mlB = _idx(BR, str_(hz["minorLimit"]["palace"])) if hz and hz.get("minorLimit") else -1
    moB = _idx(BR, str_(hz["monthly"]["palace"])) if hz else -1

    def flowOf(layer, star):
        o = []
        if not layer:
            return o
        for k in range(4):
            if str_(layer["sihua"].get("化" + SH[k])) == star:
                o.append(k)
        return o

    def layerName(layer, b):
        if not layer:
            return ""
        for n in layer["palaces"]:
            if str_(layer["palaces"][n]) == BR[b]:
                return n
        return ""

    size = sp["size"]
    P(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {W} {W}">')
    P(f"<title>{xmlEsc(sp['title'])}</title>")
    P(f"<style>text{{font-family:{FONT};fill:{T['fg']}}}.m{{text-anchor:middle}}.e{{text-anchor:end}}.b{{font-weight:bold}}"
      + f".mu{{fill:{T['mu']}}}.mj{{fill:{T['mj']};font-weight:bold}}.ax{{fill:{T['ax']}}}.ml{{fill:{T['ml']}}}.mn{{fill:{T['mn']}}}.br{{fill:{T['br']}}}.pm{{fill:{T['pm']}}}"
      + f".bt{{fill:{T['bt']};font-weight:bold}}.s0{{fill:{T['sh'][0]}}}.s1{{fill:{T['sh'][1]}}}.s2{{fill:{T['sh'][2]}}}.s3{{fill:{T['sh'][3]}}}.dc{{fill:{T['dec']}}}.yc{{fill:{T['yrs']}}}</style>")
    P(f'<rect width="{W}" height="{W}" fill="{T["bg"]}"/>')

    # ---------------------------------------------------------------- the twelve palaces
    for p in d["palaces"]:
        b = p["index"]
        x0, y0 = PAD + COL[b] * CS, PAD + ROW[b] * CS
        x1, y1 = x0 + CS, y0 + CS
        isMing = str_(p["name"]) == "命宮"
        P("<g>")
        P(f'<rect x="{x0}" y="{y0}" width="{CS}" height="{CS}" fill="{T["yr"] if b == yrB else T["cell"]}" stroke="{T["line"]}" stroke-width="1"/>')
        if b == decB:
            P(f'<rect x="{x0 + 3}" y="{y0 + 3}" width="{CS - 6}" height="{CS - 6}" fill="none" stroke="{T["dec"]}" stroke-width="3"/>')
        A, Bc = [], []
        for s in p["stars"]:
            nm, ty = str_(s["name"]), str_(s["type"])
            badges = []
            if "sihua" in s and s["sihua"] is not UNDEF:
                badges.append(_idx(SH, str_(s["sihua"])))
            for k in flowOf(dec, nm):
                badges.append(4 + k)
            for k in flowOf(yr, nm):
                badges.append(8 + k)
            bright = chars(str_(s["brightness"])) if "brightness" in s and s["brightness"] is not UNDEF else []
            if ty == "major":
                A.append({"name": chars(nm), "cls": "mj", "fs": 19, "lh": 20, "cw": 24, "bright": bright, "badges": badges})
            elif ty == "minor":
                A.append({"name": chars(nm), "cls": "ax" if nm in LUCKY else "ml", "fs": 16, "lh": 17, "cw": 20, "bright": bright, "badges": badges})
            else:
                Bc.append({"name": chars(nm), "cls": "mn", "fs": 13, "lh": 14, "cw": 16, "bright": bright, "badges": badges})

        def colH(c):
            return len(c["name"]) * c["lh"] + (len(c["bright"]) * 12 + 2 if len(c["bright"]) > 0 else 0) + len(c["badges"]) * 16
        bottomH = 80 if hz else 60
        limit = y1 - bottomH

        def place(cols, top, pos):
            x, y, bandH = x0 + 6, top, 0
            for c in cols:
                if x + c["cw"] > x1 - 6 and x > x0 + 6:
                    y += bandH + 4
                    x = x0 + 6
                    bandH = 0
                pos.append([x, y])
                x += c["cw"]
                h = colH(c)
                if h > bandH:
                    bandH = h
            return y + bandH
        posA = []
        endA = place(A, y0 + 6, posA)
        posB = []
        topB = endA + 6 if len(A) > 0 else y0 + 6
        LV = [[13, 14, 16], [12, 13, 15], [11, 12, 13], [10, 11, 12]]
        for lv in range(4):
            for c in Bc:
                c["fs"], c["lh"], c["cw"] = LV[lv][0], LV[lv][1], LV[lv][2]
            posB = []
            if place(Bc, topB, posB) <= limit:
                break

        def drawCol(c, x, y):
            cx = x + (c["cw"] >> 1)
            yy = y
            for ch in c["name"]:
                P(f'<text x="{cx}" y="{yy + c["fs"] - 2}" font-size="{c["fs"]}" class="m {c["cls"]}">{xmlEsc(ch)}</text>')
                yy += c["lh"]
            if len(c["bright"]) > 0:
                yy += 2
                for ch in c["bright"]:
                    P(f'<text x="{cx}" y="{yy + 10}" font-size="11" class="m br">{xmlEsc(ch)}</text>')
                    yy += 12
            for g in c["badges"]:
                layer, k = g >> 2, g & 3
                col = T["sh"][k]
                if layer == 0:
                    P(f'<rect x="{cx - 7}" y="{yy + 1}" width="14" height="14" rx="3" fill="{col}"/><text x="{cx}" y="{yy + 12}" font-size="11" class="m bt">{SH[k]}</text>')
                elif layer == 1:
                    P(f'<rect x="{cx - 7}" y="{yy + 1}" width="14" height="14" rx="1" fill="{T["cell"]}" stroke="{col}" stroke-width="1.5"/><text x="{cx}" y="{yy + 12}" font-size="11" class="m b s{k}">{SH[k]}</text>')
                else:
                    P(f'<circle cx="{cx}" cy="{yy + 8}" r="7" fill="{T["cell"]}" stroke="{col}" stroke-width="1.5"/><text x="{cx}" y="{yy + 12}" font-size="11" class="m b s{k}">{SH[k]}</text>')
                yy += 16
        for i in range(len(A)):
            drawCol(A[i], posA[i][0], posA[i][1])
        for i in range(len(Bc)):
            drawCol(Bc[i], posB[i][0], posB[i][1])
        # flow markers (with --target): 大限 / 流年 palace names, 小限, 流月
        if hz:
            mx = [x0 + 6]

            def pill(label, fill, cls):
                w = (w100(label) * 12 + 99) // 100
                P(f'<rect x="{mx[0]}" y="{y1 - 76}" width="{w + 8}" height="17" rx="8" fill="{fill}"/><text x="{mx[0] + 4}" y="{y1 - 63}" font-size="12" class="{cls}">{xmlEsc(label)}</text>')
                mx[0] += w + 12
            dn, yn = layerName(dec, b), layerName(yr, b)
            if dn != "":
                pill("大" + chars(dn)[0], T["dec"] if b == decB else T["cell"], "bt" if b == decB else "b dc")
            if yn != "":
                pill("年" + chars(yn)[0], T["yrs"] if b == yrB else T["cell"], "bt" if b == yrB else "b yc")
            if b == mlB:
                pill("小限", T["cell"], "mu")
            if b == moB:
                pill("流月", T["cell"], "mu")
        ages = "小限"
        for a in p["ages"]:
            ages += " " + str(a)
        P(f'<text x="{x0 + 6}" y="{y1 - 46}" font-size="10" class="mu">{ages}</text>')
        P(f'<text x="{x0 + 6}" y="{y1 - 28}" font-size="11" class="mu">{xmlEsc(str_(p["boshi"]) + " " + str_(p["suiqian"]) + " " + str_(p["jiangqian"]))}</text>')
        P(f'<text x="{x1 - 6}" y="{y1 - 28}" font-size="12" class="e br">{xmlEsc(str_(p["changsheng"]))}</text>')
        P(f'<text x="{x0 + 6}" y="{y1 - 9}" font-size="12">大限 {p["decadal"][0]}–{p["decadal"][1]}</text>')
        P(f'<text x="{x1 - 6}" y="{y1 - 9}" font-size="13" class="e mu">{xmlEsc(str_(p["stem"]) + str_(p["branch"]))}</text>')
        P(f'<text x="{x1 - 37}" y="{y1 - 9}" font-size="16" class="e b{" pm" if isMing else ""}">{xmlEsc(str_(p["name"]))}</text>')
        if p.get("isBody") is True:
            P(f'<rect x="{x1 - 91}" y="{y1 - 23}" width="16" height="16" rx="3" fill="{T["pm"]}"/><text x="{x1 - 83}" y="{y1 - 11}" font-size="11" class="m bt">身</text>')
        P("</g>")

    # ---------------------------------------------------------------- centre block
    c0, c1 = PAD + CS, PAD + 3 * CS
    cw = c1 - c0
    P(f'<rect x="{c0}" y="{c0}" width="{cw}" height="{cw}" fill="{T["cell"]}" stroke="{T["line"]}" stroke-width="1"/>')
    tf = 24
    tw = w100(sp["title"])
    if tw * tf > (cw - 40) * 100:
        tf = int((cw - 40) * 100 / tw)
        if tf < 10:
            tf = 10
    P(f'<text x="{c0 + (cw >> 1)}" y="{c0 + 44}" font-size="{tf}" class="m b">{xmlEsc(sp["title"])}</text>')
    lx = c0 + 24
    ly = [c0 + 84]

    def line(label, body):
        P(f'<text x="{lx}" y="{ly[0]}" font-size="14"><tspan class="mu">{label}</tspan>　{body}</text>')
        ly[0] += 24
    inp = _get(d, "input")
    if inp is None:
        inp = {}
    g = "女" if str_(d.get("gender")) == "female" else "男"
    line("性別", f"{g}　{xmlEsc(str_(d.get('yinYang')))}")
    if _get(inp, "solarDate") is not None:
        line("陽曆", f"{xmlEsc(str_(inp['solarDate']))}（以農曆輸入，{xmlEsc(str_(inp.get('hour')))}）")
    else:
        tzo = _get(inp, "tzOffsetMinutes")
        off = tzo if isinstance(tzo, (int, float)) and not isinstance(tzo, bool) else 0
        ao = -off if off < 0 else off
        mode = str_(inp.get("timeMode"))
        line("陽曆", f"{xmlEsc(str_(inp.get('localDate')))} {xmlEsc(str_(inp.get('effectiveTime')))}（UTC{'-' if off < 0 else '+'}{pad2(int(ao / 60))}:{pad2(js_mod(ao, 60))}{' ' + xmlEsc(mode) if mode != '' and mode != 'clock' else ''}）")
    lu = d["lunar"]
    line("農曆", f"{lu['year']} {xmlEsc(str_(d.get('yearPillar')))}年 {'閏' if lu['leap'] is True else ''}{MONTH_ZH[lu['month'] - 1]}{dayZh(lu['day'])} {xmlEsc(str_(d.get('hour')))}")
    line("五行局", f"{xmlEsc(str_(d.get('fiveElementsClass')))}　<tspan class=\"mu\">命主</tspan> {xmlEsc(str_(d.get('mingZhu')))}　<tspan class=\"mu\">身主</tspan> {xmlEsc(str_(d.get('shenZhu')))}")
    line("命宮", f"{xmlEsc(str_(d.get('mingPalace')))}　<tspan class=\"mu\">身宮</tspan> {xmlEsc(str_(d.get('bodyPalace')))}")

    def shLine(s):
        o = ""
        for k in range(4):
            o += (" " if k > 0 else "") + xmlEsc(str_(s.get("化" + SH[k]))) + f'<tspan class="b s{k}">{SH[k]}</tspan>'
        return o
    yp = chars(str_(d.get("yearPillar")))
    line("生年四化", f"{xmlEsc(yp[0] if yp else '')}　{shLine(d['sihua'])}")
    # 設定: the options, joined with " · " and wrapped to the centre width (380 px at 14 px)
    st = {"cur": "", "first": True}

    def flush():
        if st["first"]:
            line("設定", xmlEsc(st["cur"]))
        else:
            P(f'<text x="{lx + 42}" y="{ly[0]}" font-size="14">{xmlEsc(st["cur"])}</text>')
            ly[0] += 24
        st["first"] = False
    for it in sp["options"]:
        cand = it if st["cur"] == "" else st["cur"] + " · " + it
        if st["cur"] != "" and w100(cand) * 14 > 38000:
            flush()
            st["cur"] = it
        else:
            st["cur"] = cand
    flush()
    if hz:
        ly[0] += 6
        P(f'<line x1="{lx}" y1="{ly[0] - 20}" x2="{c1 - 24}" y2="{ly[0] - 20}" stroke="{T["line"]}" stroke-width="1"/>')
        line("流年", f"{xmlEsc(str_(hz.get('target')))}（農曆 {xmlEsc(str_(hz.get('targetLunar')))}）{xmlEsc(str_(hz.get('targetYear')))}　<tspan class=\"mu\">虛歲</tspan> {hz['nominalAge']}")
        if dec:
            line("童限" if "childLimit" in dec else "大限", f"{xmlEsc(str_(dec['palace']))}宮 {dec['range'][0]}–{dec['range'][1]}（{xmlEsc(str_(dec['stem']))}）　{shLine(dec['sihua'])}")
        ty = chars(str_(hz.get("targetYear")))
        line("流年命", f"{xmlEsc(str_(yr['palace']))}宮（{xmlEsc(ty[0] if ty else '')}）　{shLine(yr['sihua'])}")
        line("小限", f"{xmlEsc(str_(hz['minorLimit']['palace'])) + '宮' if hz.get('minorLimit') else '—'}　<tspan class=\"mu\">流月</tspan> {xmlEsc(str_(hz['monthly']['palace']))}宮（{MONTH_ZH[hz['monthly']['month'] - 1]}，{xmlEsc(str_(hz['monthly']['stem']))}）")
    # legend
    ly0 = c1 - 58
    P(f'<line x1="{lx}" y1="{ly0 - 22}" x2="{c1 - 24}" y2="{ly0 - 22}" stroke="{T["line"]}" stroke-width="1"/>')
    for k in range(4):
        x = lx + k * 52
        P(f'<rect x="{x}" y="{ly0 - 12}" width="14" height="14" rx="3" fill="{T["sh"][k]}"/><text x="{x + 7}" y="{ly0 - 1}" font-size="11" class="m bt">{SH[k]}</text><text x="{x + 19}" y="{ly0}" font-size="12" class="mu">化{SH[k]}</text>')
    P(f'<text x="{lx + 214}" y="{ly0}" font-size="12" class="mu">廟旺得利平不陷 = 亮度</text>')
    ly1 = ly0 + 24
    P(f'<rect x="{lx}" y="{ly1 - 12}" width="14" height="14" rx="3" fill="{T["mu"]}"/><text x="{lx + 19}" y="{ly1}" font-size="12" class="mu">生年</text>')
    if hz:
        P(f'<rect x="{lx + 56}" y="{ly1 - 12}" width="14" height="14" rx="1" fill="{T["cell"]}" stroke="{T["mu"]}" stroke-width="1.5"/><text x="{lx + 75}" y="{ly1}" font-size="12" class="mu">大限</text>')
        P(f'<circle cx="{lx + 119}" cy="{ly1 - 5}" r="7" fill="{T["cell"]}" stroke="{T["mu"]}" stroke-width="1.5"/><text x="{lx + 131}" y="{ly1}" font-size="12" class="mu">流年</text>')
        P(f'<rect x="{lx + 172}" y="{ly1 - 12}" width="22" height="14" fill="none" stroke="{T["dec"]}" stroke-width="3"/><text x="{lx + 199}" y="{ly1}" font-size="12" class="mu">大限命宮</text>')
        P(f'<rect x="{lx + 260}" y="{ly1 - 12}" width="22" height="14" fill="{T["yr"]}" stroke="{T["line"]}" stroke-width="1"/><text x="{lx + 287}" y="{ly1}" font-size="12" class="mu">流年命宮</text>')
    sx = lx + 348 if hz else lx + 56
    P(f'<rect x="{sx}" y="{ly1 - 12}" width="14" height="14" rx="3" fill="{T["pm"]}"/><text x="{sx + 7}" y="{ly1 - 1}" font-size="11" class="m bt">身</text><text x="{sx + 19}" y="{ly1}" font-size="12" class="mu">身宮</text>')
    P("</svg>")
    return "\n".join(out) + "\n"
