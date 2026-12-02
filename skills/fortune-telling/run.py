#!/usr/bin/env python3
"""Run one of the skill's engines: python3 run.py astro|cn|best-time|tarot <command> [flags]

The engines are plain Python 3.10+ (standard library only). They live next to this file (western-astrology/engine/py,
shared/cn-engine/py, shared/best-time/py, tarot/engine/py). The claude.ai upload zip packs them into engines.json
instead, to stay under the upload's file limit; then the first run unpacks them, with the gazetteer in shared/cities/, into a folder
in the temp directory named after the pack's hash, and later runs reuse it. Either way the engine runs as if started
directly: same arguments, stdout, stderr and exit code.
"""
import hashlib
import json
import os
import runpy
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = {"astro": "western-astrology/engine/py/astro.py", "cn": "shared/cn-engine/py/cn.py",
         "best-time": "shared/best-time/py/best_time.py", "tarot": "tarot/engine/py/tarot.py"}


def engine_root():
    if os.path.exists(os.path.join(HERE, ENTRY["astro"])):
        return HERE
    with open(os.path.join(HERE, "engines.json"), "rb") as f:
        raw = f.read()
    dest = os.path.join(tempfile.gettempdir(), "fortune-telling-engines-" + hashlib.sha1(raw).hexdigest()[:12])
    if not os.path.exists(os.path.join(dest, ".complete")):
        tmp = dest + ".part%d" % os.getpid()
        for rel, text in json.loads(raw.decode("utf-8"))["files"].items():
            path = os.path.join(tmp, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        os.makedirs(os.path.join(tmp, "shared"), exist_ok=True)
        shutil.copytree(os.path.join(HERE, "shared", "cities"), os.path.join(tmp, "shared", "cities"))
        open(os.path.join(tmp, ".complete"), "w").close()
        try:
            os.rename(tmp, dest)
        except OSError:  # another run unpacked it first
            shutil.rmtree(tmp, ignore_errors=True)
    return dest


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ENTRY:
        sys.stderr.write("usage: python3 run.py astro|cn|best-time|tarot <command> [flags]   (help: python3 run.py <engine> help)\n")
        sys.exit(2)
    path = os.path.join(engine_root(), ENTRY[sys.argv[1]])
    sys.argv = [path] + sys.argv[2:]
    sys.path.insert(0, os.path.dirname(path))
    runpy.run_path(path, run_name="__main__")


if __name__ == "__main__":
    main()
