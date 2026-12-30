# Technical writing for docs, PRs, and commits

Goal: a tired engineer understands it on the first read. Apply every rule in [rules.md](rules.md) first; these rules layer structure and sentence discipline on top. If a rule makes a sentence awkward or less accurate, rewrite the sentence plainly rather than obeying mechanically. Never sacrifice a real fact or condition for brevity.

## One document, one job (Diátaxis)

Name the mode you are in before editing. Do not interleave two modes inside one flowing section. Split into clearly labeled sections that each stick to one job, or split into separate linked files when a doc grows large.

| Mode | Reader wants | What you write | What stays out |
|---|---|---|---|
| Tutorial | Learn by doing | What they will build, ordered steps, and what they should see after each step (`you should see OK from /health`). At most one clause of why with a link. | Alternative designs, full option tables, background theory |
| How-to | Solve a specific task | Direct imperative steps for a reader who knows the basics. Named forks allowed (`If you run systemd, ...`). Title names the task. | Lessons on concepts, dry full reference dumps |
| Reference | Look up an exact fact | Dry, complete, sure facts in the same order and shape as the API, CLI flags, or config fields they describe. | Motivation, pep talks, opinions |
| Explanation | Understand why | One bounded question with context, constraints, trade-offs, rejected alternatives, and history. A reasoned opinion belongs here. | Step-by-step recipes mixed into the argument |

For a small README, short separate sections (`Install`, `Usage`, `Reference`) are fine as long as each section does one job and points to `src/...` for the rest instead of duplicating the signature in three places.

## Google developer style sentences

- Talk to the reader as `you` in present tense for instructions, or use direct commands (`Run pytest -q`).
- Put the condition or warning before the instruction it guards:
  - Good: `If subtotal is 0, skip the discount.`
  - Bad: `Skip the discount if subtotal is 0, otherwise you may divide by zero.` (warning after action)
  - Warning form: `Warning: this deletes the local cache. Stop the worker first.`
- One instruction per sentence. Common case first.
- Never write `please`, `simply`, `easy`, `just`, or `quickly` in a procedure.
- Do not pre-announce (`Now we will look at...`) and do not start three sentences in a row with the same word or phrase.
- Use numbered lists for sequences and bullets for unordered facts. Introduce a list with a complete sentence. Keep items parallel in grammar.
- Code font for paths, flags, commands, functions, and identifiers. Bold for UI buttons and menus (`click **Save**`). Use serial commas. Link text says where the link goes (`see the retry reference`, not `click here`).

## One meaning per sentence (simplified technical English + Global English)

- Put `only` and `not` next to the word they limit. `Only admin tokens expire after 5 minutes` differs from `Admin tokens expire only after 5 minutes`.
- Break up long noun strings: `token refresh race timeout config` -> `timeout for the token refresh race`.
- Make every `it`, `they`, `this`, and `which` point to one obvious noun. Never use `this` or `which` to refer back to a whole clause (`..., which causes failures` -> `This race drops two writes.` with a period).
- Keep articles (`a`, `the`) and `that` where dropping them could mislead (`the worker that owns the lock`).
- Avoid Latin abbreviations in prose: write `for example` instead of `e.g.` and `that is` or rewrite for `i.e.`. Use periods instead of semicolons. Avoid slashes in prose.
- Skip idioms and sports or war metaphors (`low-hanging fruit`, `boil the ocean`, `hit a home run`). Say `the smallest fix` or `the full rewrite`.

## Real names and verified claims

- Write the real file path, flag, symbol, or signature, not a paraphrase: `retry(fn, *, max_attempts=4, timeout_ms=2500)` and `refresh_grace_ms`, not `the retry helper's timeout option`.
- Be specific over abstract: `renaming a column breaks `make migrate`` beats `schema changes can cause issues`.
- Vary rhythm in explanation prose: mix short sentences with medium ones, and let one idea take one sentence rather than chopping a single thought into choppy fragments. Keep reference dry.
- When editing files in a repo, check file paths, script names, and flags against disk and project config. Run safe read-only checks (`--help`, doc-listed fast test commands) where cheap; otherwise do not claim a doc command works. Any generated file tree or count must match the current commit, with the command that regenerates it if non-obvious.

## PR descriptions and commit messages

Every rule above applies except the one-mode-per-doc rule for tiny sections. A reviewer or teammate must be able to read a PR body in under a minute.

- PR body:
  - Follow the repo's PR/MR template strictly if one exists.
  - Otherwise lead with 2 to 4 plain sentences on what changed and why, then evidence.
  - Link to CI runs, benchmark files, long logs, and issues. Never paste log walls, lists of commit SHAs, or raw metric dumps into the body.
  - Report evidence honestly: real commands and observed results, or `Not verified: <reason>`. Never write `all tests passed` without knowing which tests ran.
  - List out-of-scope follow-ups in one short bullet list instead of fixing them in the diff.
- Commit message:
  - Subject: imperative, under 70 characters, specific (`fix: serialize token refresh with a row lock`).
  - Blank line, then a short body explaining why the change was needed and any non-obvious constraint or trade-off. Skip the body when the subject says everything.
  - No emoji prefixes, no AI co-author or `Generated with` footers unless the user explicitly asks.
