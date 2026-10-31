#!/usr/bin/env python3
"""Site checks for renaissancor.github.io.

Two kinds of check:

* ENFORCED: must pass. A failure exits non-zero. These are the rules the
  contracts in meta/contracts/ mark as enforced.
* TARGET: measured and printed, never fatal. These are rules the contracts
  mark as targets that are not yet true. The numbers printed here are the
  "current state" figures the contracts cite; re-run this to refresh them.

Usage:
    .venv/bin/python scripts/check_site.py            # build + all checks
    .venv/bin/python scripts/check_site.py --no-build # skip the build and the
                                                      # built-HTML checks

The build goes to a temporary directory, never to site/.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MKDOCS_YML = ROOT / "mkdocs.yml"

# Pages that are not posts: no front-matter/tag rules apply to them.
NON_POSTS = {"index.md", "index.ko.md", "tags.md"}

errors: list[str] = []
targets: list[str] = []


def enforced(ok: bool, msg: str) -> None:
    if not ok:
        errors.append(msg)


def target(msg: str) -> None:
    targets.append(msg)


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def nav_paths(nav) -> set[str]:
    """Flatten the mkdocs nav into the set of referenced doc paths."""
    out: set[str] = set()
    if isinstance(nav, str):
        out.add(nav)
    elif isinstance(nav, list):
        for item in nav:
            out |= nav_paths(item)
    elif isinstance(nav, dict):
        for v in nav.values():
            out |= nav_paths(v)
    return out


def front_matter(text: str) -> dict | None:
    text = text.lstrip("﻿")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def posts() -> list[Path]:
    return sorted(
        p for p in DOCS.rglob("*.md") if p.relative_to(DOCS).as_posix() not in NON_POSTS
    )


# ---------------------------------------------------------------------------
# source checks
# ---------------------------------------------------------------------------
def check_sources() -> None:
    cfg = yaml.safe_load(MKDOCS_YML.read_text(encoding="utf-8"))
    in_nav = nav_paths(cfg.get("nav", []))

    all_posts = posts()
    no_title: list[str] = []
    no_tags: list[str] = []
    not_in_nav: list[str] = []
    ko_orphans: list[str] = []
    bom: list[str] = []

    for p in all_posts:
        rel = p.relative_to(DOCS).as_posix()
        raw = p.read_text(encoding="utf-8")
        if raw.startswith("﻿"):
            bom.append(rel)
        fm = front_matter(raw)
        if not fm or "title" not in fm:
            no_title.append(rel)
        if not fm or not fm.get("tags"):
            no_tags.append(rel)
        if rel.endswith(".ko.md"):
            if not p.with_name(p.name[: -len(".ko.md")] + ".md").exists():
                ko_orphans.append(rel)
        elif rel not in in_nav:
            not_in_nav.append(rel)

    # ENFORCED: every nav entry points at a file that exists.
    for entry in sorted(in_nav):
        enforced((DOCS / entry).exists(), f"nav entry has no file: {entry}")

    # ENFORCED: every English post is in the nav (pages must be reachable).
    for rel in not_in_nav:
        enforced(False, f"post not in nav: {rel}")

    # ENFORCED: internal links resolve.
    link_re = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
    for p in DOCS.rglob("*.md"):
        for m in link_re.finditer(p.read_text(encoding="utf-8")):
            href = m.group(1)
            if re.match(r"^[a-z]+:", href):
                continue
            enforced(
                (p.parent / href).exists(),
                f"broken link in {p.relative_to(DOCS).as_posix()}: {href}",
            )

    # ENFORCED: no tracked file is matched by .gitignore.
    tracked_ignored = subprocess.run(
        ["git", "ls-files", "-i", "-c", "--exclude-standard"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    for f in tracked_ignored:
        enforced(False, f"tracked file is gitignored: {f}")

    # ENFORCED: no UTF-8 BOM in post sources (breaks naive front-matter parsing).
    for rel in bom:
        enforced(False, f"UTF-8 BOM at start of {rel}")

    # TARGETS (measured, not fatal).
    n = len(all_posts)
    target(f"posts: {n}")
    target(f"posts without a title in front matter: {len(no_title)}/{n}"
           + (": " + ", ".join(no_title) if no_title else ""))
    target(f"posts without tags: {len(no_tags)}/{n}")
    target(f"Korean-only posts (no English default file): {len(ko_orphans)}/{n}"
           + (": " + ", ".join(ko_orphans) if ko_orphans else ""))


# ---------------------------------------------------------------------------
# build checks
# ---------------------------------------------------------------------------
def check_build() -> None:
    with tempfile.TemporaryDirectory(prefix="site-check-") as tmp:
        proc = subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict", "--quiet", "-d", tmp],
            cwd=ROOT, capture_output=True, text=True,
        )
        if proc.returncode != 0:
            enforced(False, "mkdocs build --strict failed:\n" + proc.stderr.strip()[-2000:])
            return
        built = list(Path(tmp).rglob("index.html"))
        target(f"built pages (en + ko): {len(built)}")
        # ENFORCED: no diagram error box shipped (hooks/typst_diagrams.py
        # renders failures inline instead of aborting the build).
        for page in built:
            if "typst-error" in page.read_text(encoding="utf-8", errors="replace"):
                enforced(False, f"typst diagram error rendered in {page.relative_to(tmp)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--no-build", action="store_true", help="skip mkdocs build and HTML checks")
    args = ap.parse_args()

    check_sources()
    if not args.no_build:
        check_build()

    print("TARGETS (measured, not fatal):")
    for t in targets:
        print("  -", t)
    if errors:
        print(f"\nFAILED: {len(errors)} enforced check(s)")
        for e in errors:
            print("  x", e)
        return 1
    print("\nOK: all enforced checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
