#!/usr/bin/env python3
"""Write the list of URLs to check, one per line, for lychee.

Usage:
  python scripts/export_urls.py > urls.txt                    # every entry
  python scripts/export_urls.py --changed origin/main > urls.txt  # only URLs added/changed vs a git ref
"""
from __future__ import annotations

import subprocess
import sys

from hwstack import ROOT, ENTRIES, load_file, yaml_rt


def urls_in(entries) -> set[str]:
    return {e["url"] for e in entries if isinstance(e, dict) and "url" in e}


def main() -> int:
    current: set[str] = set()
    for p in sorted(ENTRIES.glob("*.yaml")):
        current |= urls_in(load_file(p))
    if "--changed" in sys.argv:
        ref = sys.argv[sys.argv.index("--changed") + 1]
        before: set[str] = set()
        for p in sorted(ENTRIES.glob("*.yaml")):
            rel = p.relative_to(ROOT).as_posix()
            try:
                old = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
            except subprocess.CalledProcessError:
                continue
            before |= urls_in(yaml_rt().load(old) or [])
        current -= before
    for u in sorted(current):
        print(u)
    return 0


if __name__ == "__main__":
    sys.exit(main())
