"""JavaScript-compatible helpers for the Python ports of the engines.

The TypeScript engines are the reference: the Python output must be identical, so every place where JavaScript and
Python disagree goes through one of these helpers. See ../../../../PYTHON_PORT.md for the porting rules.
"""
from decimal import Decimal, ROUND_HALF_UP
import math


class _Undef:
    """JavaScript `undefined`: dropped from objects by js_dumps (like JSON.stringify), null inside arrays."""
    __slots__ = ()

    def __repr__(self):
        return "UNDEF"

    def __bool__(self):
        return False


UNDEF = _Undef()


# ------------------------------------------------------------------ numbers
def js_str(x) -> str:
    """String(x) / template-literal formatting of a JavaScript value (numbers as Number.prototype.toString())."""
    if x is True:
        return "true"
    if x is False:
        return "false"
    if x is None:
        return "null"
    if x is UNDEF:
        return "undefined"
    if isinstance(x, int):
        return str(x) if -9007199254740992 <= x <= 9007199254740992 else _num(float(x))
    if isinstance(x, float):
        return _num(x)
    return str(x)


def _num(x: float) -> str:
    if x != x:
        return "NaN"
    if x == math.inf:
        return "Infinity"
    if x == -math.inf:
        return "-Infinity"
    if x == 0:
        return "0"  # also -0
    if x.is_integer() and abs(x) <= 9007199254740992.0:
        return str(int(x))
    # shortest round-trip digits (Python repr and V8 both use the shortest representation)
    r = repr(abs(x))
    if "e" in r:
        mant, ex = r.split("e")
        exp = int(ex)
    else:
        mant, exp = r, 0
    if "." in mant:
        ip, fp = mant.split(".")
    else:
        ip, fp = mant, ""
    digits = (ip + fp).lstrip("0")
    # decimal exponent n such that value = 0.d1d2... * 10^n
    if ip.strip("0"):
        n = len(ip.lstrip("0")) + exp
    else:
        n = -(len(fp) - len(fp.lstrip("0"))) + exp
    digits = digits.rstrip("0") or "0"
    k = len(digits)
    sign = "-" if x < 0 else ""
    if k <= n <= 21:
        s = digits + "0" * (n - k)
    elif 0 < n <= 21:
        s = digits[:n] + "." + digits[n:]
    elif -6 < n <= 0:
        s = "0." + "0" * (-n) + digits
    else:
        e = n - 1
        es = ("+" if e >= 0 else "-") + str(abs(e))
        s = digits[0] + ("." + digits[1:] if k > 1 else "") + "e" + es
    return sign + s


def js_round(x):
    """Math.round: nearest integer, ties toward +Infinity (Python's round() is banker's rounding)."""
    if isinstance(x, int):
        return x
    if x != x or x in (math.inf, -math.inf) or abs(x) >= 4503599627370496.0:
        return x
    f = math.floor(x)
    r = f + 1 if x - f >= 0.5 else f
    if r == 0 and (x < 0 or math.copysign(1.0, x) < 0):
        return -0.0  # Math.round(-0.4) === -0 (prints as 0 anyway)
    return r


def to_fixed(x, digits: int) -> str:
    """Number.prototype.toFixed(digits): exact decimal value of the double, ties away from zero."""
    x = float(x)
    if x != x:
        return "NaN"
    if abs(x) >= 1e21:
        return js_str(x)
    neg = x < 0
    d = Decimal(abs(x)).quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)
    s = format(d, "f")
    return ("-" if neg else "") + s


def js_mod(a, b):
    """JavaScript `a % b` (result takes the sign of the dividend). Python's % takes the sign of the divisor."""
    if isinstance(a, int) and isinstance(b, int):
        r = abs(a) % abs(b)
        return -r if a < 0 else r
    return math.fmod(a, b)


def js_sign(x):
    """Math.sign."""
    if x != x:
        return x
    return 1 if x > 0 else -1 if x < 0 else x


def js_hypot(*args):
    """Math.hypot exactly as V8 computes it (scale by the largest |arg|, compensated sum of squares, sqrt * max).
    Python's math.hypot is correctly rounded and differs from V8 in the last ulp for about a third of 3-D vectors."""
    mx = 0.0; nan = False; vals = []
    for v in args:
        if v != v:
            nan = True; vals.append(0.0)
        else:
            a = abs(v); vals.append(a)
            if a > mx:
                mx = a
    if mx == math.inf:
        return math.inf
    if nan:
        return math.nan
    if mx == 0:
        return 0
    s = 0.0; comp = 0.0
    for a in vals:
        n = a / mx
        summand = n * n - comp
        pre = s + summand
        comp = (pre - s) - summand
        s = pre
    return math.sqrt(s) * mx


def js_number(s):
    """Number(string): whitespace-trimmed decimal/hex literal, '' -> 0, anything else -> NaN."""
    if isinstance(s, (int, float)):
        return s
    if s is None:
        return 0
    t = str(s).strip()
    if t == "":
        return 0
    try:
        if t.lower().startswith(("0x", "+0x", "-0x")):
            if t[0] in "+-":
                return math.nan
            return int(t, 16)
        if t in ("Infinity", "+Infinity"):
            return math.inf
        if t == "-Infinity":
            return -math.inf
        if any(c.isalpha() and c not in "eE" for c in t) or "_" in t:
            return math.nan
        v = float(t)
        return int(v) if v.is_integer() and abs(v) < 2 ** 53 and "." not in t and "e" not in t.lower() else v
    except ValueError:
        return math.nan


def js_parse_float(s):
    """parseFloat: longest numeric prefix, else NaN."""
    import re
    m = re.match(r"\s*([+-]?(?:Infinity|(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?))", str(s))
    if not m:
        return math.nan
    t = m.group(1)
    if t.endswith("Infinity"):
        return -math.inf if t.startswith("-") else math.inf
    return float(t)


def utf16_len(s: str) -> int:
    """String.prototype.length (UTF-16 code units): differs from len() for characters outside the BMP."""
    return len(s) + sum(1 for c in s if ord(c) > 0xFFFF)


def pad_start(s, width: int, fill: str = " ") -> str:
    """String(s).padStart(width, fill) measured in UTF-16 units."""
    s = js_str(s)
    n = width - utf16_len(s)
    if n <= 0 or not fill:
        return s
    return (fill * (n // len(fill) + 1))[:n] + s


def pad_end(s, width: int, fill: str = " ") -> str:
    s = js_str(s)
    n = width - utf16_len(s)
    if n <= 0 or not fill:
        return s
    return s + (fill * (n // len(fill) + 1))[:n]


def js_sort_key_str(s: str):
    """Key reproducing JavaScript's default string ordering (UTF-16 code units) for Array.prototype.sort()."""
    return s.encode("utf-16-be")


# ------------------------------------------------------------------ JSON
def _esc(s: str) -> str:
    out = ['"']
    for ch in s:
        o = ord(ch)
        if ch == '"':
            out.append('\\"')
        elif ch == "\\":
            out.append("\\\\")
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        elif ch == "\b":
            out.append("\\b")
        elif ch == "\f":
            out.append("\\f")
        elif o < 0x20 or 0xD800 <= o <= 0xDFFF:
            out.append("\\u%04x" % o)
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def _enc(v, indent: int, level: int, parts: list):
    if v is None or v is UNDEF:
        parts.append("null")
    elif v is True:
        parts.append("true")
    elif v is False:
        parts.append("false")
    elif isinstance(v, int):
        parts.append(js_str(v))
    elif isinstance(v, float):
        parts.append("null" if v != v or v in (math.inf, -math.inf) else _num(v))
    elif isinstance(v, str):
        parts.append(_esc(v))
    elif isinstance(v, dict):
        items = [(k, x) for k, x in v.items() if x is not UNDEF and not callable(x)]
        if not items:
            parts.append("{}")
            return
        if indent:
            pad = "\n" + " " * (indent * (level + 1))
            parts.append("{")
            for i, (k, x) in enumerate(items):
                parts.append(("," if i else "") + pad + _esc(js_str(k)) + ": ")
                _enc(x, indent, level + 1, parts)
            parts.append("\n" + " " * (indent * level) + "}")
        else:
            parts.append("{")
            for i, (k, x) in enumerate(items):
                parts.append(("," if i else "") + _esc(js_str(k)) + ":")
                _enc(x, indent, level + 1, parts)
            parts.append("}")
    elif isinstance(v, (list, tuple)):
        if not v:
            parts.append("[]")
            return
        if indent:
            pad = "\n" + " " * (indent * (level + 1))
            parts.append("[")
            for i, x in enumerate(v):
                parts.append(("," if i else "") + pad)
                _enc(None if callable(x) else x, indent, level + 1, parts)
            parts.append("\n" + " " * (indent * level) + "]")
        else:
            parts.append("[")
            for i, x in enumerate(v):
                if i:
                    parts.append(",")
                _enc(None if callable(x) else x, indent, level + 1, parts)
            parts.append("]")
    elif hasattr(v, "to_json"):
        _enc(v.to_json(), indent, level, parts)
    else:
        raise TypeError("js_dumps: unsupported type %r" % type(v))


def js_dumps(v, indent: int = 0) -> str:
    """JSON.stringify(v, null, indent): key order kept, undefined dropped, numbers formatted like JavaScript."""
    parts: list = []
    _enc(v, indent, 0, parts)
    return "".join(parts)
