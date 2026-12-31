---
name: peer-review
description: Challenge finished or existing code for defects, mismatch with what was asked, code smells and design problems. Report only. Use for peer review, reviewing a diff, branch, PR or module, or before opening a PR.
argument-hint: "[diff, PR number, file or module]"
---

Target: what the user names, else the diff against the base branch plus uncommitted changes. If that is empty (work already on the base branch), use the commits from this task, or ask which range. Report only; never edit the user's files.

If you wrote this code in the current session and delegation is available and authorized, use a fresh subagent with the target, requirements and this procedure. Verify its findings against the code before reporting them. Otherwise review it yourself and disclose that the review was not independent. Run reproductions in a temporary workspace when they would modify files.

Read the whole change and the code around it. Judge by what the code does, not by its comments. Keep the four checks separate:

1. **Defects.** Boundaries, empty or odd input, error paths, leaks, concurrency and ordering, security, callers not updated, tests that cannot fail. Support each finding with a reproduction or a complete code path showing the trigger and incorrect result. Label code-only evidence as not runtime-verified. Put at most 3 unproven suspicions in their own list.
   Then look beyond the diff for what a symbol search misses: API and file formats, database columns, config, flags, other services or languages reading the same data. Name the one assumption the change depends on and, where cheap, prove it by running the real code.
2. **Asked vs built.** Compare with the ticket, plan or request: missing, wrong, and anything nobody asked for.
3. **Standards and smells.** Read the repo's `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md` and nearby code. Look for duplication, unclear names, one change forcing edits in many places, layers or options with one user, and comments that restate code. Skip what lint catches. These are judgment calls; label them so.
4. **Design.** If the problems come from the structure, say which part, what it costs today, and what evidence shows it. Suggest `design-codebase`; do not redesign here.

## Output
A heading per check. Each finding: `[blocker|major|minor] file:line`, what is wrong, evidence (command and observed result, or cited code path), why it matters. For judgment calls, give the concrete maintenance cost and label the recommendation; do not present taste as a defect. "No findings" is a valid result; say what you tried.

Cleanup goes to `/deslop`.
