"""Shared helpers for awesome-hw-stack scripts: loading/saving data, vocabularies and URL helpers."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

from ruamel.yaml import YAML
from ruamel.yaml.comments import CommentedSeq

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
ENTRIES = DATA / "entries"
INBOX = DATA / "inbox"

LEVELS = {
    "beginner": ("🟢", "Beginner"),
    "intermediate": ("🟡", "Intermediate"),
    "advanced": ("🔴", "Advanced"),
    "all": ("⚪", "All levels"),
}

TYPES = {
    "article": ("📖", "Article / tutorial"),
    "docs": ("📘", "Documentation"),
    "appnote": ("📄", "Application note / white paper"),
    "datasheet": ("📄", "Datasheet / catalogue"),
    "paper": ("📄", "Paper"),
    "book": ("📚", "Book"),
    "course": ("🎓", "Course"),
    "video": ("📺", "Video"),
    "channel": ("📺", "Channel"),
    "podcast": ("🎙️", "Podcast"),
    "tool": ("🛠️", "Tool / software"),
    "library": ("📦", "Library"),
    "repo": ("📦", "Repository / project"),
    "list": ("📋", "Curated list"),
    "website": ("🌐", "Website"),
    "blog": ("✍️", "Blog"),
    "forum": ("💬", "Forum / thread"),
    "community": ("💬", "Community / platform"),
    "vendor": ("🏭", "Vendor / manufacturer"),
    "event": ("🎪", "Event / conference"),
    "dataset": ("🗃️", "Dataset"),
}

LANGS = {"en": "English", "pt": "Português", "es": "Español", "de": "Deutsch", "ru": "Русский",
         "ar": "العربية", "fr": "Français", "zh": "中文", "ja": "日本語"}

STATUSES = {"ok", "redirect", "unverified", "dead", "archived-repo", "deprecated"}

# Domains that must never appear in the public list (private documents, internal hosts).
BLOCKED_HOST_PATTERNS = [
    r"(^|\.)docs\.google\.com$",
    r"(^|\.)drive\.google\.com$",
    r"(^|\.)sharepoint\.com$",
    r"(^|\.)onedrive\.live\.com$",
    r"(^|\.)dropbox\.com$",          # usually unofficial copies of copyrighted files
    r"(^|\.)pdfdrive\.com$",
    r"^localhost(:\d+)?$",
    r"^[^.]+(:\d+)?$",               # bare hostnames such as "intranet-server:8000"
    r"^(10|127|192\.168|172\.(1[6-9]|2\d|3[01]))\.",
]

TRACKING_PARAMS = re.compile(r"^(utm_.*|gclid|fbclid|mc_cid|mc_eid|ts|hqs|ref_url|si|feature)$", re.I)


def yaml_rt() -> YAML:
    """Round-trip YAML (keeps comments and key order)."""
    y = YAML()
    y.width = 4096
    y.indent(mapping=2, sequence=2, offset=0)
    y.preserve_quotes = True
    return y


def load_categories():
    return yaml_rt().load((DATA / "categories.yaml").read_text(encoding="utf-8"))


def entry_files():
    return sorted(ENTRIES.glob("*.yaml"))


def load_file(path: Path):
    data = yaml_rt().load(path.read_text(encoding="utf-8"))
    return data if data is not None else CommentedSeq()


def save_file(path: Path, data) -> None:
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    header = "".join(line for line in text.splitlines(keepends=True)[:3] if line.startswith("#"))
    import io
    buf = io.StringIO()
    yaml_rt().dump(data, buf)
    body = buf.getvalue()
    if header and not body.startswith("#"):
        body = header + "\n" + body
    path.write_text(body, encoding="utf-8")


def load_all():
    """Return (categories, {cat_id: entries}) with entries as round-trip objects."""
    cats = load_categories()
    out = {}
    for c in cats:
        p = ENTRIES / f"{c['id']}.yaml"
        out[c["id"]] = load_file(p) if p.exists() else CommentedSeq()
    return cats, out


def url_key(url: str) -> str:
    """Normalised key used to detect duplicates."""
    p = urlsplit(url.strip().lower())
    host = p.netloc.removeprefix("www.")
    path = p.path.rstrip("/")
    for suf in ("/index.html", "/index.htm", "/index.php", "/default.htm"):
        if path.endswith(suf):
            path = path[: -len(suf)]
    return host + path + ("?" + p.query if p.query else "")


def is_blocked(url: str) -> bool:
    host = urlsplit(url).netloc.lower()
    return any(re.search(p, host) for p in BLOCKED_HOST_PATTERNS)


def isbn13_ok(isbn: str) -> bool:
    s = re.sub(r"[^0-9X]", "", str(isbn).upper())
    if len(s) == 13 and s.isdigit():
        return sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(s)) % 10 == 0
    if len(s) == 10:
        total = sum((10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(s) if c.isdigit() or c == "X")
        return total % 11 == 0
    return False


def slug(text: str) -> str:
    """GitHub-compatible heading anchor."""
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def clean_url(url: str) -> str:
    """Drop tracking parameters and fragments; point GitHub tree/blob links at the repository."""
    p = urlsplit(url.strip())
    q = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
         if not TRACKING_PARAMS.match(k) and not (k == "tab" and v.startswith("readme"))]
    if p.netloc.endswith("youtube.com") and p.path == "/watch":
        q = [(k, v) for k, v in q if k in ("v", "list")]
    path = p.path
    if p.netloc == "github.com":
        m = re.match(r"^(/[^/]+/[^/]+)/(tree|blob|commits)/.*$", path)
        if m:
            path = m.group(1)
    return urlunsplit((p.scheme, p.netloc, path, urlencode(q), ""))


def url_hash(url: str) -> str:
    """Privacy-preserving fingerprint used in data/ignore.txt (the URL itself is never stored)."""
    return hashlib.sha256(url_key(clean_url(url)).encode()).hexdigest()[:16]


def load_ignore() -> set[str]:
    p = DATA / "ignore.txt"
    if not p.exists():
        return set()
    return {ln.split("#")[0].strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.split("#")[0].strip()}


def known_keys() -> set[str]:
    """url_key of every entry URL and every original (pre-update) URL."""
    keys = set()
    for f in ENTRIES.glob("*.yaml"):
        for e in load_file(f):
            keys.add(url_key(clean_url(e["url"])))
            if e.get("original_url"):
                keys.add(url_key(clean_url(e["original_url"])))
    return keys
