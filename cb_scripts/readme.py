#!/usr/bin/env python3

"""Generate the README.md file for the repo."""

from __future__ import annotations

import ast
import subprocess
from functools import partial
from pathlib import Path

from jinja2 import Environment, FileSystemLoader


def load_template():
    """Load the README Jinja2 template."""
    template_dir = Path(__file__).resolve().parent / "data" / "templates"
    file_loader = FileSystemLoader(template_dir)
    env = Environment(loader=file_loader)
    return env.get_template("readme_template.md")


def tracked_files(branch: str = "main") -> set[str]:
    """Return the set of git-tracked file paths on the given branch."""
    result = subprocess.run(
        ["git", "ls-tree", "-r", branch, "--name-only"],
        capture_output=True,
        text=True,
        check=True,
    )
    return {line for line in result.stdout.splitlines() if line}


def get_value(value: str | None) -> str | None:
    """Get the first line of a docstring, or None if missing."""
    if value:
        return value.splitlines()[0]
    return None


def process(base_path: Path, name: str) -> dict[str, str]:
    """Extract module path and first docstring line for the README table."""
    file_path = base_path / name
    file_contents = file_path.read_text(encoding="utf-8")
    module = ast.parse(file_contents)
    docstring = ast.get_docstring(module)
    docstring_line = get_value(docstring)
    return {
        "name": name,
        "docstring": docstring_line or "No docstring provided.",
    }


def search_dir(
    directory: Path,
    basepath: Path,
    files: set[str],
    extension: str,
) -> list[str]:
    """Search directories recursively for tracked files with the given extension."""
    scripts: list[str] = []
    for path in sorted(directory.iterdir()):
        rel_path = path.relative_to(basepath).as_posix()
        if path.is_dir():
            scripts.extend(search_dir(path, basepath, files, extension))
        elif rel_path in files and path.suffix == extension:
            scripts.append(rel_path)
    return scripts


def write_readme(scripts: list[dict[str, str]]) -> None:
    """Render and write README.md."""
    template = load_template()
    Path("README.md").write_text(template.render(scripts=scripts), encoding="utf-8")


def main() -> None:
    """Create README.md from tracked Python scripts."""
    base_path = Path.cwd()
    files = tracked_files()
    script_paths = sorted(
        i
        for i in search_dir(base_path, base_path, files, ".py")
        if not i.startswith("tests/")
    )
    scripts = list(map(partial(process, base_path), script_paths))

    for script in scripts:
        script["display"] = script["name"].replace("_", r"\_")
    write_readme(scripts)


if __name__ == "__main__":
    main()
