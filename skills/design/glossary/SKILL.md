---
name: glossary
description: Define or adjust the meaning of the user's words so agents read them as intended, in one repo or across all repos. Use when the user says "when I say X I mean Y", corrects a term, or asks for a glossary.
---

Two places:
- **This repo:** `GLOSSARY.md` at the root.
- **All repos:** `~/.claude/GLOSSARY.md`. It stays private; never copy it into a repo.

Ask which one only if it is not obvious. A repo entry overrides a global one.

Entry format:

```
**<term>:** what it means, in one or two sentences. Not: <what it is often confused with>.
```

Keep meaning only, no implementation details. Change the existing entry instead of adding a second one. If two words mean the same thing, pick one and list the other under it. Point out code or docs that use a term differently; do not rename without being asked.

An agent reads the file only if told to. If the repo's `CLAUDE.md` or `~/.claude/CLAUDE.md` does not mention it, offer one line that does.
