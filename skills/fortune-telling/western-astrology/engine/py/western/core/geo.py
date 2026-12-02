# Offline gazetteer: fortune-telling/shared/cities.tsv (GeoNames cities15000, CC BY 4.0).  Port of ts/src/core/geo.ts.
# Where cities.tsv is absent, its pieces in shared/cities/*.tsv are read in name order and joined: the published plugin
# ships the file split, since the plugin directory reads files only up to 256 KiB.
# The TS version re-reads the file on every call; here the parsed rows are cached per (path, mtime, size), which
# gives the same results, and every call returns fresh dicts.
import os
from functools import cmp_to_key
from ..jscompat import js_number

# String.prototype.trim() whitespace (Python's str.strip() uses a different set)
_JS_WS = "\t\n\v\f\r                  　﻿"


def citiesPath():
    # same relative path as the TS module: engine/ts/src/core -> fortune-telling/shared (py/western/core has the same depth)
    return os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../../shared/cities.tsv"))


_ROWS = {}


def _sources(path):
    if os.path.exists(path):
        return [path]
    d = os.path.splitext(path)[0]
    return [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".tsv")]


def _rows(path):
    paths = _sources(path)
    key = tuple((p, st.st_mtime_ns, st.st_size) for p, st in ((p, os.stat(p)) for p in paths))
    rows = _ROWS.get(key)
    if rows is None:
        text = ""
        for p in paths:
            with open(p, encoding="utf-8", newline="") as fh:
                text += fh.read()
        rows = []
        for line in text.split("\n"):
            if not line or line.startswith("#"):
                continue
            f = line.split("\t")
            c = {"name": f[0], "ascii": f[1], "cc": f[2], "country": f[3], "admin1": f[4], "lat": js_number(f[5]), "lon": js_number(f[6]),
                 "tz": f[7], "population": js_number(f[8]), "aliases": f[9].split("|") if len(f) > 9 and f[9] else []}
            names = [c["name"].lower(), c["ascii"].lower()] + [a.lower() for a in c["aliases"]]
            rows.append((c, c["cc"].lower(), c["country"].lower(), c["admin1"].lower(), names))
        _ROWS.clear()
        _ROWS[key] = rows
    return rows


def _cmp(a, b):
    r = b[0] - a[0]
    if r:
        return r
    r = b[1]["population"] - a[1]["population"]
    if r != r:
        return 0
    return -1 if r < 0 else 1 if r > 0 else 0


def geoSearch(query, country=None, limit=5):
    """Cities matching a name (exact > prefix > substring, then by population). City dict keys:
    name, ascii, cc, country, admin1, lat, lon, tz, population, aliases."""
    q = query.strip(_JS_WS).lower()
    cq = country.strip(_JS_WS).lower() if country is not None else None
    scored = []
    for c, cc, cn, a1, names in _rows(citiesPath()):
        if cq and cc != cq and cn != cq and a1 != cq:
            continue
        s = 0
        if q in names:
            s = 3
        elif any(n.startswith(q) for n in names):
            s = 2
        elif any(q in n for n in names):
            s = 1
        if s:
            scored.append([s, c])
    scored.sort(key=cmp_to_key(_cmp))
    return [dict(x[1], aliases=list(x[1]["aliases"])) for x in scored[:limit]]
