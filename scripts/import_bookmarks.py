#!/usr/bin/env python3
"""Import new links from a Chrome/Firefox/Edge bookmarks export into data/inbox/ for triage.

Only links that are new (not already in the list), public (no Google Docs/Drive, intranet hosts...),
not previously rejected (data/ignore.txt) and inside the chosen folder are imported. Nothing goes into the published list until you move it.

Usage:
  python scripts/import_bookmarks.py bookmarks.html                    # whole export
  python scripts/import_bookmarks.py bookmarks.html --folder "awesome"  # only that folder (and subfolders)
  python scripts/import_bookmarks.py bookmarks.html --exclude "Work" --exclude "Private"
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit

from ruamel.yaml.comments import CommentedMap, CommentedSeq

from hwstack import INBOX, clean_url, is_blocked, known_keys, load_ignore, save_file, url_hash, url_key


class Netscape(HTMLParser):
    """Parser for the Netscape bookmark format that every browser exports."""

    def __init__(self):
        super().__init__()
        self.stack, self.pending, self.mode, self.buf, self.href, self.items = [], None, None, "", "", []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h3":
            self.mode, self.buf = "h3", ""
        elif tag == "a":
            self.mode, self.buf, self.href = "a", "", a.get("href", "")
        elif tag == "dl":
            self.stack.append(self.pending or "")
            self.pending = None

    def handle_endtag(self, tag):
        if tag == "h3":
            self.pending, self.mode = self.buf.strip(), None
        elif tag == "a":
            self.items.append(("/".join(x for x in self.stack if x), self.buf.strip(), self.href))
            self.mode = None
        elif tag == "dl" and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.mode:
            self.buf += data


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    folder = sys.argv[sys.argv.index("--folder") + 1] if "--folder" in sys.argv else None
    excludes = [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--exclude"]
    p = Netscape()
    p.feed(open(sys.argv[1], encoding="utf-8", errors="replace").read())

    known = known_keys()
    ignored = load_ignore()
    INBOX.mkdir(parents=True, exist_ok=True)
    out = CommentedSeq()
    skipped = {"private": 0, "duplicate": 0, "ignored": 0, "outside folder": 0, "excluded folder": 0, "not http": 0}
    for path, title, href in p.items:
        parts = path.split("/")
        if folder and folder not in parts:
            skipped["outside folder"] += 1
            continue
        if any(x in parts for x in excludes):
            skipped["excluded folder"] += 1
            continue
        if not re.match(r"^https?://", href):
            skipped["not http"] += 1
            continue
        url = clean_url(href)
        if is_blocked(url):
            skipped["private"] += 1
            continue
        if url_key(url) in known:
            skipped["duplicate"] += 1
            continue
        if url_hash(url) in ignored:
            skipped["ignored"] += 1
            continue
        known.add(url_key(url))
        e = CommentedMap()
        e["name"] = title or urlsplit(url).netloc
        e["url"] = url
        e["description"] = "TODO: one sentence on what it is and why it is useful."
        e["sub"] = "TODO"
        e["type"] = "article"
        e["level"] = "intermediate"
        e["sources"] = ["bookmarks"]
        e["note"] = f"bookmark folder: {path}"
        e["added"] = dt.date.today().isoformat()
        out.append(e)
    print("skipped: " + ", ".join(f"{k} {v}" for k, v in skipped.items()))
    if not out:
        print("No new links to import.")
        return 0
    target = INBOX / f"bookmarks-{dt.date.today().isoformat()}.yaml"
    out.yaml_set_start_comment("Imported bookmarks to triage. Move each entry to data/entries/<category>.yaml, "
                               "fill in sub/type/level/description, then delete this file.")
    save_file(target, out)
    print(f"{len(out)} new links -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
