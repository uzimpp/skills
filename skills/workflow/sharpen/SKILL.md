---
name: sharpen
description: Make a vague request precise and checkable before any work starts, or make an existing prompt deeper rather than bigger. Use when the user types /sharpen, asks to sharpen or deepen a prompt, or asks you to turn a fuzzy idea into a tight brief without executing it.
disable-model-invocation: true
argument-hint: "[vague request, or a prompt to make deeper]"
---

Pick one branch from the request:

- **Deepen branch** when the user asks for a "deeper, not bigger" prompt, a deeper prompt, or better expert rigor in a prompt they give you.
- **Clarify branch** (default) when the user gives a task that two reasonable engineers could build differently.

Never start implementing or run the underlying task in either branch. Do not commit anything. Use plain short words and no em dashes (`—`) or en dashes (`–`) anywhere in your reply, including outside the code block.

## Clarify branch

1. **Look up facts yourself first.** Read the README, relevant source and test files, `pyproject.toml` / `package.json` / `Makefile` / CI configs for test and lint commands, and recent `git log`. Never ask the user a fact the repo answers (test runner, lint rule, coverage config, where discount code lives). Put a setting the repo does not define into `Assumptions` as a sensible default instead of asking about trivia.
2. **Ask at most 3 questions, and only for forks that change what gets built.** Each question is ONE decision.
   - Never bundle sub-questions inside parentheses (no `percent vs fixed, stacking, expiry, and rounding?`).
   - Never ask more than 3 numbered questions in total, including a hidden "go with defaults" question on top.
   - Give each question a `Recommended:` answer so one word from the user accepts it.
   - Use a numbered list outside the block:
     ```
     1. <one clear decision>? Recommended: <concrete choice>, <why in <=10 words>.
     2. ...
     ```
   - If zero questions remain after looking up the repo, write `Questions: none` and put your low-stakes defaults in `Assumptions`.
3. **Write the sharpened request** in one fenced `text` code block with exactly these five labels:

```text
Goal: one sentence saying what will be true.
Done when:
- 2 to 4 checks, each an exact command to run with its expected pass result, or one observable result
Constraints: stack, style, existing interfaces or files that must not change
Out of scope: what you will deliberately not build or touch
Assumptions: defaults you chose without asking (the user can veto any of them)
```

Rules:
- `Done when` checks are runnable or observable. In this repo prefer real commands found in config (for example `pytest tests/test_discounts.py` exiting 0) over vague lines like "good unit coverage".
- Do not write a long freeform spec prose section in place of the five-field block. Keep detail inside `Constraints` and `Assumptions` as short bullets.
- Do not edit project files, write code, or run tests as implementation.
- If the request is already precise and checkable as given, reply in one line: `Already precise: <restate the goal and check in one sentence>` and stop (no questions, no template).
- Close with one short line after the block: `Reply with answers or edits, or "ok" to accept the recommendations. Nothing implemented yet.`

## Deepen branch

Give a deeper version of the prompt, not a bigger scope. Do four things briefly, then rewrite.

First output four short labeled lines (one or two sentences each, concrete to this domain):

1. `Expert practice:` what a top professional in this field would do here that the prompt does not ask for (for example stress how each option fails, name flip conditions, run adversarial checks).
2. `Raw material:` the rawest primary material they would start from instead of digested summaries, vendor blogs, or feature matrices. Name concrete artifacts (raw traces, wire-protocol docs, offset-commit logs, production latency histograms, incident postmortems).
3. `Methods and tools:` specific named methods and tools they would actually use (name real tools and procedures, such as leader-kill fault injection with `toxiproxy` or `rpk` / `rabbitmqadmin` load runs and consumer-lag measurement, never just "benchmark it").
4. `Outside check:` what, other than you or the user, would show the result is right (an executable harness with pass/fail numbers, an independent reproduction, public measured benchmarks with methodology, reproducible logs).

Then output the rewritten prompt in **one** fenced code block:
- Ask for exactly that depth and no extra product scope. Commit to a recommendation where evidence can support one, and state what specific findings would flip the pick.
- Include a line telling the agent to prototype or run a small experiment to settle any choice an experiment can settle, report what it observed, and recommend from that evidence.
- Include a line telling the agent to leave pure product, cost-of-ops preference, or taste choices that no experiment can settle to the user as explicit decision points (with a recommended default).
- Do not ask the agent to run the full task right now unless the user wants the rewritten prompt to do so.

Output nothing after the code block except at most one short sentence if the user needs to fill in an environment placeholder. No "What changed" essay. Never run the comparison, benchmark, or build yourself.
