#!/usr/bin/env python3
"""Validate skill layout, frontmatter, links, and cross-skill calls.

Stdlib only. Run from anywhere: python3 scripts/check-skills.py
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
MAX_LINES = 500
LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BACKTICK_PARENT_RE = re.compile(r"`(\.\./[^`\s]+)`")
SKILL_CALL_RE = re.compile(r'Skill tool with "([^"]+)"')
SKILLS = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def parse_frontmatter(path: pathlib.Path) -> tuple[dict[str, object], str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening --- frontmatter delimiter")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        raise ValueError("missing closing --- frontmatter delimiter")

    data: dict[str, object] = {}
    i = 1
    while i < end:
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2).strip()
        if raw in ("|", ">", ">-", "|-"):
            block: list[str] = []
            while i < end and (not lines[i].strip() or lines[i].startswith((" ", "\t"))):
                if lines[i].strip():
                    block.append(lines[i].strip())
                i += 1
            value = "\n".join(block) if raw.startswith("|") else " ".join(block)
            data[key] = value
        elif raw.startswith('"') and raw.endswith('"') and len(raw) >= 2:
            data[key] = raw[1:-1]
        elif raw.startswith("'") and raw.endswith("'") and len(raw) >= 2:
            data[key] = raw[1:-1]
        elif raw == "true":
            data[key] = True
        elif raw == "false":
            data[key] = False
        else:
            data[key] = raw
    body = "\n".join(lines[end + 1 :])
    return data, body


def clean_rel_target(raw: str) -> str:
    target = raw.split("#", 1)[0].strip()
    return target


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    skill_dirs: dict[str, pathlib.Path] = {}

    files = sorted(SKILLS_ROOT.glob("*/*/SKILL.md"))
    if not files:
        errors.append(f"no SKILL.md files under {SKILLS_ROOT}")

    meta_by_name: dict[str, tuple[dict[str, object], pathlib.Path, pathlib.Path]] = {}
    for f in files:
        folder = f.parent.name
        rel = f.relative_to(ROOT)
        try:
            meta, body = parse_frontmatter(f)
        except ValueError as exc:
            errors.append(f"{rel}: {exc}")
            continue

        name = meta.get("name")
        if name != folder:
            errors.append(f"{rel}: frontmatter name {name!r} != folder {folder!r}")
        if not isinstance(name, str) or not SKILLS.match(name):
            errors.append(f"{rel}: invalid or missing skill name {name!r}")

        desc = meta.get("description")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{rel}: description must be a non-empty string")

        line_count = len(f.read_text(encoding="utf-8").splitlines())
        if line_count > MAX_LINES:
            errors.append(f"{rel}: {line_count} lines exceeds max {MAX_LINES}")

        key = str(name or folder)
        if key in skill_dirs:
            errors.append(f"{rel}: duplicate skill name {key!r} (also in {skill_dirs[key]})")
        skill_dirs[key] = f.parent
        meta_by_name[key] = (meta, f.parent, rel)

        # Relative markdown links must resolve on disk.
        for m in LINK_RE.finditer(body):
            target = clean_rel_target(m.group(1))
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            resolved = (f.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: broken markdown link {m.group(1)!r}")

        # Backticked relative paths (e.g. `../tdd/SKILL.md`) must resolve on disk.
        for m in BACKTICK_PARENT_RE.finditer(body):
            raw = m.group(1).rstrip(",;)")
            if "<" in raw or ">" in raw or "*" in raw or "..." in raw:
                continue
            if raw.endswith(".") and not raw.endswith(".md"):
                raw = raw[:-1]
            resolved = (f.parent / raw).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: backticked path {raw!r} does not exist")

        if "disable-model-invocation" in meta and not isinstance(
            meta["disable-model-invocation"], bool
        ):
            errors.append(f"{rel}: disable-model-invocation must be true or false")

    # Cross-skill Skill-tool calls cannot target manual-only skills.
    for key, (meta, parent, rel) in meta_by_name.items():
        text = (parent / "SKILL.md").read_text(encoding="utf-8")
        for m in SKILL_CALL_RE.finditer(text):
            target = m.group(1)
            if target not in meta_by_name:
                warnings.append(
                    f"{rel}: Skill tool call to "
                    f"{target!r} which is not in this repo (ok only if built-in or external)"
                )
                continue
            tmeta, _, _ = meta_by_name[target]
            if tmeta.get("disable-model-invocation") is True:
                errors.append(
                    f"{rel}: calls Skill tool with {target!r}, which has "
                    "disable-model-invocation: true (make target model-invocable or instruct user to type it)"
                )

    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)", file=sys.stderr)
        return 1

    m_count = sum(
        1 for meta, _, _ in meta_by_name.values() if meta.get("disable-model-invocation") is True
    )
    print(
        f"OK: {len(files)} skills checked ({m_count} manual, {len(files) - m_count} model-invocable), "
        f"{len(warnings)} warning(s)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
