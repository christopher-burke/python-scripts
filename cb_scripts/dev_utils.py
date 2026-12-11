#!/usr/bin/env python3

"""Collection of Utilities."""

from __future__ import annotations

import logging
import shlex
import subprocess
from datetime import datetime

logging.basicConfig(level=logging.ERROR)


def say(phrase: str, time: bool = True) -> subprocess.Popen[bytes]:
    """Say the time and phrase, using the macOS 'say' command."""
    if time:
        now = datetime.now().strftime("%I:%M %p")
        message = f"It's {now}! {phrase}"
    else:
        message = phrase
    command = ["say", message]
    logging.debug(command)
    return subprocess.Popen(command, stdout=subprocess.PIPE)


def shell(*args: str) -> bytes:
    """Execute a command without shell=True and return stdout."""
    if len(args) == 1:
        command = shlex.split(args[0])
    else:
        command = list(args)
    logging.debug(command)
    result = subprocess.run(command, capture_output=True, check=False)
    return result.stdout


def python_gitignore(timeout: float = 10.0) -> None:
    """Create the latest gitignore file for Python from GitHub."""
    import requests

    url = "https://raw.githubusercontent.com/github/gitignore/master/Python.gitignore"
    r = requests.get(url, timeout=timeout)
    r.raise_for_status()
    with open("Python.gitignore", "wb") as f:
        f.write(r.content)
