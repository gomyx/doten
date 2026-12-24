#!/usr/bin/env python3
"""doten: Parses HTML and reports img elements with no alt attribute or with placeholder alt text.

Usage: python3 main.py [--json] [--quiet] [--max N] FILE [FILE ...]
Exit status: 0 nothing found, 1 findings, 2 a file could not be read.
MIT License. See LICENSE.
"""
import argparse
import json
import os
import sys

from html.parser import HTMLParser

PLACEHOLDERS = {"image", "photo", "picture", "img", "graphic"}


class _Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag != "img":
            return
        a = dict(attrs)
        line, src = self.getpos()[0], a.get("src", "?")
        if "alt" not in a:
            self.out.append((line, f"img {src} has no alt attribute"))
        elif (a["alt"] or "").strip().lower() in PLACEHOLDERS:
            self.out.append((line, f"img {src} has placeholder alt text '{a['alt']}'"))


def check(text, base="."):
    """Return (line, message) for images without useful alt text."""
    p = _Images()
    p.feed(text)
    p.close()
    return p.out



def main(argv=None):
    ap = argparse.ArgumentParser(prog="doten", description="Parses HTML and reports img elements with no alt attribute or with placeholder alt text.")
    ap.add_argument("files", nargs="+", help="files to check ('-' reads standard input)")
    ap.add_argument("--json", action="store_true", help="print one JSON object per finding")
    ap.add_argument("--quiet", action="store_true", help="print nothing; only set the exit status")
    ap.add_argument("--max", type=int, default=0, metavar="N", help="stop after N findings (0 = no limit)")
    args = ap.parse_args(argv)
    total = 0
    for path in args.files:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"doten: {path}: {e}", file=sys.stderr)
            return 2
        base = "." if path == "-" else os.path.dirname(path) or "."
        for line, message in sorted(check(text, base)):
            total += 1
            if not args.quiet:
                if args.json:
                    print(json.dumps({"file": path, "line": line, "message": message}))
                else:
                    print(f"{path}:{line}: {message}")
            if args.max and total >= args.max:
                return 1
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
