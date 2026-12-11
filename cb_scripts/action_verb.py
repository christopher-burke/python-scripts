#!/usr/bin/env python3

"""Action Verbs.

Pick a random action verb from data/action_verb.json.

"""

import json
import random
from pathlib import Path


def load(
    action_verb_json: str = "data/json/action_verbs.json", key: str = "ACTION_VERBS"
):
    """Load the action verbs."""
    base_dir = Path(__file__).resolve().parent
    with open(base_dir / action_verb_json, encoding="utf-8") as raw_data:
        data = json.load(raw_data)
    return data[key]


def main():
    """Pick random action verb."""
    return random.choice(load())


action_verb = main

if __name__ == "__main__":
    print(main())
