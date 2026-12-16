"""Validate skill folders so agents can load them reliably."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .catalog import FRONTMATTER
from .installer import NAME_PATTERN

MAX_DESCRIPTION = 300


@dataclass(frozen=True)
class Problem:
    path: Path
    message: str

    def __str__(self) -> str:
        return f"{self.path}: {self.message}"


def validate_file(path: Path) -> list[Problem]:
    problems: list[Problem] = []
    if not path.is_file():
        return [Problem(path, "file does not exist")]
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        return [Problem(path, "missing frontmatter block")]
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"').strip("'")
    name = fields.get("name", "")
    description = fields.get("description", "")
    if not name:
        problems.append(Problem(path, "frontmatter is missing name"))
    elif not NAME_PATTERN.match(name):
        problems.append(Problem(path, f"name '{name}' must be lowercase words joined by hyphens"))
    elif path.parent.name != name:
        problems.append(Problem(path, f"folder '{path.parent.name}' should match name '{name}'"))
    if not description:
        problems.append(Problem(path, "frontmatter is missing description"))
    elif len(description) > MAX_DESCRIPTION:
        problems.append(Problem(path, f"description is {len(description)} characters; keep it under {MAX_DESCRIPTION}"))
    body = match.group(2).strip()
    if not body:
        problems.append(Problem(path, "skill body is empty"))
    elif not re.search(r"^#\s+\S", body, re.MULTILINE):
        problems.append(Problem(path, "skill body needs a top level heading"))
    return problems


def validate_tree(root: Path) -> list[Problem]:
    if root.is_file():
        return validate_file(root)
    files = sorted(root.rglob("SKILL.md")) if root.is_dir() else []
    if not files:
        return [Problem(root, "no SKILL.md files found")]
    problems: list[Problem] = []
    seen: dict[str, Path] = {}
    for skill_file in files:
        problems.extend(validate_file(skill_file))
        text = skill_file.read_text(encoding="utf-8")
        match = FRONTMATTER.match(text)
        if match:
            for line in match.group(1).splitlines():
                if line.startswith("name:"):
                    name = line.split(":", 1)[1].strip()
                    if name in seen:
                        problems.append(Problem(skill_file, f"duplicate skill name '{name}' also in {seen[name]}"))
                    seen[name] = skill_file
    return problems
