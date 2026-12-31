---
name: prototype
description: Build a throwaway prototype so the user can try how something looks or behaves and choose. Use when the user asks for a prototype, a mock-up, UI variations, or to check whether a state model or flow feels right. Measured feasibility and comparisons belong to poc.
---

The code is throwaway. Label it, keep it apart from product code, and give one command to run it. No tests, polish or saved data unless that is the question.

State the question first. Then:

- **How should it look?** 3 clearly different layouts, switchable in one place, using realistic data.
- **How should it behave?** A small terminal or single-page app that steps through the states and rules. Show the full state after every action, and include awkward cases (cancel, twice, out of order).

The user judges. Do not invent scores. When they choose, record the choice and why in the plan or ticket, then ask before deleting the prototype.
