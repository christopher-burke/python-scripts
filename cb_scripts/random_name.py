#!/usr/bin/env python3


"""Random Name - Generate a random name."""

import json
from collections import OrderedDict
from pathlib import Path
from random import choice


def main():
    """Generate a random name from json files."""
    parent_dir = Path(__file__).parent / "data/json/"
    files_ = (
        parent_dir / "first_names.json",
        parent_dir / "last_names.json",
    )
    data = OrderedDict()
    for file_ in files_:
        with open(file_) as fin:
            data[file_.as_posix().partition(".")[0]] = json.load(fin)
    return " ".join([choice(data[key]).title() for key in data])


if __name__ == "__main__":
    print(main())
