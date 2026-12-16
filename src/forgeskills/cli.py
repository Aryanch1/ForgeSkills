"""Command line interface for ForgeSkills."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .catalog import bundled_root, discover, find, search
from .installer import install, install_all, scaffold
from .validator import validate_tree

DEFAULT_DEST = Path(".agents") / "skills"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="forgeskills",
        description="List, search, install, validate and scaffold small engineering skills for coding agents.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List every bundled skill")

    show = sub.add_parser("show", help="Print one skill in full")
    show.add_argument("name")

    find_cmd = sub.add_parser("search", help="Search skills by keyword")
    find_cmd.add_argument("query", nargs="+")

    install_cmd = sub.add_parser("install", help="Copy skills into a project")
    install_cmd.add_argument("names", nargs="*", help="Skill names, or omit with --all")
    install_cmd.add_argument("--all", action="store_true", help="Install every bundled skill")
    install_cmd.add_argument("--dest", type=Path, default=DEFAULT_DEST)
    install_cmd.add_argument("--force", action="store_true", help="Replace existing folders")

    validate = sub.add_parser("validate", help="Check skill folders for problems")
    validate.add_argument("path", nargs="?", type=Path, default=None,
                          help="Folder or SKILL.md to check; defaults to the bundled skills")

    new = sub.add_parser("new", help="Scaffold a fresh skill")
    new.add_argument("name")
    new.add_argument("--description", required=True)
    new.add_argument("--dest", type=Path, default=DEFAULT_DEST)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "list":
            for skill in discover():
                print(f"{skill.name} [{skill.category}] {skill.description}")
            return 0
        if args.command == "show":
            skill = find(args.name)
            if skill is None:
                print(f"unknown skill '{args.name}'", file=sys.stderr)
                return 1
            print(skill.path.read_text(encoding="utf-8"))
            return 0
        if args.command == "search":
            hits = search(" ".join(args.query))
            for skill in hits:
                print(f"{skill.name} [{skill.category}] {skill.description}")
            if not hits:
                print("no skills matched")
            return 0
        if args.command == "install":
            if args.all:
                targets = install_all(args.dest, force=args.force)
            elif args.names:
                targets = [install(n, args.dest, force=args.force) for n in args.names]
            else:
                print("name at least one skill or pass --all", file=sys.stderr)
                return 2
            for target in targets:
                print(f"installed {target}")
            return 0
        if args.command == "validate":
            root = args.path or bundled_root()
            problems = validate_tree(root)
            if problems:
                for problem in problems:
                    print(problem)
                return 1
            print(f"all skills under {root} are valid")
            return 0
        if args.command == "new":
            created = scaffold(args.name, args.description, args.dest)
            print(f"created {created}")
            return 0
    except (LookupError, FileExistsError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
