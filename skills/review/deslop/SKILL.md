---
name: deslop
description: Clean code and docs without changing behavior. Removes needless comments and code, keeps things simple, and fixes stale or duplicate docs. Use when the user types /deslop or asks to clean up, simplify or tighten.
disable-model-invocation: true
argument-hint: "[diff (default), path, or 'whole repo']"
---

Behavior must not change. Scope is the diff against the base branch unless the user names paths or says "whole repo" (then one directory at a time). If the diff is empty (work already on the base branch), use the commits from this task, or ask which range.

## Baseline
Run lint, typecheck and tests, and record the results and line count. If they cannot run, make only cuts that a search can prove safe.

## Code
- **Comments:** remove any that restate code or narrate a change. Keep only license headers, quirks of outside systems, public API docs, required tool directives, and links explaining a constraint. If your own code is surprising enough to need a comment, report it as something to restructure.
- **Simple:** cut dead code (search every caller, including tests, scripts and config), layers or options with one user, and code that duplicates an existing helper. If deleting a layer removes the complexity, delete it; if the complexity only moves to callers, keep it.
- **Defensive noise:** checks for impossible cases, errors caught and hidden, casts that silence types. Keep validation and security checks that real input can reach.

## Docs
- Check each claim against the code. When they disagree, decide which is wrong from tests, the request and history. Fix a stale doc. If the code looks wrong, report it rather than rewriting the doc to match a bug.
- Keep each fact in one place. Remove stale files and broken links.
- Rewrite AI-sounding prose with the `unslop` skill.

## How
One kind of edit at a time, then rerun the checks. Never weaken a test that covers live code. No renames or reformatting of untouched code. Report bugs, do not fix them. Ask before removing a public API, stored data or anything others rely on.

## Report
Table of change, reason and net lines, then check results before and after. "Nothing worth changing" is a valid result.
