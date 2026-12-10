# Contract: Site (build, deploy, theme, export)

Owner role: `site` (`.claude/agents/site.md`). Last re-measured: 2026-10-31.

## Purpose

Turn `docs/` into the static site at https://renaissancor.github.io and keep
the build deterministic: same sources, same output, on any machine with the
listed dependencies.

## What belongs here

- `mkdocs.yml`, everything except the `nav:` block (theme, extensions,
  plugins, i18n, hooks, extra assets).
- `requirements.txt` (site build) and `requirements-cv.txt` (CV PDF export).
- `hooks/typst_diagrams.py`: renders ```` ```typst ```` fences to inline SVG at
  build time, cached under `.cache/typst-diagrams/`.
- `scripts/build_cv_pdf.py`: renders the CV pages to `docs/cv.pdf` and
  `docs/cv-ko.pdf` with headless Chromium. On demand only; never part of the
  build.
- `scripts/check_site.py`: the enforced checks and measured targets.
- `docs/javascripts/nav-accordion.js`, `docs/stylesheets/typst.css`.
- `.gitignore`, `.github/workflows/`.

## What does not belong here

- Post text, post front matter, the `nav:` block: content contract.
- The CV text (`docs/index.md`, `docs/index.ko.md`): owner-only.
- Drafts, diagrams-in-progress, scratch: `~/code/understudy`.
- A `site/` directory in git: it is ignored and rebuilt.

## Rules

1. **Deploy is publishing** (`CLAUDE.md`, rule 1). `mkdocs gh-deploy` pushes
   to `gh-pages` on GitHub, so it runs only on the owner's explicit request in
   the current session, never as a side effect of "finishing" a task.
2. **Build before deploy, with the checks.** `scripts/check_site.py` must exit
   0 on the machine that deploys. The typst hook swallows failures into a
   visible error box so a missing `typst` binary ships a broken figure (this
   happened on 2026-10-31, deployed os-01 showed the error). The check catches
   it; the binary must be on `PATH`.
3. **Dependencies stay minimal.** `requirements.txt` holds only what the build
   needs; Playwright stays in `requirements-cv.txt`. Decision from commit
   d1d43b5a. The files themselves are the list.
4. **Stay below MkDocs 2.0.** Material for MkDocs warns that MkDocs 2.0
   removes the plugin system. `requirements.txt` carries no version pins, so
   the installed versions are whatever `pip` resolved (`.venv/bin/pip list`
   shows them). Do not upgrade across 2.0 without a logged decision; whether
   to pin is an open question below.
5. **i18n is suffix-based.** English is the default at `/`, Korean at `/ko/`
   from `*.ko.md`, with fallback to English. File names must not use a `.ko.`
   infix for anything that is not a translation (hence `cv-ko.pdf`, not
   `cv.ko.pdf`).
6. **The `nav:` block is the author's.** The site role may reformat it only
   when a build break requires it, and says so in the commit.
7. **Config comments point, they do not duplicate.** Taxonomy and tag rules
   live in `contracts/content.md`; `mkdocs.yml` links there.
8. **No CI deploy.** CI builds and checks; a human deploys.

## How to validate

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
# typst: put the release binary on PATH (e.g. ~/.local/bin). Use the version
# and download URL pinned in .github/workflows/check.yml, the single home for it.
.venv/bin/python scripts/check_site.py      # strict build to a temp dir + checks
.venv/bin/mkdocs serve                      # local preview at 127.0.0.1:8000
.venv/bin/mkdocs gh-deploy                  # ONLY on explicit instruction
```

CV PDF (optional, heavy):

```bash
python -m venv .venv-cv && .venv-cv/bin/pip install -r requirements-cv.txt
.venv-cv/bin/playwright install chromium
.venv-cv/bin/python scripts/build_cv_pdf.py   # -> docs/cv.pdf, docs/cv-ko.pdf
```

"Done" for a site change: `check_site.py` exits 0 locally, CI is green on the
branch, and the commit message says what changed in the rendered output.

## Current state (measured 2026-10-31)

| Measure | Value |
|---|---|
| Built pages | 95 `index.html` (47 English + 48 Korean incl. one Korean-only post) |
| Strict build time | about 1.5 s (WSL2, warm cache) |
| `gh-pages` tip | 2026-10-31 18:39 KST, "Deployed 6c4f2661" (a pre-rewrite SHA; page set equals `main`) |
| Deployed defect | os-01 shows the typst error box on the live site until the next deploy from a machine with typst |
| typst locally | present at `~/.local/bin/typst` (installed 2026-10-31), same version CI pins |
| typst fences in posts | 1 (os-01) |
| CI | `.github/workflows/check.yml`, build + check only, added 2026-10-31 |
| Hook size | 67 lines; export script 170 lines; check script 200 lines (`wc -l`) |

## Open questions

- Should the typst binary install be recorded in `~/dotfiles` manifests so a
  fresh WSL gets it? (Outside this repo.)
- Should `requirements.txt` pin versions (at least `mkdocs<2.0`)? Today it
  does not, so CI and a fresh venv may resolve differently from the local one.
- The local git branch `backup/local-pre-sync-2026-10-05` (pre-rewrite
  history, no merge base with `main`) still contains four files under
  `codes/` that the 2026-10-31 purge removed, plus the earlier
  `scripts/build_diagrams.py` typst pilot. Keep as a local reference or
  delete? Must never be pushed.
- `.claude/settings.local.json` allows `git push` broadly, while rule 1 says
  push is publishing. Narrow it, or rely on the rule?
- `scripts/build_cv_pdf.py` docstring and `requirements-cv.txt` say
  `cv.ko.pdf`; the code writes `cv-ko.pdf`. Docstring fix is in `TODO.md`.

## Decision log

- 2026-06-20 (commit 72b54e86): no `gh-deploy` without installing
  `requirements.txt` first; GitHub Actions deploy deferred.
- 2026-07-20 (commit d1d43b5a): Playwright kept out of `requirements.txt`;
  PDF export is manual; `cv-ko.pdf` naming to avoid the i18n suffix.
- 2026-09-04 (commit 57f352fa, a data-systems post commit whose diff adds
  the hook): typst rendering as a build hook with a content-hash cache,
  replacing the uncommitted `scripts/build_diagrams.py` pilot. The decision
  was never written down before this log.
- 2026-10-31: D6, install typst on WSL and enforce "no typst error in built
  HTML". D12, add `scripts/check_site.py` and a build-only GitHub Actions
  workflow. D9, `mkdocs.yml` is site-owned except the `nav:` block.
