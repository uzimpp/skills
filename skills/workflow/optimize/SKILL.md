---
name: optimize
description: Make working code faster or lighter with measured before and after numbers. Use for performance work on latency, throughput, memory, startup time or real-time factor, when nothing is broken. A slowdown from an earlier version belongs to diagnose.
---

1. **Target.** Name the measure (for example p95 latency, peak memory, real-time factor) and what counts as good enough.
2. **Baseline.** Same input, machine and build settings, at least 5 runs after warm-up. Record the median and the spread. Save the script that produces them.
3. **Correctness guard.** Verify the baseline against requirements or trusted tests, then save the expected outputs or tolerances. Do not assume the current output is correct merely because it exists. A faster wrong answer fails.
4. **Profile first.** Find where the time or memory goes before changing anything.
5. **One change at a time.** Re-measure with the same script. Alternate baseline and candidate runs to limit drift. Count errors, confirm the timed work really happened (not cached, skipped or never awaited), and say what limits the speed now. Report the absolute and percentage difference and how spread was calculated. Treat changes within normal variation as inconclusive; add runs when warranted. Revert your own unsuccessful changes without disturbing existing user work.
6. **Stop** at the target, or when the profile shows nothing worth the added complexity.

Keep `.scratch/optimize/<slug>.md` with every attempt and its numbers, so a later session does not repeat dead ends. Before writing there, run `git check-ignore -q .scratch/ || echo ".scratch/" >> "$(git rev-parse --git-path info/exclude)"` so notes are not committed.

Hidden bugs found while profiling (repeated calls, leaks, races) are reported and handed to `diagnose`. Do not count a bug fix as an optimization without saying so.

## Report
| Attempt | Measure | Before | After | Kept? |
|---|---|---|---|---|

Include the attempts that failed. State the machine, input and run count. Never estimate a number.
