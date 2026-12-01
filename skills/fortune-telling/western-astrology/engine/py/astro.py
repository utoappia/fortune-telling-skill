#!/usr/bin/env python3
# Western astrology engine - CLI (Python port of ts/astro.ts). Run: python3 astro.py <command> [flags]
# All output is JSON on stdout (wheel without --out: SVG). See ../README.md for every command and flag.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from western.cli.args import parseArgs  # noqa: E402
from western.cli.commands import COMMANDS, HELP  # noqa: E402
from western.jscompat import js_dumps  # noqa: E402


def run(argv):
    """Run one CLI command in-process: (exit code, stdout text, stderr text), exactly what `python3 astro.py ...` prints."""
    cmd, args = parseArgs(argv)
    try:
        if cmd == "help" or args.get("help") or cmd not in COMMANDS:
            return (0 if cmd == "help" or args.get("help") else 1), HELP + "\n", ""
        out = COMMANDS[cmd](args)
        # wheel without --out returns the SVG text itself
        return 0, (out if isinstance(out, str) else js_dumps(out, 0 if args.get("compact") else 1) + "\n"), ""
    except Exception as e:  # noqa: BLE001 - every failure is reported like the TS CLI
        return 2, "", f"error: {e}\n"


def main(argv=None):
    code, out, err = run(sys.argv[1:] if argv is None else argv)
    if out:
        sys.stdout.buffer.write(out.encode("utf-8"))
        sys.stdout.flush()
    if err:
        sys.stderr.write(err)
    return code


if __name__ == "__main__":
    sys.exit(main())
