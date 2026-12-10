# Contract: Content (posts)

Owner role: `author` (`.claude/agents/author.md`). Last re-measured: 2026-10-31.

## Purpose

Self-review reference material the owner re-reads when they forget something:
mechanisms explained in their own words, misconceptions they actually held and
corrected, numbers they measured, working vocabulary. Public, so it must also
pass the public test. The owner is the primary reader; the public is second.

## What belongs here

- `docs/<Topic>/<post>.md` and their `.ko.md` translations.
- The `nav:` block of `mkdocs.yml` (one line per published post).
- `docs/Setup/*.md`: machine-setup guides, published as posts.
- `docs/tags.md`: the tag index page (content, not config).
- Post-local assets referenced by a post (none today beyond shields.io
  badges on the CV).

## What does not belong here

- Drafts and capture notes: `~/code/understudy`. Posts enter this repo only by
  graduating (understudy README, "Graduation"). Never re-add an "Archive"
  section (commit c5790aa0, 2026-08-28).
- Coursework, assignment solutions, lecture material, anything with a student
  ID, teammate name, school or company infrastructure (unpublished
  2026-10-14, commits ea3c7ff8 and aeae7b3d).
- AssortRock lecture material (`AR*` notes, course code). IP-sensitive.
  Topics may be covered; text and code must be written fresh.
- The CV (`docs/index.md`, `docs/index.ko.md`): owner-only.
- Code files that no post references. The eight `.cpp` files under
  `docs/Windows_System_Programming/src/` are orphans (see `TODO.md`).

## Rules

### Taxonomy: folder = layer, tag = concern

The folder is the layer whose mechanism the post explains. Tags are concerns
that cut across layers. Two discipline rules (commits a6911d10, c85f8f8e):

- **theory vs platform**: OS theory goes to `Operating_Systems`; platform
  mechanics (Win32 API, IOCP) go to `Windows_System_Programming`. The same
  topic may exist in both, split by that line, never merged.
- **translate vs execute**: how code becomes machine code (disassembly,
  calling conventions, linking, GPU kernel DSLs) goes to `Compilers`; how
  hardware runs it goes to `Architecture`.
- **mechanism vs concern**: one node's storage is `Data_Systems`; agreement
  across nodes is `Distributed`. Scale, measurement, LLM serving are tags.

### Field-to-folder table (moved here from understudy README, D10, 2026-10-31)

understudy fields and site folders do not share names. A graduation goes
through this table. Site URLs stay as they are; when they disagree, change
this table, not the site.

| understudy field | Site folder (`docs/…`) |
|---|---|
| `data-systems` | `Data_Systems` |
| `distributed` | `Distributed` |
| `os` | `Operating_Systems`; platform mechanics to `Windows_System_Programming` |
| `concurrency-io` | `Operating_Systems` (readiness vs completion); IOCP to `Windows_System_Programming` |
| `networking` | `Computer_Network` |
| `compilers` | `Compilers` |
| `algorithms` | `Algorithm`, `Data_Structure` |
| `ml-systems` | `Architecture` (roofline, GPU memory, serving); GPU kernel DSLs to `Compilers` |
| `ml` | `Machine_Learning` |
| `graphics` | none yet |
| (any field, vocabulary only) | `Glossary` |

Site-only folders with no field: `Cpp`, `Setup`.

### Naming

- New posts: `<prefix>-NN-<slug>.md`, lowercase, hyphens. Prefixes in use
  today: `os`, `win`, `cpp`, `ds`, `asm`, `arch`, `db`, `dist`, `ml`;
  glossaries `gl-<topic>.md`. Reserved for the planned series: `nw`, `algo`.
  Numbers are stable; a gap is fine (os-02 was unpublished and the number is
  not reused).
- Not following the scheme, and grandfathered until renamed by assignment:
  the 9 legacy network files (`NW0503.md` … `Wireshark.md`),
  `Parametric_Search.md`, two unnumbered slugs
  (`nw-tcp-loss-signals-and-round-trips.md`, `gpu-kernel-dsl-triton.md`),
  and the 5 Setup guides (`<Name>_setup.md`). 17 files in all. URL breakage
  on rename is acceptable for this personal wiki (commit 2ce07434).
- Korean translation: same name with `.ko.md`. A Korean-only post has no
  English default and is a **target violation** (os-05 today).

### Front matter

```yaml
---
title: "Human-readable title"      # required (target; see current state)
tags: [concern, ...]               # at least one (target; see current state)
---
```

Tag vocabulary. Decision D7 (2026-10-31): the Tags page stays; every post is
to carry tags. The vocabulary below is **PROPOSED**, not yet applied:

| Tag | Meaning |
|---|---|
| `fundamentals` | Basics post exempt from the admission test; must end with three recall questions (understudy README exception, 2026-10-26) |
| `glossary` | A vocabulary page |
| `llm-serving` | Touches inference serving |
| `measurement` | Contains numbers the owner measured |
| `scale` | About behaviour under load or growth |
| `security`, `infrastructure`, `hardware`, `networking`, `operating-systems`, `machine-learning`, `data-structures` | Topic tags already in use on 8 posts. PROPOSED: keep only where the folder does not already say it |
| `trees`, `traversal`, `bst` | Fine-grained tags on ds-03. PROPOSED: drop |

### Language

English is the default and the only language of 45 of 46 posts. Korean goes
in `.ko.md` next to the English file. Commit messages and repository
documents are English. Discussion with the owner may be Korean.

### Voice and structure

Two voices coexist and both are accepted: textbook (os-03, asm-02, asm-04,
cpp-06, ds-03, win-04, win-08, legacy network posts) and self-test correction
with `**Open:**` markers (all Architecture and Data_Systems posts, dist-01,
os-04, nw-tcp, gpu-kernel-dsl-triton, and the GIL tail of os-01). A post ends
with the questions it leaves open, not with a summary. A `fundamentals` post
ends with three recall questions; a "Key questions" block at the top with
answers later (ml-02) does not satisfy that rule as written (open question
below).

Source footers: posts derived from 윤성우, 《윈도우즈 시스템 프로그래밍》 carry
the footer that names it. The footer must be true of the post (os-03's was
not; since 2026-12-10, owner decision, it reads `*Study notes.*`).

### Public test (hard rule, from understudy README)

No internal hostnames, project names, schemas, data, secret values, student
IDs, teammate names, company infrastructure. Work context is genericized.
CV: no internal system names, rounded figures only (commit d1d43b5a).

## How to validate

1. `scripts/check_site.py` exits 0 (all enforced checks, listed in
   `meta/ARCHITECTURE.md`) and the target lines for the post you touched are
   satisfied (title, tags).
2. Every factual claim either cites a source the author opened in this
   session, or is marked `**Open:**`. The auditor re-checks; the author does
   not audit their own post.
3. A `fundamentals` post ends with three recall questions.
4. The nav line is added in the section the taxonomy says, in series order.
5. Commit: `docs(<section>): <subject>` with the corrections listed in the
   body. The commit does not deploy.

"Done" for a post: 1 to 5 above, plus the auditor's findings are fixed or
logged as open questions in the post.

## Current state (measured 2026-10-31 by `scripts/check_site.py`)

| Measure | Value |
|---|---|
| Posts (incl. 5 Setup guides) | 46 |
| With `title:` | 29 (missing: 9 legacy network, Parametric_Search, db-01, db-02, 5 Setup) |
| With tags | 8; 13 distinct tags |
| Korean-only | 1 (os-05) |
| Files outside the `<prefix>-NN-<slug>` scheme | 17 (9 network + Parametric_Search + 2 unnumbered slugs + 5 Setup) |
| Posts ending with recall questions | 1 (ml-01). ml-02 is tagged `fundamentals` but opens with "Key questions" and ends with "Gotchas" |
| Posts with a "where this shows up in systems" section | 1 (gpu-kernel-dsl-triton) |
| Posts with a sources section | 0 |
| typst figures | 1 (os-01) |
| Words, smallest to largest post | 217 (Wireshark) to 2094 (arch-01) |

## Open questions

- Tag vocabulary above is PROPOSED. Who assigns tags to the untagged posts,
  and does a topic tag that repeats the folder name add anything?
- os-05 (Korean-only, not in nav, promises seven posts that do not exist):
  translate, move back to understudy, or keep as a reachable-by-URL draft?
  Decision D4 deferred it to `TODO.md`.
- Network legacy posts: NW0503 + NW0504 overlap (both introduce layers and
  packets); NWTCP and TCPIP both explain Nagle and the Winsock call sequence;
  TIME_WAIT is explained in four posts. Merge, cross-link, or leave as the
  republished originals? PROPOSED: merge NW0503+NW0504, cross-link the rest.
- win-04 is named `-and-iocp` but IOCP moved to win-08; win-08 promises
  io_uring and RIO posts. Rename and trim, or wait for the series?
  Note (2026-12-10): the promise sentences were trimmed per `TODO.md` #3
  in bb0d2e97; rename vs. wait-for-the-series is still open.
- Should the understudy "admission test" (findable in official docs in 30 s
  means it stays a note) apply to glossary pages? Today it does not; the
  owner rated vocabulary as high value (2026-10-14).
- Does a "Key questions" block at the top plus an "Answers" section (ml-02)
  satisfy the `fundamentals` rule "ends with three recall questions", or must
  the questions be at the end? Until decided, ml-02 is a target violation.

## Decision log

- 2026-06-20 (a6911d10, c85f8f8e): flat taxonomy with the theory/platform and
  translate/execute rules; x86 disassembly filed under Compilers.
- 2026-08-28 (c5790aa0, 91c7a8e3): site is publish-only; Archive removed for
  good; new pages carry only claims that fail the 30-second test.
- 2026-10-14: ECE482, C2PA and most pre-AI posts unpublished; six kept
  (os-03, cpp-06, ds-03, Parametric_Search, asm-02, asm-04); the glossary,
  data-structure, algorithm and network series to be rebuilt in that order.
- 2026-10-26 (fe267d6e, 31b489d1): the 11 network posts restored at their
  original paths; tags enabled, folders are layers, concerns are tags;
  `fundamentals` posts exempt from the admission test and end with three
  recall questions.
- 2026-10-31 (2190e9d3): five glossary pages published; NWVoca absorbed.
- 2026-10-31: D7, tags stay and every post is to carry them (vocabulary
  PROPOSED above). D9, the author owns the `nav:` block. D10, the
  field-to-folder table lives here; understudy links to it. D4, os-05 is a
  TODO, not decided.
