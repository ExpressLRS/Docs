#!/usr/bin/env python3
"""i18n pipeline for the ExpressLRS docs (Zensical).

Design: one extra Zensical build per language. Each build uses a copy of
docs/ with that language's translated files overlaid, so untranslated pages
fall back to English. English lives at "/", translations at "/<code>/".

Per language, under i18n/<code>/:
  docs/<path>    translated md mirror (created by `scaffold`)
  overrides/      optional template overlay (hand-written, copied over)
  nav.toml        flat "English title" = "Translated title"  (`init`)
  strings.toml    flat key = "text" template strings          (`init`)
  sources.json    {path: sha256 of English at scaffold time}   (`scaffold`)
  GLOSSARY.md     translator's glossary (not built)

Commands: init, scaffold, check, status, next, build.
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from collections import Counter
from pathlib import Path

from markdown.extensions.toc import slugify as md_slugify

ROOT = Path(__file__).resolve().parent.parent
ZENSICAL_TOML = ROOT / "zensical.toml"
DOCS = ROOT / "docs"
OVERRIDES = ROOT / "overrides"
I18N = ROOT / "i18n"
BUILD = ROOT / "build" / "i18n"
SITE = ROOT / "site"

DEFAULT_EXCLUDE = [
    "blog/**",
    "gsod.md",
    "info/privacy-policy.md",
    "info/terms-and-conditions.md",
    "info/licenses.md",
]

# `config.extra.strings.<key> or "default"` / `or 'default'` (1.4 pattern)
STRING_RE = re.compile(
    r"""config\.extra\.strings\.([A-Za-z0-9_]+)\s+or\s+(?:"([^"]*)"|'([^']*)')"""
)

HEADING_RE = re.compile(r"^\s*#{1,6}(\s|$)")
ADMONITION_RE = re.compile(r"^\s*(!!!|\?\?\+|\?\?\?)\s+(\S+)")
LIST_RE = re.compile(r"^\s*([-*+]|\d+[.)])(\s|$)")
REFDEF_RE = re.compile(r"^\s*\[([^\]]+)\]:")
TAB_RE = re.compile(r"^\s*===")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
IDCOUNT_RE = re.compile(r"^(.*)_([0-9]+)$")
LINK_TARGET_RE = re.compile(r"\]\(([^)]*)\)")
SHORTCUT_REF_RE = re.compile(r"\[([^\]\[]+)\](?![\[(])")
ALPHA_WORD_RE = re.compile(r"[A-Za-z]+")

# Script-contamination detector: CJK (incl. kana & extensions), Hangul,
# Cyrillic, Arabic, Thai. A character from these blocks is an error unless it
# also occurs on the same line of the English source.
FOREIGN_CHAR_RE = re.compile(
    "["
    "\u3040-\u30ff"      # kana
    "\u3400-\u4dbf"      # CJK ext A
    "\u4e00-\u9fff"      # CJK unified
    "\uf900-\ufaff"      # CJK compat
    "\uac00-\ud7af"      # Hangul syllables
    "\u1100-\u11ff"      # Hangul Jamo
    "\u3130-\u318f"      # Hangul compat Jamo
    "\u0400-\u04ff"      # Cyrillic
    "\u0500-\u052f"      # Cyrillic supplement
    "\u0600-\u06ff"      # Arabic
    "\u0750-\u077f"      # Arabic supplement
    "\u0e00-\u0e7f"      # Thai
    "]"
)


# ---------------------------------------------------------------------------
# config / languages
# ---------------------------------------------------------------------------

def load_toml(path: Path) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def zensical_project() -> dict:
    return load_toml(ZENSICAL_TOML)["project"]


def languages() -> list[tuple[str, str]]:
    """[(code, theme-lang)] for every alternate entry with lang != "en".
    code = link stripped of slashes."""
    out = []
    for alt in zensical_project()["extra"]["alternate"]:
        if alt["lang"] != "en":
            out.append((alt["link"].strip("/"), alt["lang"]))
    return out


def require_code(code: str) -> str:
    known = [c for c, _ in languages()]
    if code not in known:
        sys.exit(f"error: unknown language code {code!r} (known: {', '.join(known)})")
    return code


def ensure_i18n_config() -> list[str]:
    """Create i18n/config.toml with the default exclude globs if missing."""
    path = I18N / "config.toml"
    if not path.exists():
        I18N.mkdir(exist_ok=True)
        write_flat_toml(path, [("exclude", DEFAULT_EXCLUDE)])
    return load_toml(path)["exclude"]


def write_flat_toml(path: Path, items: list[tuple[str, object]]) -> None:
    """Flat TOML: one quoted key per line, values inline (json strings)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"{json.dumps(k)} = {toml_inline(v)}" for k, v in items]
    path.write_text("\n".join(lines) + "\n")


def toml_inline(value: object) -> str:
    """Minimal TOML value serializer: strings via json.dumps, bools, numbers,
    lists [...], dicts { "k" = v, ... } inline."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "[" + ", ".join(toml_inline(v) for v in value) + "]"
    if isinstance(value, dict):
        inner = ", ".join(f"{json.dumps(k)} = {toml_inline(v)}" for k, v in value.items())
        return "{ " + inner + " }"
    raise TypeError(f"cannot serialize {type(value).__name__}")


# ---------------------------------------------------------------------------
# pages / nav
# ---------------------------------------------------------------------------

def nav_titles(project: dict) -> list[str]:
    """Every nav title, unique, in nav order."""
    titles: list[str] = []
    seen: set[str] = set()

    def walk(items: list) -> None:
        for item in items:
            for title, value in item.items():
                if title not in seen:
                    seen.add(title)
                    titles.append(title)
                if isinstance(value, list):
                    walk(value)

    walk(project["nav"])
    return titles


def nav_md_paths(project: dict) -> list[str]:
    """Nav .md targets in nav order, unique."""
    paths: list[str] = []
    seen: set[str] = set()

    def walk(items: list) -> None:
        for item in items:
            for _title, value in item.items():
                if isinstance(value, str):
                    if value.endswith(".md") and value not in seen:
                        seen.add(value)
                        paths.append(value)
                elif isinstance(value, list):
                    walk(value)

    walk(project["nav"])
    return paths


def translatable_pages(exclude: list[str], nav_paths: list[str]) -> list[str]:
    """docs/**/*.md not excluded; order = first appearance in nav, then rest
    alphabetically."""
    all_md = sorted(p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md"))
    excluded = {p for p in all_md if any(fnmatch.fnmatchcase(p, g) for g in exclude)}
    translatable = [p for p in all_md if p not in excluded]
    in_nav = [p for p in dict.fromkeys(nav_paths) if p in set(translatable)]
    return in_nav + sorted(p for p in translatable if p not in set(in_nav))


def translated_docs(code: str) -> Path:
    return I18N / code / "docs"


# ---------------------------------------------------------------------------
# line classification (shared by scaffold and check)
# ---------------------------------------------------------------------------

def classify_lines(lines: list[str]) -> list[str]:
    """One kind per line, fence- and front-matter-aware."""
    kinds: list[str] = []
    in_fence = False
    in_fm = False
    fm_open = False
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if idx == 0 and stripped == "---":
            in_fm = True
            fm_open = True
            kinds.append("fm")
            continue
        if in_fm:
            if stripped == "---":
                in_fm = False
                fm_open = False
            kinds.append("fm")
            continue
        if in_fence:
            if FENCE_RE.match(line):
                in_fence = False
                kinds.append("fence")
            else:
                kinds.append("code")
            continue
        if FENCE_RE.match(line):
            in_fence = True
            kinds.append("fence")
            continue
        kinds.append(line_kind(line))
    return kinds


def line_kind(line: str) -> str:
    stripped = line.strip()
    if not stripped:
        return "blank"
    if HEADING_RE.match(line):
        return "heading"
    m = ADMONITION_RE.match(line)
    if m:
        return f"admonition:{m.group(2)}"
    if TAB_RE.match(line):
        return "tab"
    m = LIST_RE.match(line)
    if m:
        marker = m.group(1)
        return "list:bullet" if marker in ("-", "*", "+") else "list:ordered"
    if line.lstrip().startswith(">"):
        return "quote"
    if stripped.startswith("|"):
        return "table"
    if stripped.startswith("<"):
        return "html"
    m = REFDEF_RE.match(line)
    # Footnote definitions ([^label]:) carry translatable prose, so they
    # are not treated as byte-identical ref definitions.
    if m and not m.group(1).startswith("^"):
        return "refdef"
    return "text"


def is_prose_line(line: str, kind: str) -> bool:
    """Prose line per the spec: outside fences; not blank; not a ref
    definition; not a tab line; not only HTML tags; >=3 alphabetic words."""
    if kind in ("blank", "code", "fence", "refdef", "tab", "fm", "html"):
        return False
    if not ALPHA_WORD_RE.search(line):
        return False
    return len(ALPHA_WORD_RE.findall(line)) >= 3


# Titles (admonition titles, heading texts) that are already valid words in
# the target language, so an identical title is not an untranslated title.
# Compared case-insensitively.
SAME_WORD_TITLES = {
    "fr": {"Attention", "Note", "Info", "Important", "Introduction", "Modes",
           "Description", "Installation", "Identification", "Modification",
           "Maintenance", "Binding", "Timeouts",
           "LUA Status"},
    "es": {"Info"},
    # Portuguese words that are legitimately identical to English.
    "pt": {"Info"},
    # German words that are legitimately identical to English.
    "de": {"Info", "Hardware", "Software", "Firmware", "Regulatory Domain",
           "Troubleshooting", "Installation", "Setup", "Download",
           "Binding", "Timeouts"},
}

# Titles intentionally kept in English: glossary-fixed product terms
# (Binding Phrase, Backpack, bootloader), labels that appear verbatim in the
# English Lua-script / Web-UI, and product names. Never flagged.
NAME_TITLES = {
    "Backpack", "Bind", "Binding Phrase", "Binding Phrases", "Blackbox", "Bump to Loan",
    "Bootloaders",
    "Cura Slicer", "Continuous Wave", "ExpressLRS 3.0 Web UI",
    "ExpressLRS 4.0 Web UI", "Gemini Xrossband", "Hardware Layout",
    "LR1121 Firmware", "Loan Model/Return Model", "Model ID", "Model Match",
    "Nuclear RX", "Nuclear TX", "Output Mapping", "Team Race",
    "VTX Administrator", "VTX Control",
    "Mission Planner Setup (Serial)", "Mission Planner Setup (UDP)",
    "QGroundControl Setup (Serial)", "QGroundControl Setup (UDP)",
}

# All-caps English words that are NOT acronyms: they look like names but must
# be translated (NOTICE, WARNING, FYI, ...).
ENGLISH_CAPS_WORDS = {
    "advisory", "attention", "caution", "danger", "example", "failure",
    "fyi", "hint", "important", "info", "information", "note", "notice",
    "success", "tip", "warning",
}

# Common English function words that should not survive into a translation
# line that was otherwise translated. Flagged per line, case-insensitive.
ENGLISH_FUNC_WORDS = {
    "the", "and", "therefore", "which", "with", "through", "however",
    "moreover", "because", "should", "would", "could", "their", "there",
    "these", "those", "this", "that", "when", "while", "where", "your",
    "you", "are", "were", "been", "have", "into", "from", "will", "only",
    "very", "most", "mostly", "really", "such", "than", "then", "them",
    "they", "what", "about", "after", "before", "other", "some",
}

# Words from the list above that are also legitimate words of the target
# language, kept per language. Minimal on purpose.
FUNC_WORD_EXCEPTIONS = {
    "de": {"will"},  # German modal verb ("er will"), not an English leftover
}

# Removals before the function-word scan: anchors, code spans, link/image
# targets (text kept), reference-link labels, ref definitions, HTML tags,
# URLs, **bold** spans, and quoted UI labels.
FUNCWORD_STRIP_RES = [
    (re.compile(r"\{#[^}]*\}"), ""),                    # {#anchor}
    (re.compile(r"`[^`]*`"), ""),                       # inline code
    (re.compile(r"!\[([^\]]*)\]\([^)]*\)"), r"\1"),     # image -> alt text
    (re.compile(r"\[([^\]]*)\]\([^)]*\)"), r"\1"),      # link -> text
    (re.compile(r"\[([^\]]*)\]\[[^\]]*\]"), r"\1"),     # ref link -> text
    (re.compile(r"^\s*\[[^\]]+\]:\s*\S+.*$"), ""),      # ref definition line
    (re.compile(r"<[^>]+>"), ""),                       # HTML tags
    (re.compile(r"https?://\S+"), ""),                  # URLs
    (re.compile(r"\bwww\.\S+"), ""),                    # bare www. URLs
    (re.compile(r"\*\*[^*]+\*\*"), ""),                 # **bold** spans
    (re.compile(r"__[^_]+__"), ""),                     # __bold__ spans
    (re.compile(r'"[^"]*"'), ""),                       # quoted UI labels
]

# Standalone words only: tokens glued to hyphens or word characters are part
# of compounds ("over-the-air", "Drag-and-drop", "non-PWM") and not flagged.
WORD_TOKEN_RE = re.compile(r"(?<![-\w])[A-Za-z]+(?![-\w])")


def english_func_word_hits(code: str, line: str) -> list[str]:
    """English function words left in a translated line, after stripping
    markup, code, targets, bold spans and quoted labels."""
    t = line
    for rx, repl in FUNCWORD_STRIP_RES:
        t = rx.sub(repl, t)
    allowed = ENGLISH_FUNC_WORDS - FUNC_WORD_EXCEPTIONS.get(code, set())
    hits = {w.lower() for w in WORD_TOKEN_RE.findall(t)} & allowed
    return sorted(hits)


TITLE_TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9.\-/]*")
ADMONITION_TITLE_RE = re.compile(r'^\s*(?:!!!|\?\?\+|\?\?\?)\s+\S+\s+"([^"]*)"')
HEADING_ID_RE = re.compile(r"\s*\{(?:#\s*)?#?[A-Za-z0-9_-]+\}\s*$")
HEADING_MARKS_RE = re.compile(r"^\s*#{1,6}\s*")


def title_is_names_only(title: str) -> bool:
    """True when a title consists only of names/acronyms/code (e.g.
    "ExpressLRS", "UART", "`CRSF`", "FM30", "2.4GHz") — identical titles
    made of those are not flagged as untranslated."""
    t = re.sub(r"`[^`]*`", " ", title)              # code spans
    t = re.sub(r":[A-Za-z0-9_-]+:", " ", t)         # :new: style shortcodes
    t = re.sub(r"<[^>]+>", " ", t)                  # HTML tags (custom-heading)
    tokens = TITLE_TOKEN_RE.findall(t)
    if not tokens:
        return True
    for tok in tokens:
        letters = [c for c in tok if c.isalpha()]
        if not letters or any(c.isdigit() for c in tok):
            continue                                 # FM30, 2.4GHz, v2, 4.0
        uppers = sum(1 for c in letters if c.isupper())
        if uppers == len(letters):
            if tok.lower() not in ENGLISH_CAPS_WORDS:
                continue                             # UART, CRSF, FAQ, MAVLINK
            return False                             # NOTICE, WARNING, FYI
        if uppers >= 2:
            continue                                 # ExpressLRS, GemX, HoTT
        return False                                 # plain English word
    return True


def untranslated_title(code: str, en_line: str, tr_line: str, kind: str) -> bool:
    """True when an admonition title or heading text (without {#id}) is
    identical to the English one and is not names/acronyms/code-only or a
    word that is already valid in the target language."""
    if kind.startswith("admonition:"):
        m_en = ADMONITION_TITLE_RE.match(en_line)
        m_tr = ADMONITION_TITLE_RE.match(tr_line)
        if not (m_en and m_tr):
            return False
        title = m_en.group(1).strip()
        if m_tr.group(1).strip() != title:
            return False
    elif kind == "heading":
        title = HEADING_MARKS_RE.sub("", HEADING_ID_RE.sub("", en_line)).strip()
        tr_title = HEADING_MARKS_RE.sub("", HEADING_ID_RE.sub("", tr_line)).strip()
        if tr_title != title:
            return False
    else:
        return False
    if not title or title in NAME_TITLES:
        return False
    same = {w.lower() for w in SAME_WORD_TITLES.get(code, ())}
    if title.lower() in same:
        return False
    return not title_is_names_only(title)


def prose_word_count(line: str) -> int:
    """Alphabetic word count of a line's prose after removing inline code
    spans, image syntax (incl. alt text), attribute lists, URLs and HTML
    tags — used to filter untranslated-line warnings down to real prose."""
    t = re.sub(r"`[^`]*`", "", line)                  # inline code spans
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)        # images with target
    t = re.sub(r"!\[[^\]]*\]", "", t)                 # shortcut images
    t = re.sub(r"\{[^}]*\}", "", t)                   # attribute lists
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)     # inline links -> text
    t = re.sub(r"https?://\S+", "", t)                # bare URLs
    t = re.sub(r"<[^>]+>", "", t)                     # HTML tags
    return len(ALPHA_WORD_RE.findall(t))


# ---------------------------------------------------------------------------
# heading ids (must equal what the English build generates)
# ---------------------------------------------------------------------------

def unique_id(id_: str, used: set[str]) -> str:
    """Python-Markdown toc's unique(): append _1, _2 ... until unique."""
    while id_ in used or not id_:
        m = IDCOUNT_RE.match(id_)
        if m:
            id_ = "%s_%d" % (m.group(1), int(m.group(2)) + 1)
        else:
            id_ = "%s_%d" % (id_, 1)
    used.add(id_)
    return id_


def heading_text_to_id(text: str) -> str:
    """The id the English build gives a heading: Python-Markdown's toc
    slugifies strip_tags(render_inner_html(...)); approximate the inline
    stripping on the raw source text."""
    t = text
    t = re.sub(r"<[^>]*>", "", t)                      # inline HTML (strip_tags)
    t = re.sub(r":[+\-\w]+:", "", t)                    # emoji shortcodes (render to <img>)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)       # images vanish (strip_tags)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)   # inline links -> text
    t = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", t)  # reference links -> text
    t = t.replace("`", "")                             # code spans
    # Emphasis markers: `*`/`~~`/`__` anywhere; single `_` only when it is an
    # emphasis delimiter (word boundary), never intra-word (`user_defines`).
    t = re.sub(r"\*\*|\*|~~|_{2,}|(?<!\w)_|_(?!\w)", "", t)
    t = html_lib.unescape(t)
    return md_slugify(t, "-", False)


def derive_heading_ids(lines: list[str], kinds: list[str]) -> dict[int, str]:
    """{line index: id} for every ATX heading outside fences, in document
    order — exactly what the English build generates."""
    ids: dict[int, str] = {}
    used: set[str] = set()
    for i, (line, kind) in enumerate(zip(lines, kinds)):
        if kind != "heading":
            continue
        m = re.match(r"^\s*(#{1,6})\s*(.*?)\s*$", line)
        text = m.group(2) if m else ""
        explicit = re.search(r"\{(?:#\s*)?#?([A-Za-z0-9_-]+)\}", text)
        if explicit:
            id_ = explicit.group(1)
        else:
            id_ = unique_id(heading_text_to_id(text), used)
        ids[i] = id_
    return ids


# ---------------------------------------------------------------------------
# init
# ---------------------------------------------------------------------------

def cmd_init(args: argparse.Namespace) -> int:
    code = require_code(args.code)
    ensure_i18n_config()
    project = zensical_project()

    lang_dir = I18N / code
    lang_dir.mkdir(parents=True, exist_ok=True)

    # nav.toml — every nav title, unique, nav order; append missing only
    nav_path = lang_dir / "nav.toml"
    existing = load_toml(nav_path) if nav_path.exists() else {}
    added = 0
    for title in nav_titles(project):
        if title not in existing:
            existing[title] = title
            added += 1
    write_flat_toml(nav_path, list(existing.items()))

    # strings.toml — every template key with its English default; append missing
    strings_path = lang_dir / "strings.toml"
    existing_strings = load_toml(strings_path) if strings_path.exists() else {}
    strings_added = 0
    for key, default in template_strings().items():
        if key not in existing_strings:
            existing_strings[key] = default
            strings_added += 1
    write_flat_toml(strings_path, list(existing_strings.items()))

    print(f"{code}: nav.toml {len(existing)} titles (+{added}), "
          f"strings.toml {len(existing_strings)} keys (+{strings_added})")
    return 0


def template_strings() -> dict[str, str]:
    """key -> English default, parsed from the 1.4 pattern in overrides/**/*.html."""
    found: dict[str, str] = {}
    for path in sorted(OVERRIDES.rglob("*.html")):
        text = path.read_text()
        for m in STRING_RE.finditer(text):
            key = m.group(1)
            default = m.group(2) if m.group(2) is not None else m.group(3)
            found.setdefault(key, default)
    return found


# ---------------------------------------------------------------------------
# scaffold
# ---------------------------------------------------------------------------

def build_translation_memory(code: str) -> dict[str, Counter]:
    """stripped English prose line -> Counter of translations, from existing
    translated files of this language whose line count equals the English
    source's."""
    memory: dict[str, Counter] = {}
    lang_docs = translated_docs(code)
    if not lang_docs.exists():
        return memory
    for tr_path in sorted(lang_docs.rglob("*.md")):
        rel = tr_path.relative_to(lang_docs).as_posix()
        src = DOCS / rel
        if not src.exists():
            continue
        en_lines = src.read_text().split("\n")
        tr_lines = tr_path.read_text().split("\n")
        if len(en_lines) != len(tr_lines):
            continue
        en_kinds = classify_lines(en_lines)
        for en, tr, kind in zip(en_lines, tr_lines, en_kinds):
            if tr != en and is_prose_line(en, kind):
                memory.setdefault(en.strip(), Counter())[tr.strip()] += 1
    return memory


def cmd_scaffold(args: argparse.Namespace) -> int:
    code = require_code(args.code)
    ensure_i18n_config()
    failed = False
    for rel in args.paths:
        if not scaffold_one(code, rel, args.force):
            failed = True
    return 1 if failed else 0


def scaffold_one(code: str, rel: str, force: bool) -> bool:
    rel = rel.strip("/")
    src = DOCS / rel
    dst = translated_docs(code) / rel
    if not src.exists():
        print(f"error: no English source docs/{rel}", file=sys.stderr)
        return False
    if dst.exists() and not force:
        print(f"error: {dst} exists (use --force to overwrite)", file=sys.stderr)
        return False

    lines = src.read_text().split("\n")

    # 1. pin heading ids to the English build's
    kinds = classify_lines(lines)
    ids = derive_heading_ids(lines, kinds)
    for i, id_ in ids.items():
        lines[i] = lines[i].rstrip() + f" {{#{id_}}}"

    # 2. translation-memory prefill
    memory = build_translation_memory(code)
    lines, prose, prefilled = tm_prefill(lines, memory)

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text("\n".join(lines))

    # 3. record the English source hash
    record_source(code, rel, src)

    total = len(lines)
    remaining = prose - prefilled
    print(f"{rel}: {total} lines, {prose} prose, {prefilled} prefilled, "
          f"{remaining} remaining")
    return True


def tm_prefill(lines: list[str], memory: dict[str, Counter]):
    """Replace each prose line found in memory by leading whitespace + the
    most frequent translation. Returns (lines, prose_count, prefilled_count)."""
    kinds = classify_lines(lines)
    out: list[str] = []
    prose = 0
    prefilled = 0
    for line, kind in zip(lines, kinds):
        if is_prose_line(line, kind):
            prose += 1
            counter = memory.get(line.strip())
            if counter:
                indent = line[: len(line) - len(line.lstrip())]
                line = indent + counter.most_common(1)[0][0]
                prefilled += 1
        out.append(line)
    return out, prose, prefilled


def sources_path(code: str) -> Path:
    return I18N / code / "sources.json"


def load_sources(code: str) -> dict:
    path = sources_path(code)
    if path.exists():
        return json.loads(path.read_text())
    return {}


def record_source(code: str, rel: str, src: Path) -> None:
    sources = load_sources(code)
    sources[rel] = hashlib.sha256(src.read_bytes()).hexdigest()
    path = sources_path(code)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(sources, indent=2, sort_keys=True) + "\n")


# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------

def cmd_check(args: argparse.Namespace) -> int:
    code = require_code(args.code)
    if args.paths:
        rels = [p.strip("/") for p in args.paths]
    else:
        lang_docs = translated_docs(code)
        rels = sorted(p.relative_to(lang_docs).as_posix()
                      for p in lang_docs.rglob("*.md")) if lang_docs.exists() else []
    if not rels:
        print(f"{code}: nothing to check")
        return 0

    total_errors = 0
    total_warnings = 0
    for rel in rels:
        errors, warnings = check_file(code, rel)
        total_errors += len(errors)
        total_warnings += len(warnings)
        for line, level, msg in errors + warnings:
            print(f"{rel}:{line}: {level}: {msg}")
        print(f"{rel}: {len(errors)} errors, {len(warnings)} warnings")
    print(f"total: {total_errors} errors, {total_warnings} warnings")
    return 1 if total_errors else 0


def check_file(code: str, rel: str):
    """Returns (errors, warnings) as lists of (line, "error"|"warning", msg)."""
    src = DOCS / rel
    tr = translated_docs(code) / rel
    if not src.exists():
        return [(0, "error", "no English source docs/" + rel)], []
    if not tr.exists():
        return [(0, "error", "no translated file")], []

    en = src.read_text().split("\n")
    trl = tr.read_text().split("\n")
    errors: list[tuple[int, str, str]] = []
    warnings: list[tuple[int, str, str]] = []

    if len(en) != len(trl):
        errors.append((0, "error",
                       f"line count differs: en={len(en)}, translated={len(trl)}"))
        return errors, warnings

    en_kinds = classify_lines(en)
    tr_kinds = classify_lines(trl)
    heading_ids = derive_heading_ids(en, en_kinds)
    refdef_labels = {m.group(1).lower()
                     for m in (REFDEF_RE.match(l) for l in trl) if m}

    for i, (en_line, tr_line) in enumerate(zip(en, trl)):
        lineno = i + 1
        en_indent = len(en_line) - len(en_line.lstrip())
        tr_indent = len(tr_line) - len(tr_line.lstrip())
        if en_indent != tr_indent:
            errors.append((lineno, "error",
                           f"indentation differs: en={en_indent}, translated={tr_indent}"))
        en_kind, tr_kind = en_kinds[i], tr_kinds[i]
        if en_kind != tr_kind:
            errors.append((lineno, "error",
                           f"line kind differs: en={en_kind}, translated={tr_kind}"))
            continue
        kind = en_kind
        if kind == "code" and en_line != tr_line:
            # `#` comment lines inside code fences may be translated
            # (e.g. CLI snippets); other code content must stay byte-identical.
            if not (en_line.lstrip().startswith("#")
                    and tr_line.lstrip().startswith("#")):
                errors.append((lineno, "error", "code-fence content differs"))
        elif kind == "tab" and en_line != tr_line:
            errors.append((lineno, "error", "tab line differs"))
        elif kind == "refdef" and en_line != tr_line:
            errors.append((lineno, "error", "ref-definition line differs"))
        elif kind == "table" and en_line.count("|") != tr_line.count("|"):
            errors.append((lineno, "error",
                           f"table row pipe count differs: en={en_line.count('|')}, "
                           f"translated={tr_line.count('|')}"))
        elif kind == "heading":
            expected = heading_ids.get(i)
            found = {m.group(1) for m in
                     (re.search(r"\{(?:#\s*)?#?([A-Za-z0-9_-]+)\}", tr_line),)
                     if m}
            if expected is None or expected not in found:
                errors.append((lineno, "error",
                               f"heading {{#id}} missing or wrong: expected {expected}"))
        if (is_prose_line(en_line, kind) and en_line == tr_line
                and prose_word_count(en_line) >= 2):
            warnings.append((lineno, "warning", "untranslated"))
        elif untranslated_title(code, en_line, tr_line, kind):
            warnings.append((lineno, "warning", "untranslated title"))
        if (en_line != tr_line
                and kind not in ("fm", "code", "fence", "tab", "refdef")):
            func_hits = english_func_word_hits(code, tr_line)
            if func_hits:
                warnings.append((lineno, "warning",
                                 "english words: " + ", ".join(func_hits)))
        bad_chars = set(FOREIGN_CHAR_RE.findall(tr_line)) - set(
            FOREIGN_CHAR_RE.findall(en_line))
        if bad_chars:
            errors.append((lineno, "error",
                           "script contamination: "
                           + " ".join(sorted(bad_chars))))

    # front matter
    fm_errors, fm_warnings = check_frontmatter(en, trl)
    errors.extend(fm_errors)
    warnings.extend(fm_warnings)

    # link-target multiset
    en_targets = Counter(LINK_TARGET_RE.findall("\n".join(en)))
    tr_targets = Counter(LINK_TARGET_RE.findall("\n".join(trl)))
    if en_targets != tr_targets:
        missing = en_targets - tr_targets
        extra = tr_targets - en_targets
        detail = []
        if missing:
            detail.append("missing: " + ", ".join(sorted(missing.elements())[:5]))
        if extra:
            detail.append("extra: " + ", ".join(sorted(extra.elements())[:5]))
        errors.append((0, "error", "](...) targets differ (" + "; ".join(detail) + ")"))

    # shortcut refs with no matching ref definition
    # (skip fenced code blocks and inline code spans)
    in_fence = False
    for i, line in enumerate(trl):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        scan_line = re.sub(r"`[^`]*`", "", line)
        for m in SHORTCUT_REF_RE.finditer(scan_line):
            label = m.group(1)
            if label.startswith("^"):
                continue
            if label.lower() not in refdef_labels:
                warnings.append((i + 1, "warning",
                                 f"shortcut reference [{label}] has no ref definition"))
    return errors, warnings


def check_frontmatter(en: list[str], trl: list[str]):
    en_fm = parse_frontmatter(en)
    tr_fm = parse_frontmatter(trl)
    errors = []
    warnings = []
    if en_fm is None or tr_fm is None:
        if (en_fm is None) != (tr_fm is None):
            errors.append((1, "error", "front matter present in only one file"))
        return errors, warnings
    en_keys, tr_keys = set(en_fm), set(tr_fm)
    if en_keys != tr_keys:
        errors.append((1, "error",
                       f"front-matter keys differ: only-en={sorted(en_keys - tr_keys)}, "
                       f"only-tr={sorted(tr_keys - en_keys)}"))
    for key in sorted(en_keys & tr_keys):
        if key in ("title", "description"):
            if tr_fm[key].strip() and en_fm[key] == tr_fm[key]:
                warnings.append((1, "warning", f"untranslated front matter: {key}"))
            continue
        if en_fm[key] != tr_fm[key]:
            errors.append((1, "error",
                           f"front-matter value differs for {key!r} "
                           f"(en={en_fm[key]!r}, translated={tr_fm[key]!r})"))
    return errors, warnings


def parse_frontmatter(lines: list[str]) -> dict[str, str] | None:
    """Top-level `key: value` pairs of the leading YAML front matter."""
    if not lines or lines[0].strip() != "---":
        return None
    fm: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fm
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2)
    return None


# ---------------------------------------------------------------------------
# status / next
# ---------------------------------------------------------------------------

def cmd_status(args: argparse.Namespace) -> int:
    codes = [require_code(args.code)] if args.code else [c for c, _ in languages()]
    for code in codes:
        status_for(code, args.missing)
    return 0


def status_for(code: str, show_missing: bool) -> None:
    exclude = ensure_i18n_config()
    project = zensical_project()
    pages = translatable_pages(exclude, nav_md_paths(project))
    lang_docs = translated_docs(code)
    have = set()
    if lang_docs.exists():
        have = {p.relative_to(lang_docs).as_posix() for p in lang_docs.rglob("*.md")}
    missing = [p for p in pages if p not in have]

    sources = load_sources(code)
    stale = 0
    for rel, recorded in sources.items():
        src = DOCS / rel
        if src.exists() and hashlib.sha256(src.read_bytes()).hexdigest() != recorded:
            stale += 1

    print(f"{code}: {len(have)}/{len(pages)} translated, {stale} stale")
    if show_missing:
        for rel in missing:
            print(rel)


def cmd_next(args: argparse.Namespace) -> int:
    code = require_code(args.code)
    exclude = ensure_i18n_config()
    project = zensical_project()
    pages = translatable_pages(exclude, nav_md_paths(project))
    lang_docs = translated_docs(code)
    for rel in pages:
        if not (lang_docs / rel).exists():
            print(rel)
            return 0
    return 0


# ---------------------------------------------------------------------------
# build
# ---------------------------------------------------------------------------

def zensical_binary() -> str:
    sibling = Path(sys.executable).parent / "zensical"
    if sibling.exists():
        return str(sibling)
    found = shutil.which("zensical")
    if found:
        return found
    sys.exit("error: zensical not found (next to sys.executable or in PATH)")


def translate_nav(nav: list, navmap: dict[str, str]) -> list:
    out = []
    for item in nav:
        if isinstance(item, dict):
            new = {}
            for title, value in item.items():
                translated = navmap.get(title, title)
                if isinstance(value, list):
                    value = translate_nav(value, navmap)
                new[translated] = value
            out.append(new)
        elif isinstance(item, list):
            out.append(translate_nav(item, navmap))
        else:
            out.append(item)
    return out


def derive_config(code: str, alt_lang: str) -> dict:
    """The [project] table for one language build."""
    project = zensical_project()
    project["theme"]["language"] = alt_lang
    project["site_url"] = project["site_url"] + code + "/"
    project["docs_dir"] = "docs"
    project["site_dir"] = "site"
    project["theme"]["custom_dir"] = "overrides"
    project["nav"] = translate_nav(project["nav"], load_navmap(code))
    project["extra"]["strings"] = load_strings(code)
    project["plugins"].pop("redirects", None)
    return project


def load_navmap(code: str) -> dict[str, str]:
    path = I18N / code / "nav.toml"
    return load_toml(path) if path.exists() else {}


def load_strings(code: str) -> dict:
    path = I18N / code / "strings.toml"
    return load_toml(path) if path.exists() else {}


def write_derived_config(path: Path, project: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["[project]"]
    for key, value in project.items():
        lines.append(f"{json.dumps(key)} = {toml_inline(value)}")
    path.write_text("\n".join(lines) + "\n")
    # round-trip check: the written file must parse back to the same table
    assert load_toml(path)["project"] == project, f"serializer mismatch: {path}"


def cmd_build(args: argparse.Namespace) -> int:
    codes = [require_code(c) for c in args.codes] if args.codes else [c for c, _ in languages()]
    if not (SITE / "index.html").exists():
        print("warning: English site not in site/ — run the English build first",
              file=sys.stderr)
    env = os.environ.copy()
    env["PYTHONPATH"] = "overrides/hooks"
    zensical = zensical_binary()
    for code in codes:
        if not build_language(code, env, zensical):
            return 1
    return 0


def build_language(code: str, env: dict, zensical: str) -> bool:
    base = BUILD / code
    shutil.rmtree(base, ignore_errors=True)

    # copy the English tree, overlay translations
    shutil.copytree(DOCS, base / "docs")
    tr_docs = translated_docs(code)
    if tr_docs.exists():
        shutil.copytree(tr_docs, base / "docs", dirs_exist_ok=True)
    shutil.copytree(OVERRIDES, base / "overrides",
                    ignore=shutil.ignore_patterns("hooks", "__pycache__"))
    tr_over = I18N / code / "overrides"
    if tr_over.exists():
        shutil.copytree(tr_over, base / "overrides", dirs_exist_ok=True)

    # derive + write the config, then build
    alt_lang = dict((c, l) for c, l in languages())[code]
    config = base / "zensical.toml"
    write_derived_config(config, derive_config(code, alt_lang))

    print(f"{code}: building ...")
    proc = subprocess.run(
        [zensical, "build", "-f", str(config)],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    output = (proc.stdout + proc.stderr).strip()
    if proc.returncode != 0 or "No issues found" not in output:
        print(output, file=sys.stderr)
        print(f"error: {code}: zensical build failed", file=sys.stderr)
        return False

    # replace site/<code> with the fresh build
    dst = SITE / code
    if dst.exists():
        shutil.rmtree(dst)
    shutil.move(str(base / "site"), str(dst))
    print(f"{code}: site/{code} built")
    return True


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(prog="i18n.py", description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="create nav.toml/strings.toml for a language")
    p.add_argument("code")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("scaffold", help="copy English pages to a translation mirror")
    p.add_argument("code")
    p.add_argument("paths", nargs="+")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_scaffold)

    p = sub.add_parser("check", help="structural check of translated files")
    p.add_argument("code")
    p.add_argument("paths", nargs="*")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("status", help="translation progress")
    p.add_argument("code", nargs="?")
    p.add_argument("--missing", action="store_true")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("next", help="first untranslated page")
    p.add_argument("code")
    p.set_defaults(func=cmd_next)

    p = sub.add_parser("build", help="build translated site(s)")
    p.add_argument("codes", nargs="*")
    p.set_defaults(func=cmd_build)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
