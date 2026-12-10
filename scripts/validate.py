#!/usr/bin/env python3
"""Validate every data file: schema, subcategories, duplicates, blocked domains and ISBNs.

Usage: python scripts/validate.py [--inbox]
Exit code 1 when an error is found, so CI blocks the pull request.
"""
from __future__ import annotations

import json
import sys

from jsonschema import Draft202012Validator

from hwstack import ROOT, ENTRIES, INBOX, load_categories, load_file, url_key, is_blocked, isbn13_ok


def plain(obj):
    return json.loads(json.dumps(obj, default=str))


def main() -> int:
    schema = json.loads((ROOT / "schema" / "entry.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    cats = load_categories()
    subs = {c["id"]: {s["id"] for s in c["subs"]} for c in cats}
    errors: list[str] = []
    seen: dict[str, str] = {}

    files = sorted(ENTRIES.glob("*.yaml"))
    if "--inbox" in sys.argv:
        files += sorted(INBOX.glob("*.yaml"))

    for path in files:
        cat = path.stem
        rel = path.relative_to(ROOT)
        if path.parent == ENTRIES and cat not in subs:
            errors.append(f"{rel}: file name is not a category id in data/categories.yaml")
            continue
        data = plain(load_file(path))
        for err in validator.iter_errors(data):
            loc = "/".join(str(p) for p in err.absolute_path)
            errors.append(f"{rel} [{loc}]: {err.message}")
        for i, e in enumerate(data):
            if not isinstance(e, dict) or "url" not in e:
                continue
            where = f"{rel} #{i} '{e.get('name', '?')}'"
            if path.parent == ENTRIES and e.get("sub") not in subs.get(cat, set()):
                errors.append(f"{where}: unknown sub '{e.get('sub')}' for category '{cat}'")
            if is_blocked(e["url"]):
                errors.append(f"{where}: URL host is blocked (private or unofficial copy): {e['url']}")
            if e.get("type") == "book" and "isbn" in e and not isbn13_ok(e["isbn"]):
                errors.append(f"{where}: invalid ISBN checksum {e['isbn']}")
            k = url_key(e["url"])
            if k in seen:
                errors.append(f"{where}: duplicate URL (already in {seen[k]})")
            else:
                seen[k] = where
            d = e.get("description", "")
            if d and not d.rstrip().endswith((".", "!", "?", ")")):
                errors.append(f"{where}: description should end with a period")

    for msg in errors:
        print(f"::error::{msg}" if "GITHUB_ACTIONS" in __import__("os").environ else f"ERROR {msg}")
    print(f"Checked {len(seen)} entries in {len(files)} files: {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
