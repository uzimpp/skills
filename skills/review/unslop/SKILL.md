---
name: unslop
description: Remove AI writing patterns from text, docs, READMEs, PR descriptions, commit messages, or chat replies, and apply plain technical-writing rules to docs. Use when the user types /unslop, asks to unslop or de-slop prose, says writing sounds like AI or is too wordy or full of em dashes, or before writing or editing docs, RFCs, PR bodies, and commit messages.
---

Edit writing so a tired engineer understands it on the first read. Preserve meaning, voice, and every real fact.

## Steps

1. Read [references/rules.md](references/rules.md). That is the rule catalog for every pass.
2. Also read [references/docs.md](references/docs.md) when the target is documentation (README, guide, reference, RFC, design doc, ADR), a PR/MR description, or a commit message.
3. Find the target:
   - File path(s) given: read and edit those files in place. Touch only those files (plus docs files explicitly included in a named diff scope). Do not reformat code blocks or change code behavior while editing docstrings or markdown.
   - Pasted text given: rewrite it and return it.
   - Nothing named: clean your last substantive reply, or the PR/commit body you are about to write.
4. Preserve every real fact, number, unit, default value, function signature, flag, file path, command, and constraint.
   - Delete sentences that carry no fact (hype, generic praise, promises about the future, chatbot sign-offs).
   - Keep the factual core of an inflated sentence and cut only the inflation (`cuts latency dramatically` with no measured number becomes a plain mechanism statement, or drop the sentence if it has no concrete claim; never invent a number).
   - If a sentence asserts a fact you cannot verify from context and states it vaguely (`tests passed across the matrix`), keep only the verifiable plain statement and flag it in one short note to the user. Never fabricate commands, pass counts, or benchmarks.
5. Restructure only when structure blocks reading or mixes jobs badly (see `docs.md`). If a file already has sensible PR sections or headings, keep them.
6. Re-scan your rewritten output once, line by line, against `rules.md` before saving or replying:
   - zero `—` or `–` outside code, zero ` - ` used as a dash, no parenthetical clause-dodge;
   - zero banned AI words, no `and/or` or prose slashes, no semicolons, straight quotes only;
   - no `not just` / `not only`, no forced threes, no redundant `**Label:**` bullets, sentence-case headings, no decorative emoji;
   - every sentence has a subject and verb (or is a real command step), active voice where actor is known, no trailing `-ing` filler, no chatbot opener or closer.

## Reply

- Edited files in place: reply in 2 to 5 short plain lines. Name the files changed, the main pattern types removed, and any unverifiable claim or structure issue you flagged. Do not paste the whole rewritten file unless asked.
- Pasted text or nothing-on-disk input: return the cleaned text directly (no `Here is the cleaned version:` preamble and no trailing `Let me know if...`). Add a short `Notes:` block only for flagged unverifiable claims or structure conflicts.
- Run these same rules on your own reply too.
