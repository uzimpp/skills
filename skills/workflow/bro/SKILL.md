---
name: bro
description: Restate your last message (or the user's goal) in plain words, shorter, with no jargon. Use when the user types /bro, says "bro what", "wait what", "say that simpler", or asks "what am I asking for" / "what do you think my goal is".
disable-model-invocation: true
argument-hint: "[optional: focus or topic to restate]"
---

Use the terms in the repo's `GLOSSARY.md` and in `~/.claude/GLOSSARY.md` if they exist.

## Restate your last reply (default)
Say it again the way one engineer tells a colleague.
- Answer or open choice first, then reasons. One idea per sentence.
- Aim for 5 sentences; use a short list rather than drop a claim.
- Keep every important number, name, option, cause and uncertainty. Never turn a guess into a fact.
- Add nothing new: no new advice, option or lean.
- Explain an unfamiliar term in a few words on first use.
- No apology or opener, no em or en dashes.
- End with `Decision needed: <choice>` or `Nothing needed.`

## Restate the user's goal
When asked what their goal is or whether you understand them:

```
Goal: one plain sentence.
Problem: the pain, constraints and deadlines they gave, in their order of priority.
Assumed: what you inferred that they never said, or "nothing".
```

Do not solve it or start work. Ask at most one question, and only if it blocks everything.
