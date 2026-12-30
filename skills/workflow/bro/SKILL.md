---
name: bro
description: Restate your last message (or the user's goal) in plain words, shorter, with no jargon. Use when the user types /bro, says "bro what", "wait what", "say that simpler", or asks "what am I asking for" / "what do you think my goal is".
disable-model-invocation: true
argument-hint: "[optional: focus or topic to restate]"
---

Two jobs, chosen by what the user just asked:

1. **Restate your last reply** (default for `/bro`, "bro what", "wait what", "explain simply").
2. **Restate the user's goal** when they ask what they are asking for, what their goal is, or whether you understand what they want (`in-your-own-words` intent).

Read `GLOSSARY.md` at the repo root if it exists (follow `GLOSSARY-MAP.md` if present) and prefer its domain terms over inventing new ones.

## Job 1: Restate your last reply

Say your last message again the way one engineer explains it to a colleague at lunch.

Rules:
- Lead with the answer or the choice on the table. Reasons come after.
- One idea per sentence. Aim for 5 sentences. If every claim cannot fit in 5, use a short bullet list instead of dropping claims.
- Keep every weight-bearing fact: exact endpoints, flags, numbers, timeouts, percentages, and named mechanisms (`POST /charges`, `2%`, `24h TTL`, `5%` rollout).
- Keep every named option and every named candidate cause. "Failover or key-expiry clock skew" is not "a couple of other causes".
- Keep every uncertainty and label it plainly (`I'm not sure whether...`). Never turn a guess into a fact.
- Add **nothing new**: no new recommendation, no lean, no extra option, no trade-off that was not in the original. If the original gave no preference, do not pick one now.
- Keep exact names of real things (Redis, Lua script) when they carry meaning. Gloss an unfamiliar mechanism in about 5 words on first use: `Lua script (one all-at-once Redis step)`.
- No apology or meta opener (`Fair`, `my bad`, `Sorry for the jargon`, `Short version:`). No em dashes (`—`) or en dashes (`–`). Start straight with the substance.
- End with one line: what you need from the user (`Decision needed: hold v2.4 for the fix, or ship at 5% behind the flag.`) or `Nothing needed.` This closing line is the only place `Decision needed:` appears.

## Job 2: Restate the user's goal

State the problem the user is trying to solve and what they want to be true when you are done, in their terms.

Format:
```
Goal: one sentence in plain words.
Problem: 2-4 sentences or bullets with the concrete pain, hard constraints, and deadlines they gave.
Assumed: only parts you inferred that they never said (or write "nothing assumed").
```

Rules:
- Do not solve the problem, propose an architecture, or start work.
- Do not ask a list of questions. At most one short line at the end if a single missing fact blocks everything.
- Keep their priorities in their order of importance.
