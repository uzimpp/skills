---
name: diagnose
description: Use when debugging a bug, failing test, crash, or performance regression. Builds a repeatable failing loop before forming theories.
---

Do not guess a fix. Work these phases in order.

1. **Feedback loop first.** Build the fastest deterministic command that shows the failure (a failing test, a script, a curl, a fixed input). If it is flaky, make it reliable (fix seed, time, ordering) or raise the rate until it fails often. Do nothing else until this exists. If you truly cannot, say what is missing and ask.
2. **Reproduce and shrink.** Confirm it fails the way the user reported. Cut input and code until the smallest case still fails.
3. **Hypotheses.** Write 3-5 falsifiable ones, each with the observation that would disprove it. Show them to the user in plain words, ranked.
4. **Test them.** Add instrumentation tagged `[DEBUG-<id>]` so it is greppable, run the loop, eliminate hypotheses. Change one thing at a time.
5. **Fix with proof.** Write the regression test first and watch it fail, then fix, then watch it pass. If no good test seam exists, that is a finding: report it.
6. **Clean up.** Remove every `[DEBUG-` line (`grep` to confirm). State the confirmed cause and the disproved ones in the commit message or final note, and explain the cause in plain words so the user learns it.
