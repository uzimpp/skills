---
name: diagnose
description: Use when debugging a bug, failing test, crash, flaky or rare failure, or a performance regression. Builds a repeatable failing loop before forming theories.
---

Do not guess a fix. Comments, names, docs and commit messages are claims, not evidence: read the code that runs and observe what it does. Work these phases in order.

1. **Feedback loop first.** Build the fastest repeatable command that shows the failure (a failing test, a script, a request, a recorded input). If it is flaky, fix seed, time and ordering, or raise the rate until it fails often. If you cannot, say what is missing and ask. If it used to work, use `git bisect run` with that command, or compare old and new output on the same input.
2. **Reproduce and shrink.** Confirm it fails the way the user reported. Cut input and code until the smallest case still fails.
3. **Hypotheses.** Write 3 to 5 that can be disproved, each with the observation that would disprove it. Show them ranked, in plain words.
4. **Test them.** Add logging tagged `[DEBUG-<id>]`, run the loop, change one thing at a time. After two failed fixes built on the same assumption, test the assumption itself.
5. **Fix with proof.** Write the regression test and watch it fail, fix, watch it pass. No good place for a test is a finding: report it. Then check the real UI, CLI or robot (with the repo's `verify` skill if it has one), or write `Not verified: <reason>`.
6. **Clean up.** Remove every `[DEBUG-` line (`grep` to confirm). State the confirmed cause and the disproved ones, and explain the cause plainly.

## Long hunts
When a bug survives the first round, keep `.scratch/diagnose/<slug>.md`: what was tried, what was observed, what is ruled out. Read it before trying anything new. Before writing there, run `git check-ignore -q .scratch/ || echo ".scratch/" >> "$(git rev-parse --git-path info/exclude)"` so notes are not committed.

Making something that works run faster is `optimize`. Something that **used to be** faster is a bug and stays here.
