#!/usr/bin/env python3

"""Play sound file at the top of every hour.

Full path to sound file.

Requires:
schedule package: https://github.com/dbader/schedule
"""

from __future__ import annotations

import subprocess
import sys
import time
from functools import partial
from pathlib import Path

import schedule


def alert(sound: str | Path) -> bytes:
    """Play the sound file using the macOS afplay command."""
    result = subprocess.run(
        ["afplay", str(sound)],
        capture_output=True,
        check=False,
    )
    return result.stdout


if __name__ == "__main__":
    sound_file = sys.argv[1]
    job = partial(alert, sound_file)
    schedule.every().hour.at(":00").do(job_func=job)

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        pass
