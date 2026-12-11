# Contributing

Thanks for helping make this map better. Every change goes through a pull request that **CI checks automatically** and **a maintainer approves** before it is merged.

## Option 1 — Suggest a resource (no Git needed)

Open the **Suggest a resource** issue form. A bot turns the form into a pull request with the new YAML entry, runs the checks, and links it back to your issue. The maintainer reviews and merges it.

## Option 2 — Edit the YAML

1. Fork the repository and edit the right file in [`data/entries/`](data/entries/). There is one file per category, and the valid `sub` ids are in [`data/categories.yaml`](data/categories.yaml).
2. Add your entry in the matching subcategory block:

   ```yaml
   - name: J1939 Explained – A Simple Intro (CSS Electronics)
     url: https://www.csselectronics.com/pages/j1939-explained-simple-intro-tutorial
     description: Visual introduction to J1939 PGNs, SPNs and DBC decoding.
     sub: j1939
     type: article          # article, docs, appnote, datasheet, paper, book, course, video, channel, podcast,
                            # tool, library, repo, list, website, blog, forum, community, vendor, event, dataset
     level: beginner        # beginner 🟢 · intermediate 🟡 · advanced 🔴 · all ⚪
     lang: pt               # optional, omit for English
     essential: true        # optional ⭐ — only for exceptional, high-signal sources
     isbn: '9780521809269'  # books only
     added: '2026-10-21'
   ```

3. Run the checks locally:

   ```bash
   pip install -r scripts/requirements.txt
   python scripts/validate.py
   python scripts/build.py        # regenerates README.md and the website content
   ```

4. Open a pull request. You don't need to commit `README.md`, because it is regenerated on merge.

Editors with the YAML language server (for example VS Code with the Red Hat YAML extension) autocomplete fields from [`schema/entry.schema.json`](schema/entry.schema.json).

## Rules

- **Public, official links only.** No private documents (Google Docs/Drive, SharePoint, internal hosts), and no unofficial copies of copyrighted books or PDFs. Books are listed as references with ISBN and the publisher's or author's official page.
- **Write your own description**: one sentence on what the resource is and why it's useful, ending with a period.
- **⭐ Essential is rare** (under 10% of entries). It marks knowledge sources of exceptional depth or clarity, such as a course, book, guide or blog you would point a colleague to first. A tool being popular is not enough.
- **No duplicates.** The validator rejects URLs that are already in the list.
- **Keep it on-topic**: electronics, firmware, protocols, embedded software, hardware security, manufacturing, and the career and business side of hardware.

## Bot-maintained fields

Don't edit these by hand. The weekly link-health workflow maintains them and opens a pull request for review:

| Field | Meaning |
|---|---|
| `status` | `ok`, `redirect`, `unverified` (site blocks bots), `dead`, `archived-repo`, `deprecated` |
| `archive_url` | Latest Wayback Machine snapshot |
| `checked` | Date of the last check |
| `fail_count` | Consecutive failed checks; a link becomes `dead` after 2 |
| `stars`, `pushed_at` | GitHub repository metadata |

## Importing bookmarks (maintainer workflow)

Export your Chrome bookmarks (`chrome://bookmarks` → ⋮ → *Export bookmarks*), then:

```bash
python scripts/import_bookmarks.py bookmarks.html --folder "awesome"
```

New, non-duplicate, non-private links land in `data/inbox/` for triage. Move each one into the right category file, fill in `sub`, `type`, `level` and `description`, then delete the inbox file.
