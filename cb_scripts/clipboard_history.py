#!/usr/bin/env python3

"""Clipboard History.

Create a file that logs the text copied to the clipboard.
"""

from __future__ import annotations

import json
import pathlib
import time
from collections import namedtuple
from datetime import datetime

import pyperclip

CopiedItem = namedtuple("CopiedItem", ["text", "date", "time"])


def write(
    item: CopiedItem,
    history_file: pathlib.Path | None = None,
) -> None:
    """Append a copied item to the JSON clipboard history file."""
    clipboard_history_file = (
        history_file
        if history_file is not None
        else pathlib.Path.home() / "clipboard_history.json"
    )
    items: list[dict[str, str]] = []
    if clipboard_history_file.exists():
        content = clipboard_history_file.read_text(encoding="utf-8").strip()
        if content:
            items = json.loads(content)
    items.append(item._asdict())
    clipboard_history_file.write_text(
        json.dumps(items, indent=4),
        encoding="utf-8",
    )


def main() -> None:
    """Clipboard History main function."""
    copy_value = ""
    try:
        while True:
            new_value = pyperclip.paste()
            if new_value != copy_value:
                copy_value = new_value
                now = datetime.now()
                cp = CopiedItem(
                    text=copy_value,
                    date=now.date().strftime("%Y-%m-%d"),
                    time=now.time().strftime("%I:%M:%S%p"),
                )
                write(cp)
            time.sleep(0.1)
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
