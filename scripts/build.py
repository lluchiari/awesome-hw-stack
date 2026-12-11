#!/usr/bin/env python3
"""Generate README.md and the Starlight website content from data/*.yaml.

Usage:
  python scripts/build.py           # write README.md and site/ content
  python scripts/build.py --check   # exit 1 if README.md is out of date (used in CI)
"""
from __future__ import annotations

import json
import sys
from collections import Counter

from hwstack import ROOT, LEVELS, TYPES, LANGS, load_all, yaml_rt

META = yaml_rt().load((ROOT / "data" / "meta.yaml").read_text(encoding="utf-8"))
REPO_URL = f"https://github.com/{META['owner']}/{META['repo']}"
SITE_URL = f"https://{META['owner']}.github.io/{META['repo']}/"

ACKNOWLEDGEMENTS = [
    # Only lists whose content was merged AND whose license allows it (checked 2026-10-21 and 2026-12-10).
    ("kitspace/awesome-electronics", "https://github.com/kitspace/awesome-electronics", "CC0-1.0"),
    ("delftopenhardware/awesome-open-hardware", "https://github.com/delftopenhardware/awesome-open-hardware", "CC0-1.0"),
    ("SergioGasquez/awesome-electronic-engineering", "https://github.com/SergioGasquez/awesome-electronic-engineering", "CC0-1.0"),
    ("aolofsson/awesome-opensource-hardware", "https://github.com/aolofsson/awesome-opensource-hardware", "MIT; links only, descriptions rewritten"),
]


class Anchors:
    """Reproduce GitHub's heading-anchor algorithm, including -1, -2 suffixes for repeats."""

    def __init__(self):
        self.used = Counter()

    def __call__(self, heading: str) -> str:
        import re
        s = heading.strip().lower()
        s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE).replace(" ", "-")
        n = self.used[s]
        self.used[s] += 1
        return s if n == 0 else f"{s}-{n}"


def entry_line(e, show_lang: bool = True) -> str:
    lvl = LEVELS[e["level"]][0]
    typ = TYPES[e["type"]][0]
    status = e.get("status")
    url = e["url"]
    tail = []
    if status == "dead":
        if e.get("archive_url"):
            url = e["archive_url"]
            tail.append("🗄️ *archived copy, original offline*")
        else:
            tail.append("⚠️ *offline*")
    elif e.get("archive_url"):
        tail.append(f"[🗄️]({e['archive_url']} \"Wayback Machine snapshot\")")
    if status == "archived-repo":
        tail.append("🧊 *archived repo*")
    if status == "deprecated":
        tail.append("⛔ *discontinued*")
    star = " ⭐" if e.get("essential") else ""
    lang = f" `{e['lang'].upper()}`" if show_lang and e.get("lang") and e["lang"] != "en" else ""
    isbn = f" ISBN {e['isbn']}." if e.get("isbn") else ""
    note = f" *{e['note']}*" if e.get("note") else ""
    extra = (" " + " · ".join(tail)) if tail else ""
    return f"- {lvl} {typ} [{e['name']}]({url}){star}{lang} — {e['description']}{isbn}{note}{extra}"


def legend_md() -> str:
    lv = " · ".join(f"{v[0]} {v[1]}" for v in LEVELS.values())
    seen, ty = set(), []
    for v in TYPES.values():
        if v[0] in seen:
            continue
        seen.add(v[0])
        labels = " / ".join(x[1].split(" / ")[0] for x in TYPES.values() if x[0] == v[0])
        ty.append(f"{v[0]} {labels}")
    return (
        "| | |\n|---|---|\n"
        f"| **Level** | {lv} |\n"
        f"| **Type** | {' · '.join(ty)} |\n"
        "| **Marks** | ⭐ Essential (exceptional source) · `PT` language other than English · "
        "🗄️ Wayback Machine snapshot · ⚠️ offline · 🧊 archived repo · ⛔ discontinued |\n"
    )


def build_readme(cats, data) -> str:
    total = sum(len(v) for v in data.values())
    ess = sum(1 for v in data.values() for e in v if e.get("essential"))
    anchors = Anchors()
    out = []
    out.append('<div align="center">\n')
    out.append(f"# {META['title']}\n")
    out.append(f"**{META['tagline']}**<br>\n{META['description']}\n")
    out.append(
        f"[![Entries](https://img.shields.io/badge/entries-{total}-informational)](#contents) "
        f"[![Link health]({REPO_URL}/actions/workflows/link-health.yml/badge.svg)]({REPO_URL}/actions/workflows/link-health.yml) "
        f"[![Website](https://img.shields.io/badge/website-browse%20%26%20filter-8A2BE2)]({SITE_URL}) "
        "[![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey)](LICENSE)\n"
    )
    out.append("</div>\n")
    anchors("awesome-hw-stack")
    out.append(
        "> This README is generated from [`data/`](data/) by [`scripts/build.py`](scripts/build.py). "
        "Edit the YAML files, not this file. Prefer filtering by level and type? Use the "
        f"[website]({SITE_URL}explore/).\n"
    )
    out.append("## How to read this list\n")
    anchors("How to read this list")
    out.append(legend_md())
    out.append(f"\n{ess} of {total} entries are marked ⭐. The mark is reserved for exceptional sources, so most entries don't have it.\n")

    out.append("## Contents\n")
    anchors("Contents")
    # pre-compute anchors in document order
    plan = []
    for i, c in enumerate(cats, 1):
        head = f"{c['icon']} {c['title']}"
        a = anchors(head)
        subs = []
        for s in c["subs"]:
            items = [e for e in data[c["id"]] if e["sub"] == s["id"]]
            if items:
                subs.append((s, anchors(s["title"]), items))
        if c["id"] == "brasil":
            subs.append(({"title": "Conteúdo em português (todas as seções)", "id": "_pt"},
                         anchors("Conteúdo em português (todas as seções)"), None))
        plan.append((i, c, head, a, subs))
    for i, c, head, a, subs in plan:
        sublinks = " · ".join(f"[{s['title']}](#{sa})" for s, sa, _ in subs)
        out.append(f"{i}. **[{head}](#{a})** — {sublinks}")
    out.append("")

    pt_entries = [(c, e) for c in cats if c["id"] != "brasil" for e in data[c["id"]] if e.get("lang") == "pt"]
    for i, c, head, a, subs in plan:
        out.append(f"## {head}\n")
        out.append(f"*{c['description']}*\n")
        for s, sa, items in subs:
            out.append(f"### {s['title']}\n")
            if items is None:  # Portuguese aggregation
                sub_title = {c2["id"]: {x["id"]: x["title"] for x in c2["subs"]} for c2 in cats}
                for c2, e in pt_entries:
                    out.append(f"- {LEVELS[e['level']][0]} {TYPES[e['type']][0]} [{e['name']}]({e['url']}) — "
                               f"*{c2['title']} › {sub_title[c2['id']][e['sub']]}*")
            else:
                out.extend(entry_line(e, show_lang=c["id"] != "brasil") for e in items)
            out.append("")
        out.append("**[⬆ back to contents](#contents)**\n")

    out.append("## Stats\n")
    anchors("Stats")
    out.append("| Layer | Entries | ⭐ |\n|---|---:|---:|")
    for i, c, head, a, subs in plan:
        n = len(data[c["id"]])
        k = sum(1 for e in data[c["id"]] if e.get("essential"))
        out.append(f"| {head} | {n} | {k} |")
    out.append(f"| **Total** | **{total}** | **{ess}** |\n")

    out.append("## Contributing\n")
    anchors("Contributing")
    out.append(
        f"Suggestions are welcome. The easiest way is the **[Suggest a resource]({REPO_URL}/issues/new?template=suggest-resource.yml)** "
        "form: a bot turns it into a pull request, CI checks it, and a maintainer reviews it before merge. "
        "To edit the YAML directly, see [CONTRIBUTING.md](CONTRIBUTING.md). Maintainers: [docs/SETUP.md](docs/SETUP.md).\n"
    )
    out.append("## Acknowledgements\n")
    anchors("Acknowledgements")
    out.append("Parts of this list were merged from these lists, used under their licenses:\n")
    for name, url, lic in ACKNOWLEDGEMENTS:
        out.append(f"- [{name}]({url}) ({lic})")
    out.append("")
    out.append("## License\n")
    anchors("License")
    out.append(
        "[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)\n\n"
        "The list content is dedicated to the public domain under [CC0 1.0](LICENSE). "
        "The scripts in [`scripts/`](scripts/) and the website in [`site/`](site/) are under the [MIT License](scripts/LICENSE). "
        "Linked resources belong to their respective owners. Books are listed as references with official links only.\n"
    )
    return "\n".join(out)


def build_site(cats, data) -> None:
    site = ROOT / "site"
    docs = site / "src" / "content" / "docs"
    stack = docs / "stack"
    stack.mkdir(parents=True, exist_ok=True)
    for old in stack.glob("*.md"):
        old.unlink()
    gen = site / "src" / "generated"
    gen.mkdir(parents=True, exist_ok=True)
    (gen / "meta.json").write_text(json.dumps(
        {"owner": META["owner"], "repo": META["repo"], "title": META["title"],
         "tagline": META["tagline"], "description": META["description"].strip()},
        ensure_ascii=False, indent=2), encoding="utf-8")

    rows = []
    for order, c in enumerate(cats, 1):
        lines = ["---", f"title: \"{c['icon']} {c['title']}\"", f"description: \"{c['description']}\"",
                 "sidebar:", f"  order: {order}", f"  label: \"{c['icon']} {c['title']}\"", "---", ""]
        lines.append(f"{c['description']} Legend: [how to read](../../legend/).\n")
        for s in c["subs"]:
            items = [e for e in data[c["id"]] if e["sub"] == s["id"]]
            if not items:
                continue
            lines.append(f"## {s['title']}\n")
            lines.extend(entry_line(e, show_lang=c["id"] != "brasil") for e in items)
            lines.append("")
        (stack / f"{order:02d}-{c['id']}.md").write_text("\n".join(lines), encoding="utf-8")
        sub_title = {x["id"]: x["title"] for x in c["subs"]}
        for e in data[c["id"]]:
            rows.append({
                "n": e["name"], "u": e.get("archive_url") if e.get("status") == "dead" and e.get("archive_url") else e["url"],
                "d": e["description"], "c": c["id"], "ct": f"{c['icon']} {c['title']}", "s": sub_title[e["sub"]],
                "t": e["type"], "l": e["level"], "g": e.get("lang", "en"), "e": bool(e.get("essential")),
                "st": e.get("status", ""),
            })
    public = site / "public"
    public.mkdir(parents=True, exist_ok=True)
    (public / "entries.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (gen / "vocab.json").write_text(json.dumps(
        {"levels": LEVELS, "types": TYPES, "langs": LANGS,
         "cats": [{"id": c["id"], "title": f"{c['icon']} {c['title']}"} for c in cats]},
        ensure_ascii=False, indent=1), encoding="utf-8")

    # Home page cards
    cards = "\n".join(
        f'  <LinkCard title="{c["icon"]} {c["title"]}" description="{c["description"]} ({len(data[c["id"]])} entries)" '
        f'href="stack/{i:02d}-{c["id"]}/" />'
        for i, c in enumerate(cats, 1))
    total = sum(len(v) for v in data.values())
    (docs / "index.mdx").write_text(f"""---
title: "{META['title']}"
description: "{META['description'].strip()}"
template: splash
hero:
  tagline: "{META['tagline']} {total} curated resources on electronics, firmware, protocols and embedded Linux."
  actions:
    - text: Explore & filter
      link: explore/
      icon: magnifier
      variant: primary
    - text: Start at the bottom of the stack
      link: stack/01-fundamentals/
      icon: right-arrow
      variant: secondary
---

import {{ CardGrid, LinkCard }} from '@astrojs/starlight/components';

## The stack, from low to high level

<CardGrid>
{cards}
</CardGrid>
""", encoding="utf-8")

    (docs / "legend.md").write_text("---\ntitle: How to read this list\ndescription: Levels, types and marks used across the list.\n---\n\n"
                                    + legend_md() + "\n⭐ is reserved for exceptional sources, so most entries don't have it.\n", encoding="utf-8")

    sub_titles = {c2["id"]: {x["id"]: x["title"] for x in c2["subs"]} for c2 in cats}
    pt = ["---", "title: \"🇧🇷 Português\"", "description: Recursos brasileiros e conteúdo em português.", "---", "",
          "Recursos específicos do Brasil estão na seção [Brasil](../stack/18-brasil/). "
          "Abaixo, todo o conteúdo em português espalhado pelas outras seções.", ""]
    for c in cats:
        items = [e for e in data[c["id"]] if e.get("lang") == "pt"]
        if items:
            pt.append(f"## {c['icon']} {c['title']}\n")
            pt.extend(entry_line(e) + f" *({sub_titles[c['id']][e['sub']]})*" for e in items)
            pt.append("")
    (docs / "portugues.md").write_text("\n".join(pt), encoding="utf-8")

    contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    body = contributing.split("\n", 1)[1] if contributing.startswith("# ") else contributing
    (docs / "contributing.md").write_text("---\ntitle: Contributing\ndescription: How to suggest and add resources.\n---\n"
                                          + body.replace("](scripts/", f"]({REPO_URL}/blob/main/scripts/")
                                          .replace("](data/", f"]({REPO_URL}/blob/main/data/")
                                          .replace("](schema/", f"]({REPO_URL}/blob/main/schema/"),
                                          encoding="utf-8")


def build_issue_form(cats) -> None:
    """Regenerate the issue form so its category dropdown always matches data/categories.yaml."""
    opts = []
    for c in cats:
        for sub in c["subs"]:
            opts.append(f"{c['id']}/{sub['id']} — {c['title']} › {sub['title']}")
    q = lambda t: '"' + t.replace('"', '\\"') + '"'
    types = "\n".join(f"        - {q(k + ' — ' + v[1])}" for k, v in TYPES.items())
    levels = "\n".join(f"        - {q(v[0] + ' ' + k)}" for k, v in LEVELS.items())
    langs = "\n".join(f"        - {q(k + ' — ' + v)}" for k, v in LANGS.items())
    cats_opts = "\n".join(f"        - {q(o)}" for o in opts)
    form = f"""# Generated by scripts/build.py — edit data/categories.yaml instead.
name: Suggest a resource
description: Propose a link for the list. A bot opens a pull request; a maintainer reviews it.
title: "[Suggestion] "
labels: [suggestion]
body:
  - type: markdown
    attributes:
      value: |
        Thanks! Public, official links only (no private documents or unofficial copies of books).
        For books, link the publisher or author page and add the ISBN.
  - type: input
    id: name
    attributes:
      label: Name
      placeholder: J1939 Explained – A Simple Intro (CSS Electronics)
    validations:
      required: true
  - type: input
    id: url
    attributes:
      label: URL
      placeholder: https://
    validations:
      required: true
  - type: textarea
    id: description
    attributes:
      label: Description
      description: One sentence, in your own words, on what it is and why it is useful.
    validations:
      required: true
  - type: dropdown
    id: category
    attributes:
      label: Category
      options:
{cats_opts}
    validations:
      required: true
  - type: dropdown
    id: type
    attributes:
      label: Type
      options:
{types}
    validations:
      required: true
  - type: dropdown
    id: level
    attributes:
      label: Level
      options:
{levels}
    validations:
      required: true
  - type: dropdown
    id: language
    attributes:
      label: Language
      options:
{langs}
  - type: input
    id: isbn
    attributes:
      label: ISBN
      description: Books only.
"""
    path = ROOT / ".github" / "ISSUE_TEMPLATE" / "suggest-resource.yml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(form, encoding="utf-8")


def sorted_data(cats, data):
    """Render order: subcategory order from categories.yaml, then name (case-insensitive)."""
    out = {}
    for c in cats:
        order = {s["id"]: i for i, s in enumerate(c["subs"])}
        out[c["id"]] = sorted(data[c["id"]], key=lambda e: (order.get(e["sub"], 99), e["name"].casefold()))
    return out


def main() -> int:
    cats, data = load_all()
    data = sorted_data(cats, data)
    readme = build_readme(cats, data)
    path = ROOT / "README.md"
    if "--check" in sys.argv:
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != readme:
            print("README.md is out of date. Run: python scripts/build.py")
            return 1
        print("README.md is up to date.")
        return 0
    path.write_text(readme, encoding="utf-8")
    build_site(cats, data)
    build_issue_form(cats)
    print(f"README.md and site content written ({sum(len(v) for v in data.values())} entries).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
