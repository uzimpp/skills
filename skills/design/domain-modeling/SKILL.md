---
name: domain-modeling
description: Model the problem domain, meaning its things, relationships, states and rules. Use when the user wants a domain model, or a design is unclear because the concepts themselves are.
---

1. Read the code, schema and docs for the concepts already there. Comments are not proof of behavior.
2. List the things, what identifies each, how they relate (one to many and so on), their states and allowed transitions, and the rules that must always hold.
3. Test the model with concrete cases, including awkward ones (cancelled, partial, twice, out of order). Ask the user only what the repo cannot answer.
4. Flag where the code disagrees with the model. Do not change code.
5. Write `docs/domain.md` with a small Mermaid diagram, the rules, and open questions. Put word definitions in `GLOSSARY.md` through `glossary`; link, do not repeat.

Record a decision in `docs/adr/` only when it is hard to reverse, surprising without context, and had a real alternative.
