---
name: sharpen
description: Make a vague request precise and checkable before any work starts, or make an existing prompt deeper rather than bigger. Use when the user types /sharpen, asks to sharpen or deepen a prompt, or asks you to turn a fuzzy idea into a tight brief without executing it.
disable-model-invocation: true
argument-hint: "[vague request, or a prompt to make deeper]"
---

Never start the underlying task. Do not edit or commit anything. Use plain short words and no em or en dashes.

Branch: **Deepen** when the user gives a prompt and wants it deeper or more rigorous. Otherwise **Clarify**.

## Clarify
1. Look up facts yourself: README, relevant code and tests, config and CI for commands, recent `git log`. Never ask what the repo answers.
2. Ask at most 3 numbered questions, only where the answer changes what gets built. One decision each, with `Recommended: <choice>, <short reason>`. If none remain, write `Questions: none`.
3. Write the request in one `text` block:

```text
Goal: one sentence saying what will be true.
Done when:
- 2 to 4 checks, each a command with its expected result, or one observable result
Constraints: stack, style, interfaces or files that must not change
Out of scope: what will not be built or touched
Assumptions: defaults chosen without asking
```

End with: `Reply with answers or edits, or "ok" to accept. Nothing implemented yet.`

If the request is already precise and checkable, reply only `Already precise: <goal and check>`.

## Deepen
Deeper, not bigger. First, one or two concrete sentences for each:
- `Expert practice:` what a top practitioner would do that the prompt does not ask for.
- `Raw material:` the primary material they would start from, not summaries.
- `Methods and tools:` named ones, never just "test it".
- `Outside check:` what besides you or the user would show the result is right.

Then the rewritten prompt in one code block. Keep the same scope. Tell the agent to run a small experiment for any choice an experiment can settle, to say what finding would flip its recommendation, and to leave taste and product choices to the user with a recommended default. Nothing after the block except one line about placeholders, if needed.
