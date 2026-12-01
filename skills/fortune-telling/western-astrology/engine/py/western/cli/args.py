# Shared argument parsing for the CLI (same flags as the C binary).  Port of ts/src/cli/args.ts.
import math as _m
import re
from ..jscompat import js_number, js_str, UNDEF
from ..core.time import localToJdUt, julianDay


def parseArgs(argv):
    cmd = argv[0] if argv else "help"
    rest = argv[1:]
    args = {}
    i = 0
    while i < len(rest):
        a = rest[i]
        if not a.startswith("--"):
            args["_"] = [*args.get("_", []), a]
            i += 1
            continue
        key = a[2:]
        eq = key.find("=")
        if eq >= 0:
            args[key[:eq]] = key[eq + 1:]
            i += 1
            continue
        nxt = rest[i + 1] if i + 1 < len(rest) else None
        if nxt is None or (nxt.startswith("--") and not re.match(r"^--?[0-9]", nxt)):
            args[key] = True
        else:
            args[key] = nxt
            i += 1
        i += 1
    return cmd, args


def num(a, k, d=None):
    v = a.get(k)
    if v is None or v is True:
        if d is None:
            raise ValueError(f"missing --{k}")
        return d
    n = js_number(v)
    if isinstance(n, float) and n != n:
        raise ValueError(f"--{k} must be a number")
    return n


def str_(a, k, d=None):
    v = a.get(k)
    if v is None or v is True:
        if d is None:
            raise ValueError(f"missing --{k}")
        return d
    return js_str(v) if not isinstance(v, list) else ",".join(v)


def _n(s):
    """Unary + on a regex group (undefined -> 0 via ?? 0 in the TS)."""
    return 0 if s is None else js_number(s)


_UTC = re.compile(r"^(-?\d+)-(\d+)-(\d+)(?:[T ](\d+):(\d+)(?::(\d+(?:\.\d+)?))?)?Z?\Z", re.ASCII)
_DATE = re.compile(r"^(-?\d+)-(\d+)-(\d+)\Z", re.ASCII)
_TIME = re.compile(r"^(\d+):(\d+)(?::(\d+(?:\.\d+)?))?\Z", re.ASCII)


def momentFrom(a, p="", lonEast=0):
    """Moment from flags with an optional prefix (e.g. "b-"): --jd | --utc | --date --time --tz."""
    if a.get(p + "jd") is not None:
        return {"jdUt": num(a, p + "jd")}
    if a.get(p + "utc") is not None:
        m = _UTC.match(str_(a, p + "utc"))
        if not m:
            raise ValueError(f"bad --{p}utc")
        g = m.groups()
        if _n(g[1]) < 1 or _n(g[1]) > 12 or _n(g[2]) < 1 or _n(g[2]) > 31 or _n(g[3]) > 23 or _n(g[4]) > 59 or _n(g[5]) >= 60:
            raise ValueError(f"--{p}utc out of range")
        return {"jdUt": julianDay(_n(g[0]), _n(g[1]), _n(g[2]), _n(g[3]) + _n(g[4]) / 60 + _n(g[5]) / 3600)}
    d = _DATE.match(str_(a, p + "date"))
    if not d:
        raise ValueError(f"bad --{p}date (YYYY-MM-DD)")
    t = _TIME.match(str_(a, p + "time", "12:00"))
    if not t:
        raise ValueError(f"bad --{p}time (HH:MM[:SS])")
    dg, tg = d.groups(), t.groups()
    if _n(dg[1]) < 1 or _n(dg[1]) > 12 or _n(dg[2]) < 1 or _n(dg[2]) > 31:
        raise ValueError(f"--{p}date out of range: {str_(a, p + 'date')}")
    if _n(tg[0]) > 23 or _n(tg[1]) > 59 or _n(tg[2]) >= 60:
        raise ValueError(f"--{p}time out of range: {str_(a, p + 'time', '12:00')}")
    tz = str_(a, p + "tz", "UTC")
    r = localToJdUt(_n(dg[0]), _n(dg[1]), _n(dg[2]), _n(tg[0]), _n(tg[1]), _n(tg[2]), tz, lonEast)
    return {"jdUt": r["jdUt"], "tzOffsetMinutes": r["offsetMinutes"], "tzNote": r["note"]}


def checkFlags(args, known):
    """Reject unknown flags (typos would otherwise be silently ignored)."""
    k = {*known, "compact", "help", "_"}
    for f in args:
        if f not in k:
            raise ValueError(f'unknown flag --{f} (run "help" for the list)')
