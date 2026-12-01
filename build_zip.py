#!/usr/bin/env python3
"""Build the claude.ai upload: dist/fortune-telling.zip

    python3 build_zip.py

The zip holds one top-level folder, fortune-telling/ (it must match `name:` in SKILL.md), with SKILL.md, the guides and
references, shared/cities.tsv and run.py. claude.ai has accepted at most 200 files per skill, so the Python engines
(about 60 modules) are packed into one engines.json, which run.py unpacks into the temp folder on first use; run.py
runs them loose when they sit next to it (this repository, Claude Code). The build checks the front matter, the file
count, and that every engine gives the same output from the zip as from this folder.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "skills", "fortune-telling")
ZIP = os.path.join(HERE, "dist", "fortune-telling.zip")
TOP = "fortune-telling"
MAX_FILES = 200
FRONT_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}  # the Agent Skills spec


def check_front_matter():
    with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        sys.exit("SKILL.md: no front matter")
    keys = re.findall(r"^([A-Za-z][\w-]*):", m.group(1), re.M)
    extra = set(keys) - FRONT_KEYS
    if extra:
        sys.exit(f"SKILL.md: front-matter keys not allowed outside Claude Code: {sorted(extra)}")
    name = re.search(r"^name:\s*(\S+)", m.group(1), re.M).group(1)
    if name != TOP or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        sys.exit(f"SKILL.md: name {name!r} must be {TOP!r} (lowercase letters, digits, hyphens; at most 64)")
    d = re.search(r"^description:\s*>-\n((?:  .*\n?)+)", m.group(1) + "\n", re.M)
    desc = " ".join(x.strip() for x in d.group(1).splitlines()) if d else re.search(r"^description:\s*(.+)$", m.group(1), re.M).group(1)
    if not 0 < len(desc) <= 200:
        sys.exit(f"SKILL.md: the description is {len(desc)} characters; claude.ai takes at most 200")


def main():
    check_front_matter()
    os.makedirs(os.path.dirname(ZIP), exist_ok=True)
    if os.path.exists(ZIP):
        os.remove(ZIP)
    pack = {"files": {}}
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for d, dirs, fs in os.walk(SKILL):
            dirs[:] = sorted(x for x in dirs if x != "__pycache__")
            for f in sorted(fs):
                path = os.path.join(d, f)
                rel = os.path.relpath(path, SKILL).replace(os.sep, "/")
                if f.endswith(".py") and rel != "run.py":
                    with open(path, encoding="utf-8") as fh:
                        pack["files"][rel] = fh.read()
                elif f.endswith((".md", ".py", ".tsv", ".txt")):
                    z.write(path, f"{TOP}/{rel}")
        z.writestr(f"{TOP}/engines.json", json.dumps(pack, ensure_ascii=False, separators=(",", ":")))
        n = len(z.namelist())
    print(f"{os.path.relpath(ZIP, HERE)}: {n} files (max {MAX_FILES}), {os.path.getsize(ZIP) / 1e6:.1f} MB, {len(pack['files'])} engine modules packed")
    if n > MAX_FILES:
        sys.exit(f"too many files for the claude.ai upload: {n} > {MAX_FILES}")
    # the same output from the zip (packed engines) as from this folder (loose engines)
    cases = [["astro", "chart", "--date", "1990-03-15", "--time", "14:30", "--tz", "Asia/Taipei", "--lat", "25.03", "--lon", "121.56", "--compact"],
             ["astro", "qizheng", "--date", "1990-03-15", "--time", "14:30", "--tz", "Asia/Taipei", "--lat", "25.03", "--lon", "121.56", "--compact"],
             ["cn", "bazi", "--date", "1990-03-15", "--time", "14:30", "--tz", "Asia/Taipei", "--lon", "121.56", "--sex", "f", "--compact"],
             ["cn", "geo", "--q", "台北", "--compact"],
             ["tarot", "draw", "--spread", "celtic-cross", "--reversals", "--seed", "7", "--compact"],
             ["best-time", "--from", "2026-12-01", "--to", "2026-12-02", "--tz", "Asia/Taipei", "--lat", "25.03", "--lon", "121.56", "--compact"]]
    with tempfile.TemporaryDirectory() as tmp:
        zipfile.ZipFile(ZIP).extractall(tmp)
        for c in cases:
            a = subprocess.run([sys.executable, "-B", os.path.join(tmp, TOP, "run.py")] + c, capture_output=True, text=True, cwd=tmp)
            b = subprocess.run([sys.executable, "-B", os.path.join(SKILL, "run.py")] + c, capture_output=True, text=True, cwd=tmp)
            ok = a.returncode == b.returncode == 0 and a.stdout == b.stdout
            print(("OK  " if ok else "BAD ") + " ".join(c[:2]) + ("" if ok else "  " + (a.stderr or b.stderr)[-300:]))
            if not ok:
                sys.exit(1)


if __name__ == "__main__":
    main()
