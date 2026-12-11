# Python Scripts

[![CI](https://github.com/christopher-burke/python-scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/christopher-burke/python-scripts/actions/workflows/ci.yml)

These are Python scripts I have created, modified, or used. Some scripts are for fun, while others have practical use in day-to-day workflows.

## Installation

Requires Python 3.10+.

```bash
# Install the package and CLI commands
pip install .

# Or install in editable mode with dev tools (pytest, ruff, mypy)
pip install -e ".[dev]"
```

Optional extras are available for specialized scripts: `readme`, `web`, `images`.

## CLI Commands

Use the unified `cb-scripts` command (`cb-scripts --help`, `cb-scripts <subcommand>`) or invoke any command directly:

| Command | Description |
| --- | --- |
| `cb-scripts <subcommand>` | Unified CLI dispatcher for all commands below (`--help`, `--version`). |
| `action_verb` | Print a random action verb. |
| `breathe` | Run a rhythmic breathing loop (`Ctrl+C` to stop). |
| `clipboardhistory` | Log clipboard changes to `~/clipboard_history.json`. |
| `greet` | Print a time-of-day greeting. |
| `hourchime <sound_file> [--at :00]` | Play a sound file every hour (macOS `afplay`). |
| `next_action` | Suggest a random next activity. |
| `programming_quote` | Fetch and print a random programming quote. |
| `randompw [length]` | Generate a cryptographically secure random password (default length: 20). |
| `cb-scripts wordle-starter` | Print a random 5-letter Wordle starter word. |
| `cb-scripts random-name [-n COUNT]` | Generate one or more random names. |
| `cb-scripts stpatty` | Print a random St. Patrick's Day blessing. |
| `cb-scripts roll-dice [-s SIDES] [-n COUNT]` | Roll one or more dice (default: 1d6). |
| `cb-scripts coin-flip [times]` | Flip a coin one or more times. |

## Development

```bash
# Optional: enable pre-commit hooks for automatic Ruff checks on commit
pre-commit install

ruff check .
ruff format --check .
mypy
pytest
python -m cb_scripts.readme --check
```

## Scripts

There {% if scripts|length == 1 %}is{% else %}are{% endif %} now {{ scripts|length }} Python file{% if scripts|length != 1 %}s{% endif %} in this repo.

| Script | DocString |
| --- | --- |
{% for x in scripts %}|<a href="./{{ x.name }}">{{ x.display }}</a>|{{ x.docstring }}|
{% endfor %}
