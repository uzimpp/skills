# Design

## Principles
- One skill per job, built around the workflow in the README.
- Short skills. Plain words.
- A skill guides; it does not enforce. Hard rules belong in repo settings, git config, hooks or `CLAUDE.md`.

## Rules the build and review skills share
- Commit or push only when asked.
- Touch only what was asked. Report other problems.
- "Done" needs output from a real run, or `Not verified: <reason>`.
- Code is judged by what it does, not by its comments.

## Merged or left out
- Review and adversarial review are one skill, `peer-review`.
- Simplifying and cleanup are one skill, `deslop`.
- Test-first work and real-app checks live inside `implement` and `diagnose`.
- Merge conflicts are handled inside `implement`.
- Prose rewriting is `unslop`, kept short so it works in every harness.
- There is no commit skill. Build and shipping skills include freshness, linear-history and commit-style guidance; persistent repo rules belong in `AGENTS.md` or `CLAUDE.md`. This update does not change global git settings or branch protection.

## Status
`scripts/check-skills.py` checks structure only. Most skills have not yet been tested on real tasks; adjust them as they are used.
