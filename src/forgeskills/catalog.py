"""Discover and read skills bundled with ForgeSkills or stored on disk."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.DOTALL)


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    category: str
    path: Path
    body: str


def bundled_root() -> Path:
    """Return the skills directory shipped beside the source tree."""
    here = Path(__file__).resolve()
    for parent in here.parents:
        candidate = parent / "skills"
        if candidate.is_dir() and any(candidate.rglob("SKILL.md")):
            return candidate
    return here.parent / "skills"


def parse_skill(path: Path, category: str = "") -> Skill:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError(f"{path}: missing frontmatter block")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"').strip("'")
    name = fields.get("name", "")
    description = fields.get("description", "")
    if not name or not description:
        raise ValueError(f"{path}: frontmatter needs name and description")
    return Skill(name=name, description=description, category=category,
                 path=path, body=match.group(2).strip())


def discover(root: Path | None = None) -> list[Skill]:
    root = root or bundled_root()
    skills: list[Skill] = []
    if not root.is_dir():
        return skills
    for skill_file in sorted(root.rglob("SKILL.md")):
        rel = skill_file.relative_to(root)
        category = rel.parts[0] if len(rel.parts) > 2 else "general"
        skills.append(parse_skill(skill_file, category=category))
    return sorted(skills, key=lambda s: (s.category, s.name))


def find(name: str, root: Path | None = None) -> Skill | None:
    wanted = name.strip().lower()
    for skill in discover(root):
        if skill.name.lower() == wanted:
            return skill
    return None


def search(query: str, root: Path | None = None) -> list[Skill]:
    terms = [t for t in re.split(r"\W+", query.lower()) if t]
    if not terms:
        return discover(root)
    hits = []
    for skill in discover(root):
        haystack = f"{skill.name} {skill.category} {skill.description} {skill.body}".lower()
        if all(term in haystack for term in terms):
            hits.append(skill)
    return hits
