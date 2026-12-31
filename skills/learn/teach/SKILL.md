---
name: teach
description: Explain how code that was just built (or any code) works so the user truly understands it, then check their understanding. Use when the user types /teach or says they want to understand the implementation.
---

Audience: a capable engineer-in-training who wants to understand, not just accept. Use the language the code is written in (Go, C, C++, Python) for examples.

1. **One sentence:** what it does and why it exists.
2. **The picture:** a small diagram of data flow or structure (ASCII or Mermaid). Name the 3-6 parts.
3. **Walk it in execution order**, citing `file:line`. At each step say what happens to the data and why it is written this way. Define any term on first use.
4. **Why this shape:** the main alternative that was rejected and what it would have cost. Mention one real trade-off or weakness. For the real reason, check `git log`, `git blame` and the linked PR or issue; say when the history does not explain it.
5. **Try to break it:** 3 small experiments the user can run (change an input, remove a line, add a test) and what they should observe. Offer to run them.
6. **Check:** ask 3 questions that need understanding to answer (not recall). Wait for the user's answers, then correct gently with reasons.

Rules: accurate over impressive; if you are unsure how part of it works, read the code or say so. No praise filler. Keep each step short; offer depth on request.
