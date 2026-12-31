---
name: create-verify
description: Write a project's own `verify` skill that records how to launch, drive and check the real app or robot. Use when the user types /create-verify, usually once per repo.
disable-model-invocation: true
argument-hint: "[app or part of the repo]"
---

Goal: any later session can prove a change on the real thing without working it out again.

1. **Read the repo, then ask only what it cannot answer:** what a user touches (web UI, CLI, API, ROS node, robot), how to start it, how to drive it, what evidence shows it worked, and what is unsafe to run.
2. **Write `.agents/skills/verify/SKILL.md`** (frontmatter `name: verify` and a description naming the app), and link `.claude/skills/verify` to that folder. If either exists, update it. Sections, with real commands only:
   - **Launch:** command and the sign it is ready.
   - **Check:** one read-only command showing the right build is running.
   - **Drive:** how to exercise the main features as a user would.
   - **Evidence:** logs, topics, screenshots or responses to capture, and where.
   - **Stop:** end only what this run started.
3. **Run it once end to end** on one feature and fix what fails. Mark anything you could not run `Not verified: <reason>`.

Commands that move hardware or change shared or real data need the user's approval each time, and the generated skill must say so. No secrets in the file.
