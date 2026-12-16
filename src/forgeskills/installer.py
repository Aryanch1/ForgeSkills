"""Install bundled skills into a project and scaffold new ones."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

from .catalog import Skill, discover, find

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def install(name: str, dest: Path, root: Path | None = None,
            force: bool = False) -> Path:
    skill = find(name, root)
    if skill is None:
        known = ", ".join(s.name for s in discover(root)) or "none"
        raise LookupError(f"unknown skill '{name}'. Available: {known}")
    target = dest / skill.name
    if target.exists() and not force:
        raise FileExistsError(f"{target} already exists; pass force to replace it")
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(skill.path.parent, target)
    return target


def install_all(dest: Path, root: Path | None = None,
                force: bool = False) -> list[Path]:
    return [install(s.name, dest, root=root, force=force) for s in discover(root)]


def scaffold(name: str, description: str, dest: Path) -> Path:
    if not NAME_PATTERN.match(name):
        raise ValueError("skill name must be lowercase words joined by single hyphens")
    if not description.strip():
        raise ValueError("skill description must not be empty")
    folder = dest / name
    if folder.exists():
        raise FileExistsError(f"{folder} already exists")
    folder.mkdir(parents=True)
    title = name.replace("-", " ").title()
    content = (
        "---\n"
        f"name: {name}\n"
        f"description: {description.strip()}\n"
        "---\n\n"
        f"# {title}\n\n"
        "## When to use this\n\n"
        "Describe the situation that should trigger this skill.\n\n"
        "## Steps\n\n"
        "1. State the goal in one sentence before touching anything.\n"
        "2. Work in small steps and check the result after each one.\n"
        "3. Finish by reporting what changed and how it was verified.\n\n"
        "## Done means\n\n"
        "The outcome is verified, not assumed.\n"
    )
    skill_file = folder / "SKILL.md"
    skill_file.write_text(content, encoding="utf-8")
    return skill_file
