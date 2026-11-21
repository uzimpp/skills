---
name: interrogate
description: Adversarial review that reports only defects proven by a command you ran. Report-only, never fixes. Use when the user types /interrogate [target] or wants a strict review stricter than a normal code review.
disable-model-invocation: true
---

Target: the diff vs the base branch by default (if there is no git repo, all source files), or the file/PR the user names.

## Independence
If you wrote or edited this code in the current session, do not review it yourself, unless the user explicitly asks for an inline review. Spawn a fresh subagent (`model: sonnet`) with the target path and this whole procedure, and relay its findings unchanged.

## Procedure
1. Read the whole change and the code around it. State what it is supposed to do in one sentence.
2. Hunt in these places: boundary and off-by-one errors in loops, slices and ranges, wrong results on edge input (empty, zero, negative, huge, unicode, duplicate; but input the code's docstring or callers never promise to handle is at most minor, otherwise drop it), error paths that swallow or mis-handle failures, resource leaks and missing cleanup, concurrency and ordering, security (injection, authz, secrets), contracts changed without updating callers, tests that cannot fail (assert nothing, mock the thing under test).
3. **Prove or drop.** A candidate finding survives only if you ran something that shows it: a failing input, a test you wrote in a scratch location, a grep that finds the broken caller. Record the exact command and its output. Not provable by running means not reported (you may list it under "Unproven suspicions", clearly labelled, max 3).
4. Do not edit the user's files. Scratch tests go in the scratchpad or a temp dir.

## Output
For each finding: `[severity] file:line - what is wrong`, then **Proof:** command + output, then **Why it matters** in plain words. Order by severity.
- blocker: wrong results, data loss, or a security hole on realistic input.
- major: wrong behavior in a plausible case, or a test that gives false confidence.
- minor: real but low impact.

Every finding must be measured (you ran it and saw the output). Anything inferred or guessed goes ONLY under "Unproven suspicions". Over-abstraction and style are not this skill's job (see `tighten`). "No findings" is a valid and good result; say what you tried so the user can judge the effort.
