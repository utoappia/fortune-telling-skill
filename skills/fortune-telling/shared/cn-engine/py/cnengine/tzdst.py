# Daylight-saving time in force at an instant, from the IANA tz database files (TZif, RFC 8536). Port of ts/src/tzdst.ts:
# DST minutes = utoff of the local time type in force (isdst = 1) - utoff of the standard type before or after that spell
# (the smaller positive difference); after the last transition the POSIX footer decides. Files: $TZDIR, the system tz
# directories, then the `tzdata` package (where Python's zoneinfo also finds them).
import math
import os
import re
import struct

from western.core.time import parseFixedOffset, zoneOffsetAt, julianDay, calendarFromJd
from western.jscompat import js_round

_CACHE = {}
_BC_ZONES, _BC_STD_FROM = {"America/Vancouver", "Canada/Pacific"}, 1793523600  # 2026-11-01 09:00 UTC
_NAME = re.compile(r"^[A-Za-z0-9_+\-]+(/[A-Za-z0-9_+\-]+)*\Z")
_POFF = re.compile(r"^([+-]?)(\d{1,3})(?::(\d{1,2}))?(?::(\d{1,2}))?\Z", re.A)
_FOOT = re.compile(r"^(<[^>]*>|[A-Za-z]+)([+-]?[\d:]+)(?:(<[^>]*>|[A-Za-z]+)([+-]?[\d:]+)?)?(?:,.*)?\Z", re.S | re.A)


def _posixOff(s):
    m = _POFF.match(s)
    if not m:
        return None
    v = int(m[2]) * 3600 + int(m[3] or 0) * 60 + int(m[4] or 0)
    return v if m[1] == "-" else -v


def _footer(s):
    m = _FOOT.match(s)
    if not m:
        return None, None
    std = _posixOff(m[2])
    if std is None:
        return None, None
    if m[3] is None:
        return std, None
    return std, (_posixOff(m[4]) if m[4] is not None else std + 3600)


def _parse(b):
    if len(b) < 44 or b[:4] != b"TZif":
        return None
    hdr = lambda p: struct.unpack(">6I", b[p + 20:p + 44])  # noqa: E731
    p, w = 0, 4
    isut, isstd, leap, tc, ty, ch = hdr(0)
    if b[4] >= 0x32:
        p = 44 + tc * 5 + ty * 6 + ch + leap * 8 + isstd + isut
        if len(b) < p + 44 or b[p:p + 4] != b"TZif":
            return None
        isut, isstd, leap, tc, ty, ch = hdr(p)
        w = 8
    q = p + 44
    if len(b) < q + tc * (w + 1) + ty * 6 + ch + leap * (w + 4) + isstd + isut:
        return None
    T = list(struct.unpack(f">{tc}{'q' if w == 8 else 'i'}", b[q:q + tc * w]))
    q += tc * w
    idx = list(b[q:q + tc])
    q += tc
    off, dst = [], []
    for i in range(ty):
        off.append(struct.unpack(">i", b[q + 6 * i:q + 6 * i + 4])[0])
        dst.append(b[q + 6 * i + 4] != 0)
    q += ty * 6 + ch + leap * (w + 4) + isstd + isut
    fStd = fDst = None
    if w == 8 and q < len(b) and b[q] == 10:
        e = b.find(b"\n", q + 1)
        if e > q:
            fStd, fDst = _footer(b[q + 1:e].decode("latin1"))
    if not ty or any(x >= ty for x in idx):
        return None
    return {"T": T, "idx": idx, "off": off, "dst": dst, "fStd": fStd, "fDst": fDst}


def _tzdata_file(tz):
    try:
        import importlib.resources as ir
        f = ir.files("tzdata").joinpath("zoneinfo", *tz.split("/"))
        return f.read_bytes() if f.is_file() else None
    except Exception:
        return None


def _load(tz):
    if tz in _CACHE:
        return _CACHE[tz]
    r = None
    if _NAME.match(tz):
        for d in (os.environ.get("TZDIR"), "/usr/share/zoneinfo", "/var/db/timezone/zoneinfo", "/usr/lib/zoneinfo", "/usr/share/lib/zoneinfo", "/etc/zoneinfo"):
            if not d:
                continue
            try:
                with open(f"{d}/{tz}", "rb") as fh:
                    b = fh.read()
            except OSError:
                continue
            r = _parse(b)
            if r:
                break
        if r is None:
            b = _tzdata_file(tz)
            if b:
                r = _parse(b)
    _CACHE[tz] = r
    return r


def dstAt(jdUt, tz, lon):
    """DST in force at jdUt in zone tz, in whole minutes; estimated = no tz file found (then clock - min(1 Jan, 1 Jul))."""
    if parseFixedOffset(tz) is not None or tz.upper() == "LMT":
        return {"minutes": 0, "estimated": False}
    # the instant to the nearest second, the clock offset in the middle of that second (as ts/src/tzdst.ts)
    t = math.floor((jdUt - 2440587.5) * 86400 + 0.5)
    clock, z = zoneOffsetAt((t + 0.5) / 86400 + 2440587.5, tz, lon), _load(tz)
    if not z:
        # British Columbia keeps UTC-7 as its standard time from 1 November 2026 (the tz data's PDT -> MST switch)
        if tz in _BC_ZONES and t >= _BC_STD_FROM:
            return {"minutes": 0, "estimated": True}
        y = calendarFromJd(jdUt)["year"]
        a, b = zoneOffsetAt(julianDay(y, 1, 1), tz, lon), zoneOffsetAt(julianDay(y, 7, 1), tz, lon)
        return {"minutes": clock - min(a, b), "estimated": True}
    T = z["T"]
    n = len(T)
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) >> 1
        if T[mid] <= t:
            lo = mid + 1
        else:
            hi = mid
    i = lo - 1
    if n == 0 or (i == n - 1 and z["fStd"] is not None):
        if z["fStd"] is None or z["fDst"] is None:
            return {"minutes": 0, "estimated": False}
        return {"minutes": js_round((z["fDst"] - z["fStd"]) / 60) if clock == js_round(z["fDst"] / 60) else 0, "estimated": False}
    idx, off, dst = z["idx"], z["off"], z["dst"]
    ty = 0 if i < 0 else idx[i]
    if not dst[ty] or js_round(off[ty] / 60) != clock:
        return {"minutes": 0, "estimated": False}
    prev = nxt = None
    for j in range(i - 1, -1, -1):
        if not dst[idx[j]]:
            prev = off[idx[j]]
            break
    if prev is None and i >= 0 and not dst[0]:
        prev = off[0]
    for j in range(i + 1, n):
        if not dst[idx[j]]:
            nxt = off[idx[j]]
            break
    if nxt is None:
        nxt = z["fStd"]
    dP = None if prev is None else off[ty] - prev
    dN = None if nxt is None else off[ty] - nxt
    if dP is not None and dP > 0 and (dN is None or dN <= 0 or dP <= dN):
        d = dP
    elif dN is not None and dN > 0:
        d = dN
    elif dP is not None:
        d = dP
    elif dN is not None:
        d = dN
    else:
        d = 0
    return {"minutes": js_round(d / 60), "estimated": False}
