#!/usr/bin/env python3
"""Bump the project VERSION file and keep pyproject.toml in sync.

Version format is MAJOR.MINOR.PATCH.

    major  -> MAJOR+1, MINOR=0, PATCH=0   (breaking or major change)
    fix    -> PATCH+1                     (bug fix)
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from pathlib import Path

VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
PROJECT_SECTION_RE = re.compile(r"(?ms)^\[project\]\s*(.*?)(?=^\[|\Z)")


def read_version(root: Path) -> tuple[int, int, int] | None:
    path = root / "VERSION"
    if not path.exists():
        return None
    raw = path.read_text(encoding="utf-8").strip()
    match = VERSION_RE.match(raw)
    if not match:
        raise SystemExit(
            f"error: {path} contains {raw!r}; expected MAJOR.MINOR.PATCH"
        )
    return tuple(int(part) for part in match.groups())


def bump(version: tuple[int, int, int], kind: str) -> tuple[int, int, int]:
    major, minor, patch = version
    if kind == "major":
        return major + 1, 0, 0
    return major, minor, patch + 1


def sync_pyproject(root: Path, version: str) -> bool:
    """Update [project] version when pyproject.toml exists with a static version."""
    path = root / "pyproject.toml"
    if not path.exists():
        return False
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        raise SystemExit(f"error: cannot parse {path}: {exc}") from exc
    project = data.get("project")
    if not isinstance(project, dict) or "version" not in project:
        return False

    text = path.read_text(encoding="utf-8")
    section = PROJECT_SECTION_RE.search(text)
    if section is None:
        return False
    updated, count = re.subn(
        r'(?m)^version\s*=\s*"[^"]*"',
        f'version = "{version}"',
        section.group(0),
        count=1,
    )
    if count == 0:
        return False
    path.write_text(
        text[: section.start()] + updated + text[section.end() :], encoding="utf-8"
    )
    return True


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("kind", choices=("major", "fix"), help="bump kind")
    parser.add_argument(
        "--root",
        default=".",
        help="project root containing VERSION (default: current directory)",
    )
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.is_dir():
        raise SystemExit(f"error: {root} is not a directory")

    current = read_version(root)
    base = current if current is not None else (0, 0, 0)
    new = bump(base, args.kind)
    new_version = ".".join(str(part) for part in new)

    (root / "VERSION").write_text(new_version + "\n", encoding="utf-8")
    synced = sync_pyproject(root, new_version)

    old_display = ".".join(str(part) for part in base)
    action = "initialized" if current is None else "bumped"
    print(f"VERSION {action}: {old_display} -> {new_version} ({args.kind})")
    if synced:
        print(f"pyproject.toml [project] version -> {new_version}")
        print("note: run `uv lock` so uv.lock records the new project version")
    elif (root / "pyproject.toml").exists():
        print("pyproject.toml [project] version not changed (missing or dynamic)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
