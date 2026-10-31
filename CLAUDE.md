# renaissancor.github.io

Public self-review wiki and CV, built with MkDocs Material (English default,
Korean as `.ko.md`), deployed by hand with `mkdocs gh-deploy` to GitHub Pages.
The owner is the primary reader. Drafts do not live here; they live in
`~/code/understudy` and enter this repo only as finished posts.

Start here, in order:

1. `meta/ARCHITECTURE.md`: the three areas (site, content, audit), who owns
   which files, and the one-way handoffs.
2. `meta/README.md`: the index of every repository document and which fact
   lives where.
3. Your role file in `.claude/agents/` and the contract it names in
   `meta/contracts/`.

## Rules for every agent

1. **Push and deploy are publishing.** `git push` and `mkdocs gh-deploy` only
   when the owner asks for it in the current conversation. Work on a branch
   when on `main`.
2. **Public test.** Nothing with personal data, internal hostnames or project
   names, course solutions, student or teammate names, or AssortRock lecture
   material. If in doubt, it stays out.
3. **One owner per file.** Write only inside your role's write set
   (`meta/ARCHITECTURE.md`). A needed change elsewhere is returned as a
   request, not made.
4. **No drafts, no Archive.** Unfinished material goes to
   `~/code/understudy`, never to `docs/`.
5. **Authors never audit their own work.** A fresh `auditor` checks; it edits
   nothing.
6. **Run `scripts/check_site.py` before claiming done.** Enforced checks must
   pass; target lines are reported, not silently "fixed" across the tree.
7. **Do not settle open questions.** Return them; the owning role logs them
   in its contract and the owner decides. Mark proposals PROPOSED.
8. **Do not fix what you were not assigned.** Note it in your return under
   "defects noticed"; the owner routes it through `meta/TODO.md`.
9. **English** for posts (default file), commit messages
   (`type(scope): subject`), and repository documents. Korean is fine in
   discussion with the owner.
10. **The `rtk` hook truncates long git output.** Use `rtk proxy git log …`
    when you need the full history.

The CV (`docs/index.md`, `docs/index.ko.md`, the PDFs) is owner-only.
`~/AGENTS.md` (home-level map and safety boundaries) applies on top of this.
