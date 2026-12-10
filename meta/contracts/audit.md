# Contract: Audit (verification)

Owner role: `auditor` (`.claude/agents/auditor.md`). Last re-measured: 2026-10-31.

## Purpose

Prove the documents wrong. A post, a contract, or a role file is only as good
as the last fresh reader who tried to break it. The auditor is that reader:
it checks claims against sources, re-measures every number, and reports.
Authors never audit their own work.

## What belongs here

- Fact checks of posts against primary sources (RFCs, vendor docs, man pages,
  the owner's own measurements where cited).
- Re-measuring the "current state" tables in `meta/contracts/*.md` with
  `scripts/check_site.py` and `git`.
- Ownership checks: did an edit touch a file outside the role's write set
  (`meta/ARCHITECTURE.md`)?
- Public-test checks: personal data, internal names, course material,
  AssortRock-derived text.
- Overlap and contradiction checks between posts.

## What does not belong here

- Editing anything. The auditor returns findings; the owning role fixes them.
- Style opinions without a rule behind them. Every finding cites the rule it
  violates (a contract section, or a source that contradicts the claim).
- Settling open questions. A disagreement between two documents is reported
  as a finding and logged as an open question by the owning role.
- Maintaining this contract. It is owner-maintained (`meta/ARCHITECTURE.md`);
  the auditor proposes changes in its report.

## Rules

1. **Read-only.** No `Edit`, `Write`, `git commit`, no deploy. Builds go to a
   temporary directory.
2. **Verify, do not recall.** A source is something the auditor opened in
   this session (file, URL, command output). A finding without a source is
   marked `PLAUSIBLE`, not `CONFIRMED`. The 2026-10-14 audit found agents
   citing sources from memory; that is the failure this rule exists for.
3. **Re-measure every number.** Any number in a contract's current-state table
   is recomputed, and the report shows old vs new.
4. **Rank by severity.** Public exposure of private data > wrong fact on the
   live site > broken rendering > stale cross-reference > convention miss.
5. **Quote, cite, locate.** Every finding has `file:line`, the claim as
   written, what the source says, and the verdict.
6. **Do not spawn more auditors.** One auditor per audit; it may use read-only
   search helpers.

## Report format

```
## Audit: <what was audited>, <date>, commit <sha>

### Re-measured
| Measure | Documented | Measured | Match |
|---|---|---|---|

### Findings (most severe first)
| # | Severity | File:line | Claim as written | Source checked | Verdict |
|---|---|---|---|---|---|
Severity: critical / high / medium / low. Verdict: CONFIRMED / WRONG / UNVERIFIABLE / PLAUSIBLE.

### Could not verify
- <claim> — <why> (offline, needs the Mac, needs the owner)

### Ownership
- <file> edited by <role> but owned by <role>  (or "none")
```

"Done" for an audit: the report above, nothing edited, and a one-line
summary naming the single worst finding.

## Current state (2026-10-31)

| Measure | Value |
|---|---|
| Audits on record | 2026-10-14 (95 posts per its `00-summary.md` line 3, in `.omc/research/blog-audit-2026-10-14/`, untracked); 2026-10-31 Stage 1 renovation audit (three read-only agents: setup docs, content overlap, git history) and Stage 2 docs audit (one agent; its findings were fixed the same day) |
| Findings from the 2026-10-31 audits still open | listed in `meta/TODO.md` |
| Posts verified against a named source, recorded in git | win-08 (Microsoft docs, b8aaedef). The glossary pages were checked in-session on 2026-10-31 but commit 2190e9d3 does not say so. Others carry `Confidence:` trailers in commit bodies only |
| Mechanical checks | `scripts/check_site.py`, see `contracts/site.md` |

## Open questions

- Where do audit reports live? Today: in the chat, or under the untracked
  `.omc/`. PROPOSED: `meta/audits/<date>-<scope>.md`, tracked, so a later
  agent can see what was already checked.
- Should a post record its own verification (a `verified:` front-matter
  field with date and source), so the auditor can skip it?

## Decision log

- 2026-10-14: audit of pre-AI posts; default verdict UNPUBLISH; six KEEP-FIX.
  Agents cited sources from memory, so re-verification was mandated for any
  rewrite.
- 2026-10-31: D1, auditor is one of three roles; D8, audit reports and
  contracts are written in English. Rule 2 (verify, do not recall) adopted
  from the 2026-10-14 lesson.
