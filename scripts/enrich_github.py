#!/usr/bin/env python3
"""Add GitHub metadata (stars, last push, archived flag) to entries that point at a repository.

Usage: GITHUB_TOKEN=... python scripts/enrich_github.py
Archived repositories get `status: archived-repo` (shown as 🧊 in the README); they are kept, not removed.
"""
from __future__ import annotations

import os
import re
import sys

import requests

from hwstack import ENTRIES, load_file, save_file

REPO_RE = re.compile(r"^https://github\.com/([^/]+)/([^/?#]+?)(?:\.git)?/?$")


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    s = requests.Session()
    s.headers.update({"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"})
    if token:
        s.headers["Authorization"] = f"Bearer {token}"
    n = 0
    for path in sorted(ENTRIES.glob("*.yaml")):
        data = load_file(path)
        for e in data:
            m = REPO_RE.match(e["url"])
            if not m:
                continue
            r = s.get(f"https://api.github.com/repos/{m.group(1)}/{m.group(2)}", timeout=30)
            if r.status_code == 404:
                e["fail_count"] = int(e.get("fail_count", 0)) + 1
                continue
            if r.status_code != 200:
                print(f"skip {e['url']}: HTTP {r.status_code}")
                continue
            j = r.json()
            e["stars"] = int(j.get("stargazers_count", 0))
            e["pushed_at"] = (j.get("pushed_at") or "")[:10]
            if j.get("archived"):
                e["status"] = "archived-repo"
            elif e.get("status") == "archived-repo":
                e["status"] = "ok"
            canonical = j.get("html_url")
            if canonical and canonical.lower() != e["url"].rstrip("/").lower():
                e.setdefault("original_url", e["url"])
                e["url"] = canonical  # repository was renamed or transferred
            n += 1
        save_file(path, data)
    print(f"Updated {n} repositories.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
