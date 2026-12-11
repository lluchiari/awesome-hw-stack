#!/usr/bin/env python3
"""Apply a lychee JSON report to the data files and fill in Wayback Machine snapshots.

Flow (see .github/workflows/link-health.yml):
  1. lychee checks every URL and writes lychee.json
  2. this script reads it and, per entry:
       - working link          -> status ok, fail_count 0
       - bot-blocked (403/429/999, Cloudflare) -> status unverified (not counted as a failure)
       - 404/410/DNS/connection error -> fail_count += 1; after 2 consecutive runs -> status dead
     dead links get `archive_url` from the Wayback Machine Availability API
  3. optionally asks the Wayback Machine to save live pages that have no snapshot yet
  4. writes link-health-report.md, used as the pull-request body

Usage:
  python scripts/link_health.py lychee.json [--save-new 25]

Wayback APIs used:
  Availability: https://archive.org/wayback/available?url=<url>
  Save Page Now: https://web.archive.org/save/<url>   (set IA_ACCESS_KEY / IA_SECRET_KEY for the
  authenticated SPN2 API, which has higher limits)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import time

import requests

from hwstack import ROOT, ENTRIES, load_file, save_file

DEAD_AFTER = 2
BOT_BLOCKED = {401, 403, 405, 406, 429, 999}
GONE = {404, 410}
UA = "awesome-hw-stack link-health bot (+https://github.com)"
TODAY = dt.date.today().isoformat()
session = requests.Session()
session.headers["User-Agent"] = UA


def parse_lychee(path: str) -> dict[str, str]:
    """Return {url: verdict} with verdict in ok | blocked | gone | error."""
    report = json.loads(open(path, encoding="utf-8").read())
    verdict: dict[str, str] = {}

    def classify(item) -> str:
        status = item.get("status", {})
        code = status.get("code") if isinstance(status, dict) else None
        text = json.dumps(status).lower()
        if code in GONE:
            return "gone"
        if code in BOT_BLOCKED or "cloudflare" in text or "too many requests" in text:
            return "blocked"
        if code and 200 <= code < 400:
            return "ok"
        if "timeout" in text:
            return "blocked"  # slow servers are not proof of death
        return "error"

    for item in report.get("fail_map", {}).values():
        for f in item:
            verdict[f["url"]] = classify(f)
    for item in report.get("error_map", {}).values():  # lychee >= 0.15 uses error_map
        for f in item:
            verdict[f["url"]] = classify(f)
    return verdict


def wayback_closest(url: str) -> str | None:
    try:
        r = session.get("https://archive.org/wayback/available", params={"url": url}, timeout=30)
        snap = r.json().get("archived_snapshots", {}).get("closest")
        if snap and snap.get("available") and str(snap.get("status", "200")).startswith("2"):
            return snap["url"].replace("http://", "https://", 1)
    except Exception as exc:  # network hiccups must not break the run
        print(f"wayback lookup failed for {url}: {exc}")
    return None


def wayback_save(url: str) -> bool:
    key, secret = os.environ.get("IA_ACCESS_KEY"), os.environ.get("IA_SECRET_KEY")
    try:
        if key and secret:
            r = session.post("https://web.archive.org/save", data={"url": url, "skip_first_archive": "1"},
                             headers={"Accept": "application/json", "Authorization": f"LOW {key}:{secret}"}, timeout=60)
        else:
            r = session.get(f"https://web.archive.org/save/{url}", timeout=90)
        return r.status_code < 400
    except Exception as exc:
        print(f"save failed for {url}: {exc}")
        return False


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    failures = parse_lychee(sys.argv[1])
    save_budget = int(sys.argv[sys.argv.index("--save-new") + 1]) if "--save-new" in sys.argv else 0
    new_dead, recovered, unverified, saved = [], [], [], []

    for path in sorted(ENTRIES.glob("*.yaml")):
        data = load_file(path)
        for e in data:
            url = e["url"]
            v = failures.get(url, "ok")
            if e.get("status") in ("deprecated", "archived-repo") and v == "ok":
                pass  # keep the human/GitHub-assigned status
            elif v == "ok":
                if e.get("status") == "dead":
                    recovered.append(e["name"])
                e["status"] = "ok"
                e.pop("fail_count", None)
            elif v == "blocked":
                e["status"] = "unverified"
                unverified.append(e["name"])
            else:
                e["fail_count"] = int(e.get("fail_count", 0)) + 1
                if e["fail_count"] >= DEAD_AFTER and e.get("status") != "dead":
                    e["status"] = "dead"
                    snap = wayback_closest(url)
                    if snap:
                        e["archive_url"] = snap
                    new_dead.append((e["name"], url, snap))
            if v == "ok" and save_budget > 0 and not e.get("archive_url"):
                if wayback_save(url):
                    snap = wayback_closest(url)
                    if snap:
                        e["archive_url"] = snap
                        saved.append(e["name"])
                save_budget -= 1
                time.sleep(5)
            e["checked"] = TODAY
        save_file(path, data)  # always saved: `checked` is refreshed every run

    lines = [f"## Link health report — {TODAY}", ""]
    lines.append(f"- 🔴 Newly dead: **{len(new_dead)}**")
    lines.append(f"- 🟢 Recovered: **{len(recovered)}**")
    lines.append(f"- 🟡 Unverified (site blocks bots, not counted as failures): **{len(unverified)}**")
    lines.append(f"- 🗄️ New Wayback snapshots saved: **{len(saved)}**")
    if new_dead:
        lines += ["", "| Entry | URL | Wayback snapshot |", "|---|---|---|"]
        lines += [f"| {n} | {u} | {s or '— none found, consider replacing or removing'} |" for n, u, s in new_dead]
    lines += ["", "Please review before merging. Replace dead links with an official new location where one exists."]
    (ROOT / "link-health-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
