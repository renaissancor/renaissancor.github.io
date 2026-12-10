# Documentation index

The single map of every document in this repository that is *about the
repository* (as opposed to the published posts under `docs/`). Each fact lives
in exactly one of these files; everything else links to it. If you find the
same fact stated in two places, the second one is a bug: fix it by linking.

`meta/` is a sibling of `docs/` on purpose. `docs/` is the MkDocs `docs_dir`,
so anything placed there is published. Nothing in `meta/` is ever built.

## Repository documents

| File | Answers | Who reads it | When |
|---|---|---|---|
| [`CLAUDE.md`](../CLAUDE.md) | What this repo is, the rules every agent must follow, where to look next | Every agent, every session | First thing, every run |
| [`AGENTS.md`](../AGENTS.md) | Pointer to `CLAUDE.md` for tools that read `AGENTS.md` (Codex) | Non-Claude agents | First thing |
| [`meta/README.md`](README.md) (this file) | Which document holds which fact | Any agent looking for a rule or a number | When `CLAUDE.md` does not answer the question |
| [`meta/ARCHITECTURE.md`](ARCHITECTURE.md) | The three areas, who owns each, what each reads and writes, the handoffs between them, what is enforced vs what is only a target | Any agent before editing; the auditor when checking ownership | Before the first edit of a session |
| [`meta/contracts/site.md`](contracts/site.md) | Build, deploy, theme, hooks, CV PDF export: what belongs, rules, validation, current state | The **site** role; the author when a build fails | Before touching `mkdocs.yml`, `hooks/`, `scripts/`, requirements, theme assets |
| [`meta/contracts/content.md`](contracts/content.md) | Posts: taxonomy (folder = layer, tag = concern), the field-to-folder table, naming, front matter, language, what "done" means for a post | The **author** role; the auditor when checking a post | Before writing or editing any file under `docs/` |
| [`meta/contracts/audit.md`](contracts/audit.md) | What the auditor checks, how, and the report format | The **auditor** role; whoever spawns one | Before and after any audit |
| [`meta/TODO.md`](TODO.md) | Known defects and deferred decisions, with severity and the approval each one needs | The owner when choosing the next task; any agent before "fixing" something it noticed | Before starting work that was not explicitly assigned |
| [`.claude/agents/site.md`](../.claude/agents/site.md) | The site role: may read/write, contract to read first, return format | The agent running as site | On spawn |
| [`.claude/agents/author.md`](../.claude/agents/author.md) | The author role | The agent running as author | On spawn |
| [`.claude/agents/auditor.md`](../.claude/agents/auditor.md) | The auditor role | The agent running as auditor | On spawn |

## Facts that live in code or config, not in prose

| Fact | Single home |
|---|---|
| Site name, theme, extensions, plugins, i18n layout | `mkdocs.yml` (top half) |
| Navigation order and which posts are published | `mkdocs.yml`, the `nav:` block |
| Build dependencies | `requirements.txt` |
| CV PDF export dependencies | `requirements-cv.txt` |
| How a ```` ```typst ```` fence becomes SVG, and what happens when it fails | `hooks/typst_diagrams.py` docstring |
| How the CV PDFs are produced | `scripts/build_cv_pdf.py` docstring |
| Which rules are enforced and which are measured targets | `scripts/check_site.py` (the code is the definition; the contracts describe it) |
| What is ignored by git, and why the CV PDFs are committed anyway | `.gitignore` |
| CI: what runs on push | `.github/workflows/check.yml` |

## Documents outside this repository

These are referenced, never copied. If they disagree with a contract here, the
contract here wins for anything about this site; log the disagreement in the
contract's open questions.

| Document | Holds | Note |
|---|---|---|
| `~/AGENTS.md` | Home-directory terrain map, safety boundaries (private data, AssortRock material, no pushes without approval) | Applies on top of `CLAUDE.md` |
| `~/code/understudy/README.md` | The capture side: where drafts live, the admission and public tests a note must pass before it graduates to a post | The field-to-folder table moved from there into `contracts/content.md` on 2026-10-31; understudy's copy is to be replaced by a link (see `TODO.md`) |
| Claude Code memory for this project | Session-to-session notes | Not authoritative; anything that matters is in a contract |

## Published documents (`docs/`)

Posts are content, not repository documentation, and are mapped by the `nav:`
block in `mkdocs.yml`, not here. Two published pages are special:

- `docs/index.md` and `docs/index.ko.md` are the CV. Owner-only; see the
  content contract.
- `docs/Setup/*.md` are machine-setup guides written as blog posts. They are
  posts (author-owned) even though they describe tooling.
