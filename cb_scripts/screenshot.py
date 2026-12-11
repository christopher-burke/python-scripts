#!/usr/bin/env python3

"""Take a Screenshot."""

from datetime import datetime

import pyscreeze


def screenshot():
    """Take a screenshot."""
    filename = f"{datetime.now()}"
    pyscreeze.screenshot(filename + ".png")


if __name__ == "__main__":
    screenshot()
