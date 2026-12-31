---
name: implement
description: Build a plan or its tickets, test-first where it fits, and prove it on the real app or robot. Use when the user types /implement with a plan path, ticket, or agreed scope.
disable-model-invocation: true
argument-hint: "[plan path or ticket]"
---

Input: a plan from `to-plan` (`docs/plans/<slug>.md`), a ticket, or scope agreed in chat. If a decision that changes the build is still open, ask before coding.

## Before the first edit
Read applicable repo instructions, then run `git status` and `git fetch`. Identify the actual base and upstream; say if either has changes missing locally. If fetch fails, disclose that freshness is unverified. Note changes that were already there and leave them alone. Find the test, lint and build commands and run them once, so old failures are not blamed on this work.

## Each ticket
1. State the ticket and its `Verify` check.
2. Test first where there is a good seam (a public function, endpoint, CLI or message): write one test, watch it fail for the right reason, write the least code that passes, repeat. Expected values come from the requirement, never from running the new code. Mock only what you do not own (network, clock, hardware). Where a test would be brittle, use a repeatable script or a real run.
3. Run the focused test, then the full suite.
4. **Check the real thing.** Open the UI and use it, run the CLI, or launch the node and read its topics and logs. A passing build or unit test is not proof that the behavior works. If you cannot run it, write `Not verified: <reason>`.
5. Update the ticket in the plan with status and evidence. Mark it done only when its required checks are satisfied; otherwise record what remains unverified or blocked.

## Rules
- Touch only what the ticket needs. Report other bugs instead of fixing them.
- Before writing code, check: is it needed, does the repo already have it, does the standard library cover it.
- No code comments unless they state something the code cannot, such as a quirk in an outside system.
- After two failed fixes built on the same assumption, stop and test the assumption with `diagnose`.
- Merge or rebase conflicts: read what each side was trying to do, keep both intents, run the checks. Never `--abort` or discard a side without asking.
- Commit or push only if asked. Before each authorized commit or push, fetch again and compare with the actual base and upstream. Preserve linear history: rebase rather than merge the base, preserve existing work, and ask before any force push. Follow repo commit guidance and recent style; otherwise use Conventional Commits. Write a specific imperative subject and a short body only when the reason or trade-off needs explaining. Stage only intended files and inspect the staged diff. Never claim checks that were not run.
- Long plan and a long context: stop at a ticket boundary and suggest `/handoff`.

## Finish
Run `peer-review` on the diff. Report each ticket with its evidence, what is not verified, and anything left open.
