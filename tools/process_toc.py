#!/usr/bin/env python3
# Copyright (c) 2026 UncleJS. Licensed under CC BY-NC-SA 4.0.
"""
Refresh Tables of Contents and 'Back to TOC' links, and check links, in every
Markdown file of the repo.

Fix mode (default) — IDEMPOTENT, safe to run any number of times:
  1. Rebuilds the body of each '## Table of Contents' block from the file's own
     ## and ### headings, using GitHub's anchor rules (no hyphen collapsing,
     duplicate headings get -1, -2, ...). Headings inside fenced code blocks are
     ignored. The H1 title, the '## Subtitle' line right under it, and the TOC
     heading itself are not listed.
  2. Makes sure every ## section listed in the TOC ends with exactly one
     '[↑ Back to TOC](#table-of-contents)' line.
  Files without a '## Table of Contents' heading are left alone.

Check mode (--check): changes nothing. Reports, and exits non-zero on:
  - relative links to files that do not exist
  - #anchors (local or in another .md file) that do not match a heading
  - TOC blocks or back-links that fix mode would change

Usage:
    python3 tools/process_toc.py            # fix every .md file in the repo
    python3 tools/process_toc.py --check    # verify only
    python3 tools/process_toc.py guide/nft  # fix one folder (or one file)
"""

import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)

BACK_LINK = "[↑ Back to TOC](#table-of-contents)"
TOC_HEADING = "## Table of Contents"
SKIP_DIRS = {".git", "node_modules", ".venv", "venv"}
# Files whose format is fixed by convention: never rewritten.
SKIP_FILES = {"CLAUDE.md", "MEMORY.md", "CHANGELOG.md"}

FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
LINK_RE = re.compile(r"(?<!!)\[(?:[^\]\[]|\[[^\]]*\])*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


# ---------------------------------------------------------------- anchors

def heading_plain_text(text):
    """Strip inline Markdown the way GitHub renders heading text."""
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)      # images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)       # links
    text = re.sub(r"<[^>]+>", "", text)                       # html tags
    text = text.replace("`", "")
    text = re.sub(r"(\*\*|__)(.+?)\1", r"\2", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", text)
    return text


def github_slug(text):
    """GitHub anchor slug: lowercase, drop punctuation, spaces -> '-'.

    Hyphens are NOT collapsed: 'A — B & C' -> 'a--b--c'.
    """
    slug = heading_plain_text(text).strip().lower()
    slug = re.sub(r"[^\w\- ]", "", slug)
    slug = slug.replace(" ", "-")
    return slug


def parse_headings(lines):
    """Return [(line_index, level, text, anchor)] outside code fences."""
    out, seen, in_fence = [], {}, False
    for i, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if not m:
            continue
        level, text = len(m.group(1)), m.group(2).strip()
        base = github_slug(text)
        n = seen.get(base, 0)
        anchor = base if n == 0 else f"{base}-{n}"
        seen[base] = n + 1
        out.append((i, level, text, anchor))
    return out


# ---------------------------------------------------------------- TOC fix

def listed_headings(headings):
    """Headings that belong in the TOC (## and ###, minus title/subtitle/TOC)."""
    result = []
    for idx, (i, level, text, anchor) in enumerate(headings):
        if level == 1 or level > 3:
            continue
        if text == "Table of Contents":
            continue
        # A '## Subtitle' directly after the H1 title is not a section.
        if level == 2 and idx > 0 and headings[idx - 1][1] == 1 and headings[idx - 1][0] == i - 1:
            continue
        result.append((i, level, text, anchor))
    return result


def fix_text(content):
    lines = content.split("\n")
    headings = parse_headings(lines)
    toc_idx = next((h[0] for h in headings if h[2] == "Table of Contents" and h[1] == 2), None)
    if toc_idx is None:
        return content

    listed = listed_headings(headings)
    sections = [h for h in listed if h[0] > toc_idx]

    # --- 1. rebuild TOC body: from after the heading up to the first '---'
    # or next heading.
    end = toc_idx + 1
    while end < len(lines) and lines[end].strip() != "---" and not HEADING_RE.match(lines[end]):
        end += 1
    body = [""]
    for _, level, text, anchor in sections:
        body.append(f"{'  ' * (level - 2)}- [{heading_plain_text(text)}](#{anchor})")
    body.append("")
    lines = lines[: toc_idx + 1] + body + lines[end:]

    # --- 2. back-links: add one to every listed ## section that has none.
    # Existing back-links are kept where they are. A missing one goes right
    # before the next heading (after any '---' rule), or, in the last section,
    # before the closing navigation/footer block.
    headings = parse_headings(lines)
    listed = listed_headings(headings)
    h2_starts = [h[0] for h in listed if h[1] == 2 and h[0] > toc_idx]
    all_h2 = [h[0] for h in headings if h[1] <= 2 and h[0] > toc_idx]
    tail_re = re.compile(r"^(> \*\*(Previous|Next):\*\*|\*(Previous|Next):|<!-- copyright -->)")
    inserts = []
    for start in h2_starts:
        nxt = next((j for j in all_h2 if j > start), None)
        stop = nxt if nxt is not None else len(lines)
        if any(lines[j].strip() == BACK_LINK for j in range(start + 1, stop)):
            continue
        if nxt is None:
            # last section: before the nav/footer block and its '---' rules
            k = next((j for j in range(start + 1, len(lines)) if tail_re.match(lines[j])), len(lines))
            while k - 1 > start and lines[k - 1].strip() in ("", "---"):
                k -= 1
            inserts.append((k, ["", BACK_LINK, ""]))
        else:
            k = nxt
            while k - 1 > start and lines[k - 1].strip() == "":
                k -= 1
            inserts.append((k, ["", BACK_LINK, ""]))
    for k, block in sorted(inserts, reverse=True):
        lines[k:k] = block
    text = "\n".join(lines)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text


# ---------------------------------------------------------------- link check

def anchors_of(path, cache={}):
    if path not in cache:
        with open(path, encoding="utf-8") as f:
            cache[path] = {h[3] for h in parse_headings(f.read().split("\n"))}
    return cache[path]


def check_links(path):
    errors = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    in_fence = False
    for n, line in enumerate(lines, 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in LINK_RE.findall(re.sub(r"`[^`]*`", "", line)):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue  # http:, https:, mailto:
            file_part, _, anchor = target.partition("#")
            dest = path if not file_part else os.path.normpath(
                os.path.join(os.path.dirname(path), file_part))
            if not os.path.exists(dest):
                errors.append(f"{rel(path)}:{n}: missing file {target}")
                continue
            if anchor and dest.endswith(".md") and anchor not in anchors_of(dest):
                errors.append(f"{rel(path)}:{n}: missing anchor {target}")
    return errors


# ---------------------------------------------------------------- driver

def rel(p):
    return os.path.relpath(p, REPO_ROOT)


def md_files(target):
    if os.path.isfile(target):
        yield target
        return
    for root, dirs, files in os.walk(target):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(".md") and name not in SKIP_FILES:
                yield os.path.join(root, name)


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    check = "--check" in argv
    args = [a for a in argv if a != "--check"]
    target = os.path.abspath(args[0]) if args else REPO_ROOT

    problems, changed = [], 0
    for path in md_files(target):
        with open(path, encoding="utf-8") as f:
            original = f.read()
        fixed = fix_text(original)
        if fixed != original:
            if check:
                problems.append(f"{rel(path)}: TOC/back-links out of date")
            else:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(fixed)
                changed += 1
                print(f"  updated {rel(path)}")
        if check:
            problems += check_links(path)

    if check:
        for p in problems:
            print(p)
        print(f"{len(problems)} problem(s)")
        return 1 if problems else 0
    print(f"Done: {changed} file(s) updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
