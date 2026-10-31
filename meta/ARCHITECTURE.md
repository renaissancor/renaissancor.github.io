# Architecture: areas, owners, handoffs

This repository is a MkDocs Material site published to GitHub Pages. It is
small (one `mkdocs.yml`, one 68-line hook, one export script, 46 posts) and
tightly coupled, so it has exactly three areas. Do not add a fourth without a
decision logged in a contract.

```
~/code/understudy (drafts, external)
        │  a note passes the admission + public tests (understudy README)
        ▼
  [author]  writes docs/<Topic>/<post>.md, adds one nav line
        │  returns: files changed, claims to verify, check_site output
        ▼
  [auditor] reads only; checks claims against sources, re-measures numbers
        │  returns: findings table (file:line, claim, verdict, severity)
        ▼
  [author]  fixes findings
        │
        ▼
  [site]    runs scripts/check_site.py; deploys with `mkdocs gh-deploy`
              ONLY when the owner says so (deploy = publish)
```

Handoffs are one-way. The auditor never edits. The site role never edits a
post. The author never deploys.

## Areas

| Area | Owner role | Reads | Writes | Contract | Enforcement today |
|---|---|---|---|---|---|
| **Site** (build, deploy, theme, export) | `site` (`.claude/agents/site.md`) | everything | `mkdocs.yml` except the `nav:` block; `requirements.txt`, `requirements-cv.txt`; `hooks/`; `scripts/`; `docs/javascripts/`, `docs/stylesheets/`; `.gitignore`; `.github/`; `meta/contracts/site.md` | [`contracts/site.md`](contracts/site.md) | `scripts/check_site.py` enforced checks; CI runs it on push |
| **Content** (posts) | `author` (`.claude/agents/author.md`) | everything | `docs/<Topic>/*.md` (not `docs/index*.md`); the `nav:` block of `mkdocs.yml`; `meta/contracts/content.md` | [`contracts/content.md`](contracts/content.md) | nav inclusion, link resolution, no BOM: enforced. Title, tags: **targets** (measured, not fatal) |
| **Audit** (verification) | `auditor` (`.claude/agents/auditor.md`) | everything | nothing in the tree; its report goes back to the caller. May append to `meta/contracts/audit.md` decision log only when asked | [`contracts/audit.md`](contracts/audit.md) | none mechanical; the auditor is the enforcement for facts |

Shared file, split by block: `mkdocs.yml` is site-owned, but the author may
add, remove or reorder lines inside the `nav:` block and nothing else.
Decision D9, 2026-10-31.

Owner-only files (no agent role writes them without an explicit instruction
naming the file): `docs/index.md`, `docs/index.ko.md`, `docs/cv.pdf`,
`docs/cv-ko.pdf`, `meta/TODO.md` decisions column, `.claude/settings.local.json`.

## Targets vs enforced

A **target** is a rule the contract states but the repository does not yet
satisfy. `scripts/check_site.py` prints targets as measured numbers and never
fails on them. An agent must not assume a target is checked; it must not
"fix" a target across the tree without an assignment (that is content work,
listed in `meta/TODO.md`).

| Rule | Status | Where measured |
|---|---|---|
| `mkdocs build --strict` passes | enforced | `check_site.py` |
| Every nav entry has a file; every English post is in the nav | enforced | `check_site.py` |
| Internal links resolve | enforced | `check_site.py` |
| No tracked file is gitignored | enforced | `check_site.py` |
| No typst error box in built HTML (needs the `typst` binary) | enforced | `check_site.py`; CI installs typst |
| No UTF-8 BOM in posts | enforced (posts only; `docs/index.md` still has one, see TODO) | `check_site.py` |
| Every post has `title:` front matter | **target** (29/46 as of 2026-10-31) | `check_site.py` |
| Every post has at least one tag | **target** (8/46) | `check_site.py` |
| Every post has an English default file | **target** (45/46; os-05 is Korean-only) | `check_site.py` |
| Claims in a post are verified against a source | **target**, by auditor only | `contracts/audit.md` |
| Deployed site equals `main` | not checked; deploy is manual | see `contracts/site.md` |

## What is deliberately not here

- No CI deploy. Deploy is a human action because it publishes.
- No content linter beyond the checks above. Post quality is the auditor's job.
- No per-topic author roles. One author role; one file, one owner per task.
