---
name: pr
description: Use when writing or opening a pull request or merge request. Follows the repo's template and puts real, measured evidence in a short body.
---

1. Identify the actual PR/MR base from the repo or existing request. Run `git fetch`, then `git diff <base>...HEAD` and `git log <base>..HEAD` using its current remote ref. Check for missing base and upstream commits and local uncommitted changes. If fetch fails, say freshness is unverified. Never describe changes you have not seen or include uncommitted work as shipped.
2. Find the template: `.github/` (`pull_request_template.md`, `PULL_REQUEST_TEMPLATE/`), the repo root, `docs/`, or `.gitlab/merge_request_templates/`. If there is one, keep its headings and checklist, and tick only what was done.
3. Without a template, use:
   - **Summary:** what changed and why, 2 to 4 sentences. Add one small diagram or tree only if it is clearer than words.
   - **Evidence:** real results.
   - **Risk:** can it be undone (a revert is enough, or why not: migration, public API, data format, deleted data), and what breaks if it is wrong.
4. Evidence is output you actually got. Prefer numbers in a small table:

   | Check | Before | After |
   |---|---|---|

   Use a screenshot or recording for UI. If something was not run, write `Not verified: <reason>`. Never invent or estimate a number.

Title: imperative, under 70 characters, following the repo's commit style. Keep it short: no filler, no file-by-file retelling, no log dumps, no praise of the change.

Open it with `gh pr create` or `glab mr create` only if the user asked. Otherwise print the title and body. Preserve linear history; do not merge the base into the branch. Commit and push only when authorized, using repo commit guidance or Conventional Commits if none exists. Ask before any force push.
