#!/usr/bin/env python3
"""tarot (Python port of ../ts/tarot.ts, the reference): draws, spreads, card data and Liz Dean's number rules.
Must print byte-identical output to the TypeScript engine (tests/compare_ts_py.py). Pure standard library, Python >= 3.8.
The deck and spread data are embedded in tarot_data.py (generated from ../../data/*.json by tools/gen_data.py) and the
help text in tarot_help.py (generated from the TS HELP by tools/sync_help.py), so this file runs on its own anywhere.
Usage: python3 tarot.py <command> [flags] -> JSON (see `help`)."""
import json, os, re, secrets, sys

sys.dont_write_bytecode = True  # keep the engine folder free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tarot_data import DECK_JSON, SPREADS_JSON  # noqa: E402
from tarot_help import HELP  # noqa: E402

DECK = json.loads(DECK_JSON)
SPREADS = json.loads(SPREADS_JSON)["spreads"]
CARDS = DECK["cards"]


class UsageError(Exception):
    pass


def fail(m):
    raise UsageError(m)


# ---------------------------------------------------------------- JSON exactly like JSON.stringify(x, null, indent)
def _jstr(s):
    out = ['"']
    for ch in s:
        o = ord(ch)
        if ch == '"':
            out.append('\\"')
        elif ch == "\\":
            out.append("\\\\")
        elif o < 0x20:
            out.append({8: "\\b", 9: "\\t", 10: "\\n", 12: "\\f", 13: "\\r"}.get(o) or "\\u%04x" % o)
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def dumps(v, indent, level=0):
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else repr(v)
    if isinstance(v, str):
        return _jstr(v)
    if isinstance(v, list):
        if not v:
            return "[]"
        if not indent:
            return "[" + ",".join(dumps(x, indent) for x in v) + "]"
        pad = " " * (indent * (level + 1))
        return "[\n" + ",\n".join(pad + dumps(x, indent, level + 1) for x in v) + "\n" + " " * (indent * level) + "]"
    if isinstance(v, dict):
        if not v:
            return "{}"
        if not indent:
            return "{" + ",".join(_jstr(k) + ":" + dumps(x, indent) for k, x in v.items()) + "}"
        pad = " " * (indent * (level + 1))
        return "{\n" + ",\n".join(pad + _jstr(k) + ": " + dumps(x, indent, level + 1) for k, x in v.items()) + "\n" + " " * (indent * level) + "}"
    raise TypeError(type(v))


# ---------------------------------------------------------------- PRNG: splitmix64 -> xoshiro256** (as in TS)
M64 = (1 << 64) - 1


def _rotl(x, k):
    return ((x << k) | (x >> (64 - k))) & M64


class Rng:
    def __init__(self, seed):
        x = seed & M64
        s = []
        for _ in range(4):
            x = (x + 0x9E3779B97F4A7C15) & M64
            z = x
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
            s.append(z ^ (z >> 31))
        self.s = s

    def next(self):
        s = self.s
        r = (_rotl((s[1] * 5) & M64, 7) * 9) & M64
        t = (s[1] << 17) & M64
        s[2] ^= s[0]
        s[3] ^= s[1]
        s[1] ^= s[2]
        s[0] ^= s[3]
        s[2] ^= t
        s[3] = _rotl(s[3], 45)
        return r

    def below(self, n):
        th = ((1 << 64) - n) % n
        while True:
            x = self.next()
            if x >= th:
                return x % n

    def chance(self, p):
        return float(self.next() >> 11) < p * 9007199254740992.0


def shuffle(a, rng):
    for i in range(len(a) - 1):
        j = i + rng.below(len(a) - i)
        a[i], a[j] = a[j], a[i]
    return a


def os_seed():
    return secrets.randbits(53)


# ---------------------------------------------------------------- deck helpers
def num_of(c, deck):
    return DECK["numbering"][deck].get(c["id"], c["number"])


def name_of(c, deck):
    return c["nameMarseille"] if deck == "marseille" and c["arcana"] == "major" else c["name"]


def major_by_number(n, deck):
    for c in CARDS:
        if c["arcana"] == "major" and num_of(c, deck) == n:
            return c
    raise ValueError("no major %d" % n)


def brief(n, deck):
    c = major_by_number(n, deck)
    return {"number": n, "id": c["id"], "name": name_of(c, deck)}


def digit_sum(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s


def reduce21(n):
    r = [n]
    while n > 21:
        n = digit_sum(n)
        r.append(n)
    return r


def root9(n):
    while n > 9:
        n = digit_sum(n)
    return n


# ---------------------------------------------------------------- card-name parsing
ACCENTS = {"é": "e", "è": "e", "ê": "e", "ë": "e", "É": "e", "È": "e", "Ê": "e", "à": "a", "â": "a", "À": "a", "ç": "c", "Ç": "c",
           "ô": "o", "î": "i", "ï": "i", "û": "u", "ù": "u", "ü": "u"}


def tokens(s):
    t = []
    for ch in s:
        if ord(ch) < 128:
            l = ch.lower()
            t.append(l if ("a" <= l <= "z") or ("0" <= l <= "9") else " ")
        else:
            t.append(ACCENTS.get(ch, " "))
    return [x for x in "".join(t).split(" ") if x != ""]


ARTICLES = ["the", "le", "la", "l", "les"]


def strip_articles(t):
    r = list(t)
    while len(r) > 1 and r[0] in ARTICLES:
        r.pop(0)
    return r


ROMAN = ["", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv", "xvi", "xvii", "xviii", "xix", "xx", "xxi"]


def numeral(t):
    if re.fullmatch(r"[0-9]{1,2}", t):
        n = int(t)
        return n if n <= 21 else -1
    if t == "" or t not in ROMAN:
        return -1
    return ROMAN.index(t)


REV = ["r", "rev", "reversed", "reverse", "inverted", "rx"]
UP = ["u", "up", "upright"]
IDX_ID, IDX_MAJOR, IDX_RANK, IDX_SUIT = {}, {}, {}, {}
for _c in CARDS:
    IDX_ID[" ".join(tokens(_c["id"]))] = _c
for _id, _al in DECK["majorAliases"].items():
    _c = next(x for x in CARDS if x["id"] == _id)
    for _a in _al:
        IDX_MAJOR[" ".join(strip_articles(tokens(_a)))] = _c
for _r in DECK["ranks"]:
    for _a in _r["aliases"]:
        IDX_RANK[_a] = _r["number"]
for _s in DECK["suits"]:
    for _a in _s["aliases"]:
        IDX_SUIT[_a] = _s["id"]


def minor_card(suit, rank):
    return next(c for c in CARDS if c["suit"] == suit and c["number"] == rank)


def parse_card(raw, deck):
    t = tokens(raw)
    reversed_ = False
    if not t:
        fail('unknown card "%s"' % raw)
    c = IDX_ID.get(" ".join(t))
    if c:
        return c, reversed_
    while True:
        if len(t) > 1 and t[-1] in REV:
            reversed_ = True
            t = t[:-1]
        elif len(t) > 1 and t[-1] in UP:
            t = t[:-1]
        elif len(t) > 2 and t[-2] == "upside" and t[-1] == "down":
            reversed_ = True
            t = t[:-2]
        else:
            break
    if len(t) > 1 and t[0] in ("reversed", "inverted"):
        reversed_ = True
        t = t[1:]
    c = IDX_ID.get(" ".join(t))
    if c:
        return c, reversed_
    t = strip_articles(t)
    m = IDX_MAJOR.get(" ".join(t))
    if m:
        return m, reversed_
    if len(t) == 1 or (len(t) == 2 and t[0] in ("major", "trump", "key", "arcanum")):
        n = numeral(t[-1])
        if n >= 0:
            return major_by_number(n, deck), reversed_
    if len(t) > 1:
        for n, rest in ((numeral(t[0]), t[1:]), (numeral(t[-1]), t[:-1])):
            if n < 0:
                continue
            c = IDX_MAJOR.get(" ".join(strip_articles(rest)))
            if not c:
                continue
            if num_of(c, deck) != n:
                fail('"%s": %s is number %d in the %s numbering, not %d' % (raw, name_of(c, deck), num_of(c, deck), deck, n))
            return c, reversed_
    u = [x for x in t if x != "of"]
    if len(u) == 2:
        for a, b in ((u[0], u[1]), (u[1], u[0])):
            r, s = IDX_RANK.get(a), IDX_SUIT.get(b)
            if r is not None and s is not None:
                return minor_card(s, r), reversed_
    fail('unknown card "%s"' % raw)


def ascii_trim(s):
    return s.strip(" \t\n\r\f\v")


def split_cards(s):
    return [x for x in (ascii_trim(p) for p in re.split(r"[,;\n]", s)) if x != ""]


# ---------------------------------------------------------------- arguments
SPECS = {
    "draw": (["spread", "reversal-rate", "seed", "question", "deck", "cards", "significator", "court-numbers"], ["reversals", "compact"], False),
    "spreads": ([], ["compact"], False),
    "spread": ([], ["compact"], True),
    "card": (["deck"], ["compact"], True),
    "birth": (["date", "deck"], ["compact"], False),
    "year": (["date", "year", "age", "deck"], ["compact"], False),
    "day": (["date", "deck"], ["compact"], False),
}


def parse_args(cmd, argv):
    value, boolean, positional = SPECS[cmd]
    f, pos = {}, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a.startswith("--"):
            name, val = a[2:], None
            eq = name.find("=")
            if eq >= 0:
                name, val = name[:eq], name[eq + 1:]
            if name in boolean:
                if val is not None:
                    fail("--%s takes no value" % name)
                f[name] = True
            elif name in value:
                if val is None:
                    if i + 1 >= len(argv) or argv[i + 1].startswith("--"):
                        fail("--%s needs a value" % name)
                    i += 1
                    val = argv[i]
                f[name] = val
            else:
                fail("unknown flag --%s for %s" % (name, cmd))
        else:
            pos.append(a)
        i += 1
    if not positional and pos:
        fail('unexpected argument "%s"' % pos[0])
    return f, pos


def sval(f, k):
    v = f.get(k)
    return v if isinstance(v, str) else None


def deck_of(f):
    d = sval(f, "deck")
    if d is None:
        d = "rws"
    if d not in ("rws", "marseille"):
        fail("--deck must be rws or marseille")
    return d


DIM = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def parse_date(v):
    if v is None:
        fail("--date YYYY-MM-DD is required")
    bad = "--date must be a valid date YYYY-MM-DD (year 0001-9999)"
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", v):
        fail(bad)
    y, m, d = int(v[0:4]), int(v[5:7]), int(v[8:10])
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    if y < 1 or m < 1 or m > 12 or d < 1 or d > (29 if m == 2 and leap else DIM[m - 1]):
        fail(bad)
    return {"y": y, "m": m, "d": d, "s": v}


# ---------------------------------------------------------------- draw
def card_out(c, deck, reversed_, pos):
    o = {}
    if pos is not None:
        o["position"] = {"index": pos["index"], "name": pos["name"], "meaning": pos["meaning"]}
    o["id"] = c["id"]
    o["name"] = name_of(c, deck)
    if deck == "marseille" and c["arcana"] == "major":
        o["nameFr"] = c["nameMarseilleFr"]
    o["arcana"] = c["arcana"]
    o["suit"] = c["suit"]
    o["rank"] = c["rank"]
    o["number"] = num_of(c, deck)
    o["element"] = c["element"]
    o["reversed"] = reversed_
    o["keywords"] = c["keywords"]["reversed"] if reversed_ else c["keywords"]["upright"]
    return o


SUIT_IDS = ["wands", "cups", "swords", "pentacles"]
ELEMENTS = ["fire", "water", "air", "earth"]


def summary(drawn, sig, deck, reversals, court_mode):
    n = len(drawn)
    majors = courts = rev = 0
    suits = {s: 0 for s in SUIT_IDS}
    elements = {e: 0 for e in ELEMENTS}
    rank_count = {}
    for c, r in drawn:
        if r:
            rev += 1
        if c["arcana"] == "major":
            majors += 1
            continue
        if c["number"] > 10:
            courts += 1
        suits[c["suit"]] += 1
        elements[c["element"]] += 1
        rank_count[c["rank"]] = rank_count.get(c["rank"], 0) + 1
    ranks, recurring, flags = {}, [], []
    for r in DECK["ranks"]:
        if rank_count.get(r["id"]):
            ranks[r["id"]] = rank_count[r["id"]]
    for r in DECK["ranks"]:
        if rank_count.get(r["id"], 0) >= 3:
            recurring.append({"rank": r["id"], "count": rank_count[r["id"]], "cards": [c["id"] for c, _ in drawn if c["rank"] == r["id"]]})
    top = max(elements[e] for e in ELEMENTS)
    dominant = [e for e in ELEMENTS if elements[e] == top] if top > 0 else []
    if n >= 3:
        if majors * 2 >= n:
            flags.append("majors-half-or-more")
        if majors == 0:
            flags.append("no-majors")
        if courts * 2 >= n:
            flags.append("courts-half-or-more")
        for s in SUIT_IDS:
            if suits[s] * 2 >= n:
                flags.append("suit-half-or-more:" + s)
        if reversals and rev * 2 >= n:
            flags.append("reversed-half-or-more")
        for r in DECK["ranks"]:
            k = rank_count.get(r["id"], 0)
            if k == 3:
                flags.append("three-of-a-kind:" + r["id"])
            if k == 4:
                flags.append("four-of-a-kind:" + r["id"])
    counted = court_mode == "count" or (court_mode == "auto" and n > 0 and all(c["arcana"] == "minor" and c["number"] > 10 for c, _ in drawn))

    def value(c):
        if c["arcana"] == "major":
            return num_of(c, deck)
        return c["number"] if c["number"] <= 10 or counted else 0
    total = sum(value(c) for c, _ in drawn)
    if sig is not None:
        total += value(sig)
    red = reduce21(total)
    q = red[-1]
    refl = [brief(k, deck) for k in range(1, 22) if q > 0 and k != q and root9(k) == root9(q)]
    qc = major_by_number(q, deck)
    return {
        "cards": n, "majors": majors, "minors": n - majors, "courts": courts, "suits": suits, "ranks": ranks, "reversed": rev,
        "elements": elements, "dominantElements": dominant, "recurring": recurring, "flags": flags,
        "quintessence": {"total": total, "reduction": red, "number": q, "card": {"id": qc["id"], "name": name_of(qc, deck)}, "reflections": refl,
                         "courts": "counted" if counted else "omitted", "significator": sig is not None},
    }


RATE_RE = re.compile(r"(?:[01](?:\.[0-9]{1,4})?|\.[0-9]{1,4})")


def cmd_draw(f):
    sid = sval(f, "spread")
    if sid is None:
        fail("--spread is required (see: tarot spreads)")
    spread = next((s for s in SPREADS if s["id"] == sid), None)
    if spread is None:
        fail('unknown spread "%s" (see: tarot spreads)' % sid)
    positions = spread["positions"]
    need = len(positions)
    deck = deck_of(f)
    court_mode = sval(f, "court-numbers")
    if court_mode is None:
        court_mode = "auto"
    if court_mode not in ("auto", "none", "count"):
        fail("--court-numbers must be auto, none or count")
    physical = sval(f, "cards")
    if physical is not None and ("seed" in f or "reversal-rate" in f):
        fail("--seed and --reversal-rate apply only to random draws (not with --cards)")
    rate = 0.5
    rs = sval(f, "reversal-rate")
    if rs is not None:
        if not RATE_RE.fullmatch(rs) or float(rs) > 1:
            fail("--reversal-rate must be a decimal from 0 to 1 (at most 4 decimals)")
        rate = float(rs)
    seed = None
    ss = sval(f, "seed")
    if ss is not None:
        if not re.fullmatch(r"[0-9]{1,16}", ss) or int(ss) > 9007199254740991:
            fail("--seed must be an integer from 0 to 9007199254740991")
        seed = int(ss)
    sig = None
    sgs = sval(f, "significator")
    if sgs is not None:
        c, r = parse_card(sgs, deck)
        if r:
            fail("the significator lies face up and cannot be reversed")
        sig = c
    drawn = []
    if physical is not None:
        items = split_cards(physical)
        if len(items) != need:
            fail('spread "%s" needs %d card%s, got %d' % (sid, need, "" if need == 1 else "s", len(items)))
        seen = {}
        for i, it in enumerate(items):
            c, r = parse_card(it, deck)
            if sig is not None and c["id"] == sig["id"]:
                fail("%s is the significator and cannot also be in --cards" % name_of(c, deck))
            if c["id"] in seen:
                fail("duplicate card %s (cards %d and %d)" % (name_of(c, deck), seen[c["id"]], i + 1))
            seen[c["id"]] = i + 1
            drawn.append((c, r))
        reversals = f.get("reversals") is True or any(r for _, r in drawn)
    else:
        reversals = f.get("reversals") is True or rs is not None
        if seed is None:
            seed = os_seed()
        rng = Rng(seed)
        pack = shuffle([c for c in CARDS if sig is None or c["id"] != sig["id"]], rng)
        drawn = [[c, False] for c in pack[:need]]
        if reversals:
            for x in drawn:
                x[1] = rng.chance(rate)
        drawn = [(c, r) for c, r in drawn]
    out = {"spread": {"id": spread["id"], "name": spread["name"], "source": spread["source"]}}
    q = sval(f, "question")
    if q is not None:
        out["question"] = q
    out["deck"] = deck
    out["mode"] = "physical" if physical is not None else "random"
    if physical is None:
        out["seed"] = seed
    out["reversals"] = reversals
    if physical is None and reversals:
        out["reversalRate"] = rate
    if sig is not None:
        out["significator"] = card_out(sig, deck, False, None)
    out["cards"] = [card_out(c, deck, r, positions[i]) for i, (c, r) in enumerate(drawn)]
    out["summary"] = summary(drawn, sig, deck, reversals, court_mode)
    notes = []
    if physical is None:
        notes.append("random draw: xoshiro256** seeded by splitmix64 from seed %d; the same seed and flags repeat it" % seed)
    if spread.get("significator") and sig is None:
        notes.append(spread["significator"])
    ans = spread.get("answers")
    if ans:
        ap = ans["positions"]
        rv = [drawn[k - 1][1] for k in ap]
        out["yesNo"] = {"positions": ap, "reversed": rv, "lean": "no" if any(rv) else "open", "rule": ans["rule"]}
        if not reversals:
            notes.append("Fenton-Smith reads yes/no questions with reversals (p.68): draw with --reversals")
    notes.append("quintessence: Dean, Tarot by Numbers pp.219-222: majors as numbered, Ace = 1, pips at face value, courts 11-14 only if counted (p.159), the significator included; digits added until 21 or less; reflections = the other majors with the same reduced number (p.220)")
    out["notes"] = notes
    return out


# ---------------------------------------------------------------- Dean: day, birth, year (rules and pages as in TS)
def cmd_day(f):
    deck = deck_of(f)
    d = parse_date(sval(f, "date"))
    s = digit_sum(d["m"]) + digit_sum(d["d"]) + digit_sum(d["y"])
    red = reduce21(s)
    return {"date": d["s"], "deck": deck, "sum": s, "reduction": red, "card": brief(red[-1], deck),
            "notes": ["Dean, Tarot by Numbers p.164: the digits of month, day and year added, and added again until 21 or less; then draw one card for advice (tarot draw --spread single); also for future dates (p.165)"]}


def birth_numbers(r):
    if r <= 9:
        return [r, r + 9]
    a = digit_sum(r)
    return [r, a, digit_sum(a)] if a >= 10 else [r, a]


def birth_methods(d):
    s1 = digit_sum(d["m"]) + digit_sum(d["d"]) + digit_sum(d["y"])
    r1 = reduce21(s1)
    s2 = d["m"] + d["d"] + d["y"] // 100 + d["y"] % 100
    r2 = [s2]
    x = s2
    if x >= 100:
        x = x // 10 + x % 10
        r2.append(x)
    while x > 21:
        x = digit_sum(x)
        r2.append(x)
    return {"sum": s1, "red": r1, "nums": birth_numbers(r1[-1])}, {"sum": s2, "red": r2, "nums": birth_numbers(x)}


def pairing(nums):
    return "/".join(str(k) for k in sorted(nums, reverse=True))


def ambiguity(r, method):
    if r <= 3:
        return "%s: %d is a single digit and both %d and %d reduce to it; Dean names one higher card (p.241): %d is used" % (method, r, r + 9, r + 18, r + 9)
    return None


BIRTH_NOTE = "Dean, Tarot by Numbers pp.241-244: single-digit method = every digit of month, day and year added; pairs method (Ruth Ann and Wald Amberstone) = month + day + the year's two digit pairs; each total is reduced to 21 or less, then the first card's digits give the second; a single-digit first card pairs with the higher major that reduces to it; 19 gives three cards; the Fool is never a birth card"


def cmd_birth(f):
    deck = deck_of(f)
    d = parse_date(sval(f, "date"))
    b1, b2 = birth_methods(d)
    notes = [BIRTH_NOTE]

    def meth(x, name):
        a = ambiguity(x["red"][-1], name)
        if a:
            notes.append(a)
        return {"sum": x["sum"], "reduction": x["red"], "cards": [brief(k, deck) for k in x["nums"]], "pairing": pairing(x["nums"])}
    single = meth(b1, "single-digit method")
    pairs = meth(b2, "pairs method")
    if single["pairing"] != pairs["pairing"]:
        notes.append("the two methods give different birth cards; Dean gives both and prefers neither (the tarotscope tables follow the pairs order, p.245)")
    return {"date": d["s"], "deck": deck, "single": single, "pairs": pairs, "notes": notes}


def cmd_year(f):
    deck = deck_of(f)
    d = parse_date(sval(f, "date"))
    ys, as_ = sval(f, "year"), sval(f, "age")
    if ys is not None and as_ is not None:
        fail("give --year or --age, not both")
    if ys is None and as_ is None:
        fail("year needs --year N (a calendar year) or --age N (Dean's age column)")
    year = None
    if ys is not None:
        if not re.fullmatch(r"[0-9]{4}", ys):
            fail("--year must be a four-digit year")
        year = int(ys)
        if year < d["y"]:
            fail("--year must not be before the birth year")
        age = year - d["y"] + 1
    else:
        if not re.fullmatch(r"[0-9]{1,3}", as_) or int(as_) < 1:
            fail("--age must be an integer from 1 to 999")
        age = int(as_)
    b1, b2 = birth_methods(d)

    def step(n):
        return ((n - 1 + age - 1) % 21) + 1

    def meth(x):
        return {"birthCards": [brief(k, deck) for k in x["nums"]], "pairing": pairing(x["nums"]), "yearCards": [brief(step(k), deck) for k in x["nums"]]}
    out = {"date": d["s"], "deck": deck}
    if year is not None:
        out["year"] = year
    out["age"] = age
    out["birthCardYear"] = (age - 1) % 21 == 0
    out["single"] = meth(b1)
    out["pairs"] = meth(b2)
    notes = ["Dean, Tarot by Numbers pp.245-247 (her own system): a 21-card cycle without the Fool; at age 1, the first year of life, the birth cards rule; each year every birth card moves on one major (XXI wraps to I); the birth cards return at ages 22, 43, 64 and 85"]
    if year is not None:
        notes.append("age %d = the year of life that begins on the birthday in %d (%d - %d + 1, the first year of life being age 1); to read the column as the age reached on that birthday use --age %d" % (age, year, year, d["y"], age - 1))
    if ((20 in b1["nums"] and 2 in b1["nums"]) or (20 in b2["nums"] and 2 in b2["nums"])) and (age - 1) % 21 == 19:
        notes.append("Dean's Judgment/High Priestess table prints this row as World + Sun (p.257), a misprint: the rule gives World + Moon")
    out["notes"] = notes
    return out


# ---------------------------------------------------------------- card, spreads
def cmd_card(f, pos):
    deck = deck_of(f)
    if not pos:
        fail('card needs a card name, e.g. tarot card "queen of cups"')
    c, r = parse_card(" ".join(pos), deck)
    rec = dict(c)
    rec["number"] = num_of(c, deck)
    out = {"deck": deck, "card": rec, "reversed": r}
    if c["arcana"] == "minor" and c["number"] <= 10:
        s = next(x for x in DECK["suits"] if x["id"] == c["suit"])
        out["timing"] = {"unit": s["timing"]["unit"], "count": c["number"], "season": s["timing"]["season"],
                         "source": "Dean, Tarot by Numbers pp.180-181 (a numbered minor in the future position)"}
    return out


def cmd_spreads():
    return {"spreads": [{"id": s["id"], "name": s["name"], "cards": len(s["positions"]), "source": s["source"], "use": s["use"]} for s in SPREADS]}


def cmd_spread(pos):
    if not pos:
        fail("spread needs an id (see: tarot spreads)")
    if len(pos) > 1:
        fail('unexpected argument "%s"' % pos[1])
    s = next((x for x in SPREADS if x["id"] == pos[0]), None)
    if s is None:
        fail('unknown spread "%s" (see: tarot spreads)' % pos[0])
    return {"spread": s}


# ---------------------------------------------------------------- main
def run(argv):
    cmd = argv[0]
    if cmd not in SPECS:
        fail('unknown command "%s" (run: tarot help)' % cmd)
    f, pos = parse_args(cmd, argv[1:])
    if cmd == "draw":
        out = cmd_draw(f)
    elif cmd == "spreads":
        out = cmd_spreads()
    elif cmd == "spread":
        out = cmd_spread(pos)
    elif cmd == "card":
        out = cmd_card(f, pos)
    elif cmd == "birth":
        out = cmd_birth(f)
    elif cmd == "year":
        out = cmd_year(f)
    else:
        out = cmd_day(f)
    return out, f.get("compact") is True


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("help", "--help", "-h") or (len(argv) > 1 and argv[1] in ("--help", "-h")):
        sys.stdout.buffer.write((HELP + "\n").encode("utf-8"))
        return 0
    try:
        out, compact = run(argv)
    except UsageError as e:
        sys.stderr.buffer.write(("error: %s\n" % e).encode("utf-8"))
        return 2
    sys.stdout.buffer.write((dumps(out, 0 if compact else 1) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
