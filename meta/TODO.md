# TODO: known defects and deferred decisions

Found during the 2026-10-31 Stage 1 audit. Nothing here is fixed by the
renovation branch except where the "Status" column says so. An agent may not
start an item without the owner assigning it; items marked "needs approval"
change code, delete files, or publish.

Severity: critical / high / medium / low. Owner role: which contract the fix
falls under.

| # | Sev | Item | Owner role | Status / approval needed |
|---|---|---|---|---|
| 1 | high | Live site shows a typst error box on os-01 (deployed 2026-10-31 18:39 from a machine without typst) | site | **Fixed 2026-12-10**: redeployed from this machine (typst installed); the built os-01 page has its diagrams and no error box |
| 2 | high | os-05 is Korean-only, not in nav, built only under `/ko/`, and its series map promises linux-01..04, win-07, win-09, os-06 and a "Linux Systems" section that do not exist | author | D4: deferred. Options: write the English default and add to nav; move back to understudy; keep as a URL-only draft |
| 3 | medium | win-08 line 290 says Part 1 "extends the IOCP section of win-04"; win-04 no longer has one. win-08 lines 199 and 286 promise io_uring and RIO posts. win-04 file name still says `-and-iocp` | author | **Text fixed 2026-12-10** (bb0d2e97): footer and io_uring/RIO promises. Still open: win-04 rename vs. wait for the series (see `contracts/content.md`) |
| 4 | medium | Eight orphaned `.cpp` files under `docs/Windows_System_Programming/src/` are served publicly and referenced by no post. Provenance unchecked (look like 윤성우 book exercises) | author | needs approval (deletion). Check provenance first |
| 5 | medium | `docs/Setup/Harness_setup.md`, `WSL_dev_setup.md`, `Win_dev_setup.md` describe oh-my-claudecode as current (removed 2026-10-24); Harness references `~/.claude/CODEX.md`, which does not exist; three "Last updated: August 2026" footers are wrong on that half; the Serena `.mcp.json` block is pasted in all three | author | D5: deferred. Content rewrite of the harness sections |
| 6 | medium | `docs/Setup/Mac_dev_setup.md` §10 "this site" install command omits `mkdocs-static-i18n`; following it fails the build. Node version differs across the three guides (v26 vs v24 LTS) | author | **Fixed 2026-12-10**: install line (48958111); owner chose one Node version, all three guides say v26 LTS (55437f2b) |
| 7 | medium | Most posts have no tags and many have no `title:` (counts: `contracts/content.md`, current state). The Tags page is nearly empty | author | D7: tags are required. Vocabulary PROPOSED in `contracts/content.md`. A per-post mapping PROPOSAL (2026-12-10) is in `~/code/understudy/inbox/2026-12-10-tag-mapping-proposal.md`: 17 posts would get no tag under the current rules; owner decides the rules first |
| 8 | low | os-03 footer claims "Windows-specific material based on 윤성우" but the post has no Windows content | author | **Fixed 2026-12-10** (42fcd707): owner chose plain `*Study notes.*`. os-01 carries the same 윤성우 footer; it does have Windows content, owner to confirm |
| 9 | low | `scripts/build_cv_pdf.py` docstring (line 18) and `requirements-cv.txt` (line 10) say `cv.ko.pdf`; the code writes `cv-ko.pdf` | site | **Fixed 2026-12-10** (86477ecb) |
| 10 | low | `docs/index.md` starts with a UTF-8 BOM | owner (CV is owner-only) | needs the owner; one byte |
| 11 | low | `mkdocs.yml` nav comment promised `scale`/`measurement`/`llm-serving` tags that no post used, and kept an empty "Archive" comment | site | fixed on the renovation branch: the comment now points at `contracts/content.md` |
| 12 | low | NWHeaders says TCP reserved is 6 bits (RFC 793); RFC 9293 defines 4 bits plus CWR/ECE. os-01 says kernel stack 4–12 KB; Windows x64 uses 24 KB, Linux 16 KB | author | **Fixed 2026-12-10**: TCP header per RFC 9293 + RFC 9768 (3 reserved bits, AE, CWR, ECE; 2aafdc55); os-01 kernel stack per platform, owner's wording (1740b8fd) |
| 13 | low | ml-02 lines 14–17 hold a CNN/MLP/FC/MAC table; the CNN and MLP rows repeat gl-ml-systems lines 41–42 (FC and MAC are not in the glossary) | author | PROPOSED: link the two shared rows; add FC and MAC to the glossary or keep them local |
| 14 | low | Network legacy posts overlap (TIME_WAIT in four posts, Nagle in two, NW0503+NW0504 both intro) | author | PROPOSED in `contracts/content.md` open questions; no decision |
| 15 | low | `~/code/understudy/README.md` still carries the field-to-folder table (stale: lists `C_C++_Basics`, says `Machine_Learning` does not exist yet, lacks `Glossary`) | owner / understudy repo | D10: table moved here. Replace understudy's table with a link to `meta/contracts/content.md`. Other repo; not done here |
| 16 | low | The local git branch `backup/local-pre-sync-2026-10-05` contains four purged `codes/` files; pushing it would undo the 2026-10-31 history purge | owner | decide: keep local, or delete. Never push |
| 17 | low | `.claude/settings.local.json` allows `git push` broadly while push is defined as publishing | owner | decide whether to narrow |
| 18 | low | `~/dotfiles` manifests do not record the typst binary; a fresh WSL would lose the check | owner / dotfiles | add to the manifest |
| 19 | low | `rtk` hook truncates long `git log` output (showed 50 of 145 commits) | all | rule in `CLAUDE.md`; nothing to fix here |
| 20 | low | ml-02 is tagged `fundamentals` but does not end with three recall questions (it opens with "Key questions", ends with "Gotchas") | author | open question in `contracts/content.md`: clarify the rule, then fix or retag |

Done on the renovation branch (2026-10-31): `Install.md` and
`convert_to_utf8.py` deleted (D3); the tracked `.omc/sessions/*.json` stub
untracked (required by the gitignore check); typst installed and the error-box
check added (D6); `scripts/check_site.py` and CI added (D12); `meta/` and
`.claude/agents/` created (D1, D2, D8, D11); `mkdocs.yml` comment reduced to a
pointer (item 11).
