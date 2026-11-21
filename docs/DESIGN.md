# Skills repo: design (v0, awaiting approval)

## Goal
A personal, strict, understandable skill set for Claude Code. It borrows the best
ideas from pstack (MIT) and mattpocock/skills (MIT), adds finance rigor, and is
built so the owner learns the implementation instead of receiving AI slop.

## Evidence base (what research found)
- pstack: canonical home is cursor/plugins `pstack/` (MIT). `bro` is one sentence
  and comes from a repo with NO license, so we write our own wording. `babysit` is
  a 9-step playbook, not a skill. Its strictness comes from: declared mode, one
  checkable stop predicate, a single watcher, bounded retries, and "ready" is
  never "merged".
- mattpocock/skills (MIT): `pr` = Summary (one visual) / Evidence (before-after)
  / Merge Danger (one-way or two-way door + blast radius). Planning = grill in
  rounds with a recommended answer per question, then spec, then thin end-to-end
  tickets with blocking edges. Architecture = deletion test, "one adapter is
  hypothetical, two is real", design-it-twice with parallel subagents.
- Finance: Goldman publishes only `gs-quant-overview` (SDK how-to, needs GS
  credentials; skip unless used). Best rigor source is ml4t/skills (Apache-2.0).
  Anthropic financial-services audit/recon patterns (Apache-2.0). No-license
  repos are not reused.
- Your history is nearly empty, so this set is built from your stated workflow,
  not mined habits. Revisit after a few weeks of use (see `retro` below).
- Existing overlap: `simplify`, `code-review`, `data:*`. New skills must be
  clearly stricter or different, not copies.

## Principles
1. Design first, then build. Every build skill has a design gate.
2. Teach while building: skills explain the why in plain words (Go, C, C++, Python).
3. Proof over claims: findings and "done" need a rerunnable command or output.
4. Small, single-purpose skills. Descriptions say exactly when to trigger.
5. Original wording. Ideas are credited in NOTICE, text is not copied.

## Layout
```
skills/
  workflow/   bro  sharpen  grill  to-plan  babysit  pr  diagnose
  review/     interrogate  tighten
  design/     design-codebase
  learn/      teach  retro
  finance/    fin-numerics  fin-leakage  fin-backtest  fin-pricing-tests  fin-audit-trail
docs/DESIGN.md
NOTICE            # attributions (pstack, mattpocock, ml4t, anthropic)
install.sh        # symlinks skills/*/* into ~/.claude/skills (one command, reversible)
```

## Skills (v1)
| Skill | What it does | Inspired by |
|---|---|---|
| bro | Restate last message in plain human words, shorter | pstack bro |
| sharpen | Turn a vague request into a precise one, ask only what matters | pstack sharpen |
| grill | Design interview in rounds; each question has a recommended answer; facts are looked up, not asked | matt grilling |
| to-plan | Spec then thin vertical tickets with blocking edges; each ticket names how to verify | matt to-spec/to-tickets |
| design-codebase | See "Codebase design" below | matt design-it-twice, pstack architect |
| babysit | Drive a PR to merge-ready via /loop: declare mode, one watcher, conflicts then reviews then CI, bounded retries, never merges, never rewrites history | pstack babysit |
| pr | PR body: Summary visual, Before/After evidence, Merge Danger | matt pr |
| diagnose | Build a failing repeatable loop first, then hypotheses, then fix with regression test | matt diagnosing-bugs |
| interrogate | Strict review. Report only. A finding survives only with a command that proves it. "No findings" is valid | pstack interrogate |
| tighten | Stricter simplify: deletion test, no speculative abstraction, smallest diff, must keep tests green and show before/after line counts | pstack laziness + matt deletion test |
| teach | After building, explain how it works at the level of a learner: data flow, why this shape, what to try breaking | pstack teach |
| retro | End of session: what repeated, what to encode as a skill | pstack reflect, matt retro |

### Finance (written by us, Apache-2.0 sources credited)
| Skill | Enforces |
|---|---|
| fin-numerics | Decimal/minor units for money, currency tags, units (bp/%/decimal), day-count, calendar, annualisation, float tolerances |
| fin-leakage | As-of joins on availability date, shift before use, no full-sample fit, survivorship, corporate actions |
| fin-backtest | Next-bar fills, costs/slippage, untouched holdout, trial count, sensitivity table, run manifest |
| fin-pricing-tests | Analytic benchmarks, parity/no-arbitrage, greeks by bump-and-compare, edge cases |
| fin-audit-trail | Pinned env, seeds, input hashes, manifest, independent reconciliation. Never investment advice, never live-trade without confirmation |
Deferred: model-risk documentation (SR 11-7 lite), gs-quant-overview (only if you use gs_quant).

## Codebase design (what you asked for specifically)
`design-codebase` produces 3 structures for the same problem, each from a
different constraint (minimal, flexible, optimised-for-the-common-caller),
designed by separate fresh subagents. Output is plain-language, same shape each time:

| | Option A | Option B | Option C |
|---|---|---|---|
| Shape (file tree sketch) | | | |
| Easy because | | | |
| Painful because | | | |
| Cost to change later | | | |
| Fits you if | | | |
Then one recommendation with the reason, and what to test first. Typical
candidates: flat package, layered (handler/service/store), feature-sliced,
ports-and-adapters. The deletion test and "two adapters = real seam" are used to
reject needless layers. No code is written until you pick.

## Strict-review stack (how the three relate)
`tighten` shrinks code. `interrogate` tries to break it, with proof.
Built-in `code-review` stays for quick passes. Order: build, tighten, interrogate.

## How I will build it (loop with trial and error)
For each skill: (1) write a pressure scenario, (2) run a fresh subagent WITHOUT the
skill and record how it fails, (3) write the skill to fix exactly those failures,
(4) rerun WITH the skill, (5) iterate until it passes. Subagents are Sonnet or
smaller. After each skill I add a short "how this works and why" note for you, and
you review before the next batch. Batches: A = bro, sharpen, pr, babysit;
B = grill, to-plan, design-codebase, diagnose; C = tighten, interrogate, teach, retro;
D = finance.

## Decisions I need from you
1. Layout path: ok to use `~/personal/skills` (not `/pesonal`)?
2. Install method: symlink script into `~/.claude/skills`, or package as a plugin?
   Recommendation: symlinks now, plugin later.
3. Commit/push: I will not commit or push until you say so. Public repo, so
   NOTICE must be right before the first push.
4. Batch order above ok, or do finance earlier?

## Status (2026-11-10)
All 17 skills written. One trial round done with fresh Sonnet agents, edits applied.
- Tested with/without skill: interrogate, tighten (planted bugs), all five fin-* (planted flaws: skills caught 10/10, plain review 7-8/10), sharpen, grill, design-codebase, to-plan, pr (read-through only).
- NOT yet tested for real: babysit (needs a live PR), bro, teach, diagnose, retro; design-codebase's 3 parallel subagents (the test agent simulated them); pr with real test output (Go was not installed).
- Nothing committed or pushed. Repo is public: review NOTICE and files first.

## Update
Finance skills removed (own fin-* and vendored gs-quant-overview). Official `gs-quant-overview` was installed via `npx skills add goldmansachs/gs-quant` (global, not stored in this repo).
