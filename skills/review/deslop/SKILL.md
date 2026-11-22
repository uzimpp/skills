---
name: deslop
description: Remove AI slop from code and docs, either in the current branch diff or across a whole repo. Cuts needless comments, defensive code, dead code, stale docs, and duplicate text without changing behavior. Use when the user types /deslop or asks to clean up unnecessary code or documents.
disable-model-invocation: true
---

Strip what a careful human would not have written, and prove each cut is safe. Behavior must not change.

## Pick the scope

- **Diff mode** (default): files changed against the base branch. Use `git diff $(git merge-base HEAD origin/main)`.
- **Repo mode**: the user says "whole repo". Work one directory at a time so every cut can be checked.

State the mode and the base before you start.

## Baseline

Find and run the project's lint, typecheck, and tests. Record the results and the line count. If something cannot run, say what is missing and limit yourself to cuts you can prove with grep alone.

## What to cut

Code:
- Comments that restate the code, narrate the change ("added", "now", "previously"), or cite a ticket instead of explaining a constraint. Keep a comment only when it records a non-obvious why.
- Defensive code for cases the types or callers rule out: extra null checks, `try/catch` that swallows or rethrows unchanged, fallbacks that hide failure.
- Casts to `any` or `as` used to silence a type error that a real type would fix.
- Dead code: unused exports, params, flags, files, dependencies. Prove it with a grep for every caller, including tests, scripts, config, and docs.
- Wrappers, layers, and options with one caller (the deletion test: if the complexity vanishes, delete; if it only moves to callers, keep).
- Code that duplicates an existing helper in the repo.
- Style that differs from the file around it.

Docs:
- Statements the code no longer backs. Check each claim against the code before you keep it.
- The same fact in two places. Keep one and link to it.
- Generated output committed beside its source, and notes about how the doc was written.
- Links, paths, and commands that no longer resolve. Run them.
- AI tells in prose: staged contrasts, forced triads, em dashes, one-line closers, bold labels on every bullet. Rewrite in plain words. Use `unslop` or `humanizer` when installed.

## How to cut

1. One kind of edit at a time, then rerun lint, typecheck, and tests.
2. Never weaken or delete a test that covers live code. A test that only exercises deleted code may go, and the report says so.
3. Do not rename, reformat, or restructure untouched code. Do not add abstractions or dependencies.
4. If you find a bug, report it. Do not fix it here.
5. If a cut needs a product or ownership decision (public API, data on disk, evidence others rely on), list it for the user instead of making it.

## Report

A table of change, rule applied, and net lines. Then the before and after output of lint, typecheck, and tests, and the total line delta. End with the cuts you suspect but could not prove, as suggestions only. If nothing is worth cutting, say so. Do not invent edits.
