#!/usr/bin/env python3

"""Generate the README.md file for the repo."""

from __future__ import annotations

import argparse
import ast
import subprocess
import sys
from collections.abc import Sequence
from functools import partial
from pathlib import Path


def load_template():
    """Load the README Jinja2 template."""
    from jinja2 import Environment, FileSystemLoader

    template_dir = Path(__file__).resolve().parent / "data" / "templates"
    file_loader = FileSystemLoader(template_dir)
    env = Environment(loader=file_loader, keep_trailing_newline=True)
    return env.get_template("readme_template.md")


def tracked_files() -> set[str]:
    """Return the set of git-tracked file paths in the repository."""
    result = subprocess.run(
        ["git", "ls-files"],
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


def render_readme(base_path: Path | None = None) -> str:
    """Render README.md content from tracked Python scripts."""
    root = base_path or Path.cwd()
    files = tracked_files()
    script_paths = sorted(
        i for i in search_dir(root, root, files, ".py") if not i.startswith("tests/")
    )
    scripts = list(map(partial(process, root), script_paths))

    for script in scripts:
        script["display"] = script["name"].replace("_", r"\_")

    template = load_template()
    return str(template.render(scripts=scripts))


def write_readme(scripts: list[dict[str, str]]) -> None:
    """Render and write README.md."""
    template = load_template()
    Path("README.md").write_text(template.render(scripts=scripts), encoding="utf-8")


def main(argv: Sequence[str] | None = None) -> None:
    """Create or verify README.md from tracked Python scripts."""
    parser = argparse.ArgumentParser(
        prog="python -m cb_scripts.readme",
        description="Generate or verify README.md from tracked Python scripts.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check that README.md is up to date without modifying it.",
    )
    args = parser.parse_args(argv)

    rendered = render_readme(Path.cwd())
    readme_path = Path("README.md")

    if args.check:
        current = (
            readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""
        )
        if current != rendered:
            print(
                "README.md is out of date. Run 'python -m cb_scripts.readme' to update it.",
                file=sys.stderr,
            )
            raise SystemExit(1)
        return

    readme_path.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
