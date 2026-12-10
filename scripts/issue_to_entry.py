#!/usr/bin/env python3
"""Turn a "Suggest a resource" issue form into a YAML entry (used by .github/workflows/suggest.yml).

Reads the issue body from the ISSUE_BODY environment variable, appends the entry to the right
data/entries/<category>.yaml file, and prints the entry name for the pull-request title.
Exits 1 with a readable message when the form is incomplete, so the bot can comment on the issue.
"""
from __future__ import annotations

import datetime as dt
import os
import re
import sys

from ruamel.yaml.comments import CommentedMap, CommentedSeq

from hwstack import ENTRIES, LEVELS, TYPES, load_categories, load_file, save_file, url_key, is_blocked


def parse_form(body: str) -> dict[str, str]:
    """GitHub renders issue forms as '### Label\\n\\nvalue' blocks."""
    fields, label = {}, None
    for line in body.splitlines():
        m = re.match(r"^###\s+(.*)$", line)
        if m:
            label = m.group(1).strip().lower()
            fields[label] = ""
        elif label is not None:
            fields[label] += line + "\n"
    return {k: v.strip() for k, v in fields.items() if v.strip() and v.strip() != "_No response_"}


def fail(msg: str) -> int:
    print(msg)
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a", encoding="utf-8") as fh:
        fh.write(f"error={msg}\n")
    return 1


def main() -> int:
    f = parse_form(os.environ.get("ISSUE_BODY", ""))
    name, url, desc = f.get("name"), f.get("url"), f.get("description")
    where = f.get("category")  # "pcb/kicad — PCB Design & EDA › KiCad"
    if not all([name, url, desc, where]):
        return fail("The form is missing a required field (name, URL, description or category).")
    if not re.match(r"^https?://", url):
        return fail("The URL must start with http:// or https://.")
    if is_blocked(url):
        return fail("This URL points to a private or unofficial host and can't be listed.")
    cat, sub = where.split(" ")[0].split("/")
    valid = {c["id"]: {s["id"] for s in c["subs"]} for c in load_categories()}
    if sub not in valid.get(cat, set()):
        return fail(f"Unknown category '{where}'.")
    known = {url_key(e["url"]) for p in ENTRIES.glob("*.yaml") for e in load_file(p)}
    if url_key(url) in known:
        return fail("This URL is already in the list. Thanks!")

    level = (f.get("level") or "all").split(" ")[-1].lower()
    level = level if level in LEVELS else "all"
    typ = (f.get("type") or "website").split(" ")[0].lower()
    typ = typ if typ in TYPES else "website"
    e = CommentedMap()
    e["name"] = name
    e["url"] = url
    e["description"] = desc if desc.endswith((".", "!", "?", ")")) else desc + "."
    e["sub"] = sub
    e["type"] = typ
    e["level"] = level
    lang = (f.get("language") or "en").split(" ")[0].lower()
    if lang != "en" and re.match(r"^[a-z]{2}$", lang):
        e["lang"] = lang
    if f.get("isbn"):
        e["isbn"] = re.sub(r"[^0-9X]", "", f["isbn"].upper())
    src = CommentedSeq([f"issue-{os.environ.get('ISSUE_NUMBER', '?')}"])
    src.fa.set_flow_style()
    e["sources"] = src
    e["added"] = dt.date.today().isoformat()

    path = ENTRIES / f"{cat}.yaml"
    data = load_file(path)
    data.append(e)
    save_file(path, data)
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a", encoding="utf-8") as fh:
        fh.write(f"name={name}\ncategory={cat}/{sub}\n")
    print(f"Added '{name}' to {path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
