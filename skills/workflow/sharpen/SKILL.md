---
name: sharpen
description: Turn a vague request into a precise, checkable one before any work starts. Use when the user types /sharpen or the request is ambiguous enough that two reasonable readers would build different things.
disable-model-invocation: true
---

Goal: agree on what "done" means before touching anything.

1. Read what is needed to understand the request (code, docs, git log). Anything you can look up, look up. Never ask the user a fact the repo can answer.
2. Ask at most 3 questions, only ones whose answer would change what you build. Give your recommended answer to each so "yes" accepts it.
3. Write the sharpened request and wait for approval:

```
Goal:        one sentence
Done when:   2-4 checks, each a command to run or an observable result
Constraints: stack, style, things that must not change
Out of scope: what you will deliberately not do
Assumptions: anything you decided without asking (user can veto)
```

Do not start implementing. If the request was already precise, say so in one line and skip the questions.
