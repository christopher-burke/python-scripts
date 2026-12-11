"""CLI entry points for cb_scripts."""

from __future__ import annotations

import argparse
import time
from collections.abc import Sequence
from datetime import datetime
from functools import partial


def action_verb() -> None:
    """Print a random action verb."""
    from cb_scripts.action_verb import action_verb as get_action_verb

    print(get_action_verb())


def breathe() -> None:
    """Run the rhythmic breathing loop until interrupted."""
    from cb_scripts.breathe import breathe as run_breathe

    try:
        while True:
            run_breathe()
    except KeyboardInterrupt:
        print("\nThank you")


def clipboardhistory() -> None:
    """Log clipboard changes to ~/clipboard_history.json."""
    from cb_scripts.clipboard_history import main

    main()


def greet() -> None:
    """Print a time-of-day greeting."""
    from cb_scripts.salutation import main

    print(main(datetime.now().hour))


def hourchime(argv: Sequence[str] | None = None) -> None:
    """Play a sound file every hour."""
    import schedule

    from cb_scripts.hour_chime import alert

    parser = argparse.ArgumentParser(
        prog="hourchime",
        description="Play a sound file every hour.",
    )
    parser.add_argument("sound_file", help="Path to the sound file to play.")
    parser.add_argument(
        "--at",
        default=":00",
        help="Minute within the hour to play the chime (default: ':00').",
    )
    args = parser.parse_args(argv)

    job = partial(alert, args.sound_file)
    schedule.every().hour.at(args.at).do(job_func=job)

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        return


def next_action() -> None:
    """Print a randomly suggested next action."""
    from cb_scripts.what_next import WhatNextAction

    print(next(WhatNextAction().one()))


def programming_quote() -> None:
    """Fetch and print a random programming quote."""
    from cb_scripts.programming_quotes import main

    print(main())


def randompw(argv: Sequence[str] | None = None) -> None:
    """Generate and print a random password."""
    from cb_scripts.random_password_gen import RandomPassword

    parser = argparse.ArgumentParser(
        prog="randompw",
        description="Generate a random password.",
    )
    parser.add_argument(
        "length",
        nargs="?",
        type=int,
        default=20,
        help="Password length (default: 20).",
    )
    args = parser.parse_args(argv)

    print(RandomPassword(args.length).password_gen())
