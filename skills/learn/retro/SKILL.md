---
name: retro
description: End-of-session review that finds repeated corrections and manual steps and proposes durable fixes (a skill edit, new skill, lint rule, test, or doc line). Use when the user types /retro.
disable-model-invocation: true
---

1. Scan this session for: corrections the user gave, things you redid, steps repeated by hand, confusion, and wins worth keeping. Quote short snippets as evidence; no secrets.
2. For each pattern, pick the strongest place to fix it, in this order: structure/architecture, types, lint or hook, automated test, skill edit or new skill, and a doc or CLAUDE.md line only last. Say why that level.
3. Output a ranked list (max 7): pattern | evidence | proposed fix | effort. Say which fixes belong in the `uzimpp/skills` repo.
4. Do not edit anything. Ask which to apply, then apply only those and show the diff.
