# Shared helpers for the SVG chart pictures (ziwei-chart, qimen-chart).  Port of ts/src/svg_util.ts (outputs byte for byte).


def xmlEsc(s):
    o = []
    for ch in s:
        o.append("&amp;" if ch == "&" else "&lt;" if ch == "<" else "&gt;" if ch == ">" else "&quot;" if ch == "\"" else "&apos;" if ch == "'" else ch)
    return "".join(o)


def w100(s):
    """Estimated width in hundredths of an em: CJK and full-width 100, ASCII 56 (space 30), anything else 60."""
    w = 0
    for ch in s:
        c = ord(ch)
        w += 30 if c == 32 else 56 if c < 128 else 100 if c >= 0x2e80 else 60
    return w


def chars(s):
    """Code points of a string (for..of iteration)."""
    return list(s)


def rtrim(s):
    n = len(s)
    while n > 0 and s[n - 1] == " ":
        n -= 1
    return s[:n]


NOSTART = ")]},.;:!?·）」』，。、；：！？"


def wrapText(s, fs, maxPx):
    """Greedy line wrap to `maxPx` at font size `fs` by the w100 estimate (see svg_util.ts)."""
    toks = []
    tok, sp = "", False
    for ch in s:
        c = ord(ch)
        if tok == "" and len(toks) > 0 and ch in NOSTART:
            toks[len(toks) - 1] += ch
            continue
        if c == 32:
            tok += ch
            sp = True
            continue
        if c < 128 and not sp:
            tok += ch
            continue
        if tok != "":
            toks.append(tok)
        tok = ""
        sp = False
        if c < 128:
            tok = ch
        else:
            toks.append(ch)
    if tok != "":
        toks.append(tok)
    lines = []
    cur = ""
    for t in toks:
        cand = cur + t
        if cur != "" and w100(rtrim(cand)) * fs > maxPx * 100:
            lines.append(rtrim(cur))
            cur = "" if rtrim(t) == "" else t
        else:
            cur = cand
    if rtrim(cur) != "":
        lines.append(rtrim(cur))
    return lines
