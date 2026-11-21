---
name: pr
description: Use when writing a pull request body or description. Produces Summary, Evidence, and Merge Danger sections and nothing else.
---

Write the PR body from the actual diff (`git diff <base>...HEAD`, `git log <base>..HEAD`). Read it first; never describe changes you have not seen. Output exactly three sections, no preamble, no closing remarks, brief prose.

## Summary
One visual, whichever is the smallest that makes the key point clear: a pseudocode block, call tree, file tree, Mermaid diagram, or a short diff. Add at most two sentences of "why". Use the repo's own vocabulary.

## Evidence
`**Before:** ...` and `**After:** ...`.
- Best: screenshot or recording for UI.
- Next best: real command output (the exact test that failed before and passes after).
- Evidence must be output you actually ran. If you have none, run the check now. If it cannot be run (e.g. the toolchain is not installed), the section is exactly `Not verified: <reason>` and nothing more. For brand-new behavior, Before may be "did not exist". Never invent or paraphrase output.

## Merge Danger
- `**Door:**` one-way (migration, public API, data format, deleted data) or two-way (revert is clean).
- `**Blast Radius:**` one word: who or what breaks if it is wrong (e.g. checkout, nightly-job, nothing).

Title: imperative, under 70 characters, says what changed. Create the PR with `gh pr create` only if the user asked; otherwise print the body.
