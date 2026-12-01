# 奇門遁甲 board picture: a standalone SVG of the 洛書 3x3 board (south at the top), drawn from the `qimen` JSON.
# Port of ts/src/qimen_chart.ts (byte-identical SVG): integer geometry, shared greedy wrapText.
from .svg_util import xmlEsc, w100, wrapText
from western.jscompat import UNDEF, js_str, js_mod

W, M, CS = 960, 30, 300
PCOL, PROW = [0, 1, 2, 0, 0, 1, 2, 2, 0, 1], [0, 2, 0, 1, 0, 1, 2, 1, 2, 0]
NUM = ["", "一", "二", "三", "四", "五", "六", "七", "八", "九"]
GOOD_GATES, BAD_GATES = ["開門", "休門", "生門"], ["傷門", "死門", "驚門"]
WARN = ["旬空", "擊刑", "入墓", "門迫", "伏吟", "反吟"]
VOID_ZH = {"hour": "時", "day": "日", "month": "月", "year": "年"}
FONT = "'PingFang TC','Noto Sans CJK TC','Microsoft JhengHei','Source Han Sans TC',sans-serif"
THEMES = {
    "light": {"bg": "#f6f1e7", "cell": "#fffdf8", "cen": "#f1ebdf", "line": "#b8a98f", "fg": "#2a2118", "mu": "#7a6d5c", "dt": "#6a4a9c", "st": "#1f4f96", "hs": "#a3192e",
              "es": "#4d4a46", "gd": "#1e8a4c", "bd": "#c0392b", "key": "#b07a12", "warn": "#c0392b", "hr": "#1f6fd1", "nm": "#2a9d8f", "bt": "#ffffff", "yg": "#0e7c86"},
    "dark": {"bg": "#13151a", "cell": "#1c1f26", "cen": "#181b21", "line": "#4b5261", "fg": "#ece7de", "mu": "#a39b8e", "dt": "#c7a8ff", "st": "#8ab8ff", "hs": "#ff8f8f",
             "es": "#c9c4bb", "gd": "#3fcf7f", "bd": "#ff6e6e", "key": "#e0a63a", "warn": "#ff7b6b", "hr": "#5aa8ff", "nm": "#4fd1c5", "bt": "#111318", "yg": "#56c7d0"},
}


def str_(x):
    return x if isinstance(x, str) else ""


def pad2(n):
    return ("0" if n < 10 else "") + js_str(n)


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def fit(s, fs, maxPx):
    """font size that fits `s` into `maxPx` (starting at `fs`, never below 10)"""
    w = w100(s)
    if w * fs > maxPx * 100:
        fs = int(maxPx * 100 / w)
        if fs < 10:
            fs = 10
    return fs


def joinNE(xs, sep):
    """join, adding the separator only after a non-empty prefix (as the C string builder)"""
    s = ""
    for x in xs:
        s += (sep if s != "" else "") + x
    return s


def head(s):
    i = s.find(" (")
    return s if i < 0 else s[0:i]


def _g(d, k):
    if not isinstance(d, dict):
        return None
    v = d.get(k)
    return None if v is UNDEF else v


def renderQimenChart(d, sp):
    T = THEMES["dark"] if sp["dark"] else THEMES["light"]
    out = []
    P = out.append
    pals = d["palaces"] if isinstance(d.get("palaces"), list) else []

    def palOf(n):
        for p in pals:
            if p.get("palace") == n and _num(p.get("palace")):
                return p
        return None

    def pname(n):
        p = palOf(n)
        return (str_(p.get("trigram")) if p else "") + (NUM[n] if _num(n) and 1 <= n <= 9 and n == int(n) else "")
    ju = _g(d, "ju") if _g(d, "ju") is not None else {}
    inp = _g(d, "input") if _g(d, "input") is not None else {}
    nm = _g(d, "nianMing")

    # ---------------------------------------------------------------- header
    tf = 26
    tw = w100(sp["title"])
    if tw * tf > (W - 2 * M) * 100:
        tf = int((W - 2 * M) * 100 / tw)
        if tf < 10:
            tf = 10
    P(f'<text x="{W >> 1}" y="46" font-size="{tf}" class="m b">{xmlEsc(sp["title"])}</text>')
    pl = _g(d, "pillars") or {}
    P(f'<text x="{M}" y="88" font-size="20"><tspan class="mu">年</tspan> {xmlEsc(str_(pl.get("year")))}　<tspan class="mu">月</tspan> {xmlEsc(str_(pl.get("month")))}　'
      + f'<tspan class="mu">日</tspan> {xmlEsc(str_(pl.get("day")))}　<tspan class="mu">時</tspan> {xmlEsc(str_(pl.get("hour")))}</text>')
    jn = ju.get("number") if _num(ju.get("number")) else 0
    P(f'<text x="{W - M}" y="88" font-size="24" class="e b hs">{xmlEsc(str_(ju.get("dun")))}{NUM[jn] if 1 <= jn <= 9 else ""}局</text>')
    zf = _g(d, "zhiFu") or {}
    zs = _g(d, "zhiShi") or {}
    l2 = (f'<tspan class="mu">旬首</tspan> {xmlEsc(str_(d.get("xunShou")))}　<tspan class="mu">值符</tspan> {xmlEsc(str_(zf.get("star")))} → {xmlEsc(pname(zf.get("palace")))}'
          + f'　<tspan class="mu">值使</tspan> {xmlEsc(str_(zs.get("gate")))} → {xmlEsc(pname(zs.get("palace")))}')
    if _g(zs, "hiddenStem") is not None:
        l2 += f'（暗干 {xmlEsc(str_(zs["hiddenStem"]))}）'
    P(f'<text x="{M}" y="120" font-size="16">{l2}</text>')
    jb = []
    if _g(ju, "yuan") is not None:
        jb.append(str_(ju["yuan"]))
    if _g(ju, "term") is not None:
        jb.append(str_(ju["term"]))
    jb.append(str_(ju.get("method")))
    if isinstance(ju.get("futou"), str):
        jb.append("符頭 " + ju["futou"])
    if _num(ju.get("chaoShenDays")) and ju["chaoShenDays"] > 0:
        jb.append("超神 " + js_str(ju["chaoShenDays"]) + "日")
    if ju.get("zhiRun") is True:
        jb.append("置閏")
    P(f'<text x="{W - M}" y="120" font-size="14" class="e mu">{xmlEsc(joinNE(jb, " · "))}</text>')
    info = []
    off = inp.get("tzOffsetMinutes") if _num(inp.get("tzOffsetMinutes")) else 0
    ao = -off if off < 0 else off
    mode = str_(inp.get("timeMode"))
    info.append(f"{str_(inp.get('localDate'))} {str_(inp.get('effectiveTime'))}（UTC{'-' if off < 0 else '+'}{pad2(int(ao / 60))}:{pad2(js_mod(ao, 60))}{' ' + mode if mode != '' and mode != 'clock' else ''}）")
    info.append(head(str_(d["scope"])) if _g(d, "scope") is not None else "時家奇門")
    info.append(head(str_(d.get("plate"))))
    center = _g(d, "center")
    if center:
        info.append(f"寄宮 {pname(center.get('palace'))}")
    vs = "空亡"
    voids = _g(d, "voids")
    if voids:
        for k in voids:
            vs += " " + VOID_ZH.get(k, k)
            for b in voids[k]:
                vs += str_(b)
    info.append(vs)
    info.append("驛馬 " + str_(d.get("horse")))
    y = 148
    for ln in wrapText(joinNE(info, " · "), 13, W - 2 * M):
        P(f'<text x="{M}" y="{y}" font-size="13" class="mu">{xmlEsc(ln)}</text>')
        y += 20

    # ---------------------------------------------------------------- the nine palaces
    top = y - 4
    qin, jiEarth, anyYg = 0, 0, False
    for p in pals:
        if str_(p.get("star")).find("(禽)") >= 0:
            qin = p["palace"]
        if _g(p, "extraEarthStem") is not None:
            jiEarth = p["palace"]
        if _g(p, "yinGan") is not None:
            anyYg = True
    for n in range(1, 10):
        p = palOf(n)
        if not p:
            continue
        x0, y0 = M + PCOL[n] * CS, top + PROW[n] * CS
        x1, y1 = x0 + CS, y0 + CS
        NX, SX = x0 + 100, x0 + 192
        P("<g>")
        P(f'<rect x="{x0}" y="{y0}" width="{CS}" height="{CS}" fill="{T["cen"] if n == 5 else T["cell"]}" stroke="{T["line"]}" stroke-width="1"/>')
        lab = str_(p.get("trigram")) + NUM[n]
        P(f'<text x="{x0 + 12}" y="{y0 + 28}" font-size="20" class="b">{xmlEsc(lab)}</text>')
        if n != 5:
            P(f'<text x="{x0 + 20 + int(w100(lab) * 20 / 100)}" y="{y0 + 28}" font-size="15" class="mu">{xmlEsc(str_(p.get("direction")))}</text>')
        P(f'<text x="{x1 - 12}" y="{y0 + 27}" font-size="13" class="e mu">{xmlEsc(str_(p.get("branches")) + (" " if str_(p.get("branches")) != "" else "") + str_(p.get("element")))}</text>')
        dt = str_(p.get("deity"))
        if dt != "":
            P(f'<text x="{NX}" y="{y0 + 84}" font-size="{fit(dt, 22, 150)}" class="m dt">{xmlEsc(dt)}</text>')
        elif n == 5 and center:
            cy = y0 + 58
            for ln in wrapText(str_(center.get("rule")), 12, CS - 30)[0:3]:
                P(f'<text x="{x0 + 15}" y="{cy}" font-size="12" class="mu">{xmlEsc(ln)}</text>')
                cy += 16
        st = str_(p.get("star"))
        if st != "":
            P(f'<text x="{NX}" y="{y0 + 150}" font-size="{fit(st, 26, 150)}" class="m b st">{xmlEsc(st)}</text>')
        elif n == 5 and qin > 0:
            P(f'<text x="{NX}" y="{y0 + 148}" font-size="15" class="m mu">天禽 → {xmlEsc(pname(qin))}</text>')
        if _g(p, "extraStar") is not None:
            P(f'<text x="{NX}" y="{y0 + 174}" font-size="13" class="m mu">+{xmlEsc(str_(p["extraStar"]))}</text>')
        if str_(p.get("heavenStem")) != "":
            P(f'<text x="{SX}" y="{y0 + 152}" font-size="32" class="m b hs">{xmlEsc(str_(p["heavenStem"]))}</text>')
        if _g(p, "extraHeavenStem") is not None:
            P(f'<text x="{x0 + 230}" y="{y0 + 150}" font-size="20" class="m hs">{xmlEsc(str_(p["extraHeavenStem"]))}</text>')
        gt = str_(p.get("gate"))
        if gt != "":
            P(f'<text x="{NX}" y="{y0 + 222}" font-size="{fit(gt, 26, 150)}" class="m b{" gd" if gt in GOOD_GATES else " bd" if gt in BAD_GATES else ""}">{xmlEsc(gt)}</text>')
        elif n == 5 and jiEarth > 0:
            P(f'<text x="{NX}" y="{y0 + 220}" font-size="16" class="m mu">寄 {xmlEsc(pname(jiEarth))}</text>')
        if str_(p.get("earthStem")) != "":
            P(f'<text x="{SX}" y="{y0 + 224}" font-size="32" class="m es">{xmlEsc(str_(p["earthStem"]))}</text>')
        if _g(p, "extraEarthStem") is not None:
            P(f'<text x="{x0 + 230}" y="{y0 + 222}" font-size="20" class="m es">{xmlEsc(str_(p["extraEarthStem"]))}</text>')
        if _g(p, "hiddenStem") is not None:
            P(f'<rect x="{x0 + 256}" y="{y0 + 203}" width="30" height="22" rx="4" fill="none" stroke="{T["mu"]}" stroke-width="1"/><text x="{x0 + 271}" y="{y0 + 219}" font-size="12" class="m mu">暗{xmlEsc(str_(p["hiddenStem"]))}</text>')
        if _g(p, "yinGan") is not None:
            P(f'<text x="{x0 + 226}" y="{y0 + 152 if n == 5 else y0 + 86}" font-size="22" class="m yg"><tspan font-size="13" class="mu">隱</tspan>{xmlEsc(str_(p["yinGan"]) + str_(p.get("extraYinGan")))}</text>')
        pills = []
        for f in (p["flags"] if isinstance(p.get("flags"), list) else []):
            s = str_(f)
            kind = 4
            if s == "值符" or s == "值使":
                kind = 0
            elif s == "驛馬":
                kind = 2
            else:
                for w in WARN:
                    if s.find(w) >= 0:
                        kind = 1
            pills.append({"label": "空亡" if s == "旬空" else s, "kind": kind})
        if nm:
            def has(o):
                if not o or not isinstance(o.get("heavenPalaces"), list):
                    return False
                for q in o["heavenPalaces"]:
                    if q == n and _num(q):
                        return True
                return False
            if has(nm.get("benMing")):
                pills.append({"label": "本命", "kind": 3})
            xn = nm["xingNian"] if isinstance(nm.get("xingNian"), list) else []
            if len(xn) > 0 and has(xn[0]):
                pills.append({"label": "行年", "kind": 3})
            if len(xn) > 1 and str_(xn[1].get("ganzhi")) != str_(xn[0].get("ganzhi")) and has(xn[1]):
                pills.append({"label": "行年②", "kind": 3})
        pos = []
        px, row = x0 + 10, 0
        for q in pills:
            w = (w100(q["label"]) * 12 + 99) // 100 + 12
            if px + w > x1 - 10 and px > x0 + 10:
                row += 1
                px = x0 + 10
            pos.append([px, row, w])
            px += w + 5
        rows = row + 1 if len(pills) > 0 else 0
        for i in range(len(pills)):
            q = pills[i]
            qx, qr, qw = pos[i]
            qy = y1 - 30 - (rows - 1 - qr) * 25
            k = q["kind"]
            fill = T["key"] if k == 0 else T["nm"] if k == 3 else T["cell"]
            stroke = T["warn"] if k == 1 else T["hr"] if k == 2 else T["mu"] if k == 4 else fill
            cls = "bt" if k == 0 or k == 3 else "wn" if k == 1 else "hr" if k == 2 else "mu"
            P(f'<rect x="{qx}" y="{qy}" width="{qw}" height="20" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1"/><text x="{qx + (qw >> 1)}" y="{qy + 15}" font-size="12" class="m {cls}">{xmlEsc(q["label"])}</text>')
        P("</g>")

    # ---------------------------------------------------------------- footer
    yy = [top + 3 * CS + 34]
    LX = M + 56
    LW = W - M - LX

    def section(label, text):
        first = True
        for ln in wrapText(text, 14, LW):
            if first and label != "":
                P(f'<text x="{M}" y="{yy[0]}" font-size="14" class="b mu">{label}</text>')
            P(f'<text x="{LX}" y="{yy[0]}" font-size="14">{xmlEsc(ln)}</text>')
            yy[0] += 22
            first = False
    gp = d["globalPatterns"] if isinstance(d.get("globalPatterns"), list) else []
    gs = joinNE([str_(x) for x in gp], "；")
    section("格局", gs if gs != "" else "—")
    if nm:
        def at(o):
            s = f"{str_(o.get('ganzhi'))}（{str_(o.get('symbol'))}）天盤 "
            any_ = False
            for q in (o["heavenPalaces"] if isinstance(o.get("heavenPalaces"), list) else []):
                s += ("、" if any_ else "") + pname(q)
                any_ = True
            if not any_:
                s += "—"
            return s + f" · 支 {pname(o.get('branchPalace'))}"
        section("年命", f"{js_str(nm.get('birthYear', UNDEF))} {'女' if str_(nm.get('sex')) == 'female' else '男'} 虛歲 {js_str(nm.get('nominalAge', UNDEF))}（{js_str(nm.get('chartYear', UNDEF))}）　本命 {at(nm['benMing'])}")
        xn = nm["xingNian"] if isinstance(nm.get("xingNian"), list) else []
        for i in range(len(xn)):
            section("", f"行年{'①' if i == 0 else '②'} {at(xn[i])}　{str_(xn[i].get('rule'))}")
    jp = []
    if _g(ju, "termUtc") is not None:
        jp.append(f"{str_(ju.get('term'))} 交節 {str_(ju['termUtc'])}")
    if _g(ju, "formula") is not None:
        jp.append(f"農曆 {str_(ju.get('lunar'))} {str_(ju['formula'])}")
    if _g(ju, "blockYear") is not None:
        jp.append(f"blockYear {js_str(ju['blockYear'])}")
    if _g(ju, "rule") is not None:
        jp.append(str_(ju["rule"]))
    if center:
        jp.append(str_(center.get("rule")))
    if len(jp) > 0:
        section("起局", joinNE(jp, "；"))
    for note in (_g(d, "centerNote"), _g(d, "hiddenStemNote"), _g(d, "yinGanNote")):
        if note is None:
            continue
        first = True
        for ln in wrapText(str_(note), 12, LW):
            if first:
                P(f'<text x="{M}" y="{yy[0]}" font-size="12" class="b mu">注</text>')
            P(f'<text x="{LX}" y="{yy[0]}" font-size="12" class="mu">{xmlEsc(ln)}</text>')
            yy[0] += 18
            first = False
    # legend
    yy[0] += 8
    y = yy[0]
    P(f'<line x1="{M}" y1="{y - 18}" x2="{W - M}" y2="{y - 18}" stroke="{T["line"]}" stroke-width="1"/>')
    lx = [M]

    def ltext(s, cls):
        P(f'<text x="{lx[0]}" y="{y}" font-size="12" class="{cls}">{xmlEsc(s)}</text>')
        lx[0] += (w100(s) * 12 + 99) // 100 + 6
    ltext("開休生", "b gd"); ltext("吉門", "mu"); lx[0] += 8
    ltext("傷死驚", "b bd"); ltext("凶門", "mu"); lx[0] += 8
    ltext("杜景", "b"); ltext("中平", "mu"); lx[0] += 8

    def lpill(label, kind, text):
        w = (w100(label) * 12 + 99) // 100 + 12
        fill = T["key"] if kind == 0 else T["nm"] if kind == 3 else T["cell"]
        stroke = T["warn"] if kind == 1 else T["hr"] if kind == 2 else fill
        P(f'<rect x="{lx[0]}" y="{y - 14}" width="{w}" height="18" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1"/><text x="{lx[0] + (w >> 1)}" y="{y}" font-size="12" class="m {"bt" if kind == 0 or kind == 3 else "wn" if kind == 1 else "hr"}">{xmlEsc(label)}</text>')
        lx[0] += w + 5
        ltext(text, "mu")
        lx[0] += 8
    lpill("值符", 0, "值符/值使宮")
    lpill("空亡", 1, "空亡 擊刑 入墓 門迫 伏吟 反吟")
    lpill("驛馬", 2, "驛馬")
    if nm:
        lpill("本命", 3, "年命 (本命/行年)")
    y += 22
    P(f'<text x="{M}" y="{y}" font-size="12" class="mu">{xmlEsc("每宮：上 八神 · 中 九星 + 天盤干（紅）· 下 八門 + 地盤干 · 小字 = 中五寄宮之干/星 · 暗X = 暗干" + (" · 隱X = 陰盤隱干（引干）" if anyYg else ""))}</text>')
    H = y + 18
    size = sp["size"]
    head0 = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{int(size * H / W)}" viewBox="0 0 {W} {H}">\n'
             + f"<title>{xmlEsc(sp['title'])}</title>\n"
             + f"<style>text{{font-family:{FONT};fill:{T['fg']}}}.m{{text-anchor:middle}}.e{{text-anchor:end}}.b{{font-weight:bold}}"
             + f".mu{{fill:{T['mu']}}}.dt{{fill:{T['dt']}}}.st{{fill:{T['st']}}}.hs{{fill:{T['hs']}}}.es{{fill:{T['es']}}}.gd{{fill:{T['gd']}}}.bd{{fill:{T['bd']}}}"
             + f".wn{{fill:{T['warn']}}}.hr{{fill:{T['hr']}}}.bt{{fill:{T['bt']};font-weight:bold}}{'.yg{fill:' + T['yg'] + '}' if anyYg else ''}</style>\n"
             + f'<rect width="{W}" height="{H}" fill="{T["bg"]}"/>\n')
    return head0 + "\n".join(out) + "\n</svg>\n"
