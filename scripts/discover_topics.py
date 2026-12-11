#!/usr/bin/env python3
"""Find popular, active repositories in hardware-related GitHub topics that are not in the list yet.

Writes candidates to data/inbox/github-topics.yaml for a human to triage (nothing is added automatically).

Usage: GITHUB_TOKEN=... python scripts/discover_topics.py [--min-stars 500] [--months 18] [--per-topic 30]
"""
from __future__ import annotations

import datetime as dt
import os
import sys

import requests
from ruamel.yaml.comments import CommentedMap, CommentedSeq

from hwstack import INBOX, ENTRIES, load_file, save_file, url_key

TOPICS = [
    "hardware", "open-hardware", "open-source-hardware", "electronics", "pcb", "kicad", "altium",
    "embedded", "firmware", "microcontroller", "stm32", "esp32", "fpga", "verilog", "rtos",
    "can-bus", "j1939", "canopen", "ethercat", "embedded-linux", "device-driver", "hardware-hacking",
    "reverse-engineering", "oscilloscope", "logic-analyzer", "sdr", "awesome-list",
]


def arg(name: str, default: int) -> int:
    return int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def main() -> int:
    min_stars, months, per_topic = arg("--min-stars", 500), arg("--months", 18), arg("--per-topic", 30)
    since = (dt.date.today() - dt.timedelta(days=months * 30)).isoformat()
    s = requests.Session()
    s.headers.update({"Accept": "application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        s.headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"

    known = {url_key(e["url"]) for p in ENTRIES.glob("*.yaml") for e in load_file(p)}
    out_path = INBOX / "github-topics.yaml"
    INBOX.mkdir(parents=True, exist_ok=True)
    existing = load_file(out_path) if out_path.exists() else CommentedSeq()
    known |= {url_key(e["url"]) for e in existing}

    added = 0
    for topic in TOPICS:
        q = f"topic:{topic} stars:>={min_stars} pushed:>={since} archived:false"
        r = s.get("https://api.github.com/search/repositories",
                  params={"q": q, "sort": "stars", "order": "desc", "per_page": per_topic}, timeout=30)
        if r.status_code != 200:
            print(f"{topic}: HTTP {r.status_code} {r.text[:120]}")
            continue
        for repo in r.json().get("items", []):
            if url_key(repo["html_url"]) in known:
                continue
            known.add(url_key(repo["html_url"]))
            c = CommentedMap()
            c["name"] = repo["full_name"]
            c["url"] = repo["html_url"]
            c["description"] = (repo.get("description") or "TODO: write a one-sentence description.").strip()
            c["sub"] = "TODO"
            c["type"] = "repo"
            c["level"] = "intermediate"
            c["stars"] = repo["stargazers_count"]
            c["pushed_at"] = repo["pushed_at"][:10]
            c["sources"] = ["github-topics"]
            c["note"] = f"found via topic:{topic}"
            existing.append(c)
            added += 1
    if not existing:
        print("No new candidates.")
        return 0
    existing.yaml_set_start_comment(
        "Candidates from GitHub topics. Move the good ones into data/entries/<category>.yaml,\n"
        "rewrite the description, set sub/type/level, then delete them from this file.")
    save_file(out_path, existing)
    print(f"{added} new candidates written to {out_path.relative_to(INBOX.parent.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
