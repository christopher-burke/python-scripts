"""CLI entry points for cb_scripts."""

from __future__ import annotations

import argparse
import time
from collections.abc import Sequence
from datetime import datetime
from functools import partial
from importlib.metadata import PackageNotFoundError, version


def _package_version() -> str:
    try:
        return version("cb_scripts")
    except PackageNotFoundError:
        return "0.1.0"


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
    from cb_scripts.clipboard_history import main as run_clipboard_history

    run_clipboard_history()


def greet() -> None:
    """Print a time-of-day greeting."""
    from cb_scripts.salutation import main as run_salutation

    print(run_salutation(datetime.now().hour))


def _run_hourchime(sound_file: str, at: str) -> None:
    import schedule

    from cb_scripts.hour_chime import alert

    job = partial(alert, sound_file)
    schedule.every().hour.at(at).do(job_func=job)

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        return


def hourchime(argv: Sequence[str] | None = None) -> None:
    """Play a sound file every hour."""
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
    _run_hourchime(args.sound_file, args.at)


def next_action() -> None:
    """Print a randomly suggested next action."""
    from cb_scripts.what_next import WhatNextAction

    print(next(WhatNextAction().one()))


def programming_quote() -> None:
    """Fetch and print a random programming quote."""
    from cb_scripts.programming_quotes import main as run_programming_quotes

    print(run_programming_quotes())


def _run_randompw(length: int) -> None:
    from cb_scripts.random_password_gen import RandomPassword

    print(RandomPassword(length).password_gen())


def randompw(argv: Sequence[str] | None = None) -> None:
    """Generate and print a random password."""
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
    _run_randompw(args.length)


def build_parser() -> argparse.ArgumentParser:
    """Build the umbrella cb-scripts argument parser."""
    parser = argparse.ArgumentParser(
        prog="cb-scripts",
        description="Collection of Python CLI utilities.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {_package_version()}",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_action_verb = subparsers.add_parser(
        "action-verb",
        aliases=["action_verb"],
        help="Print a random action verb.",
    )
    p_action_verb.set_defaults(func=lambda _args: action_verb())

    p_breathe = subparsers.add_parser(
        "breathe",
        help="Run the rhythmic breathing loop until interrupted.",
    )
    p_breathe.set_defaults(func=lambda _args: breathe())

    p_clip = subparsers.add_parser(
        "clipboardhistory",
        help="Log clipboard changes to ~/clipboard_history.json.",
    )
    p_clip.set_defaults(func=lambda _args: clipboardhistory())

    p_greet = subparsers.add_parser(
        "greet",
        help="Print a time-of-day greeting.",
    )
    p_greet.set_defaults(func=lambda _args: greet())

    p_chime = subparsers.add_parser(
        "hourchime",
        help="Play a sound file every hour.",
    )
    p_chime.add_argument("sound_file", help="Path to the sound file to play.")
    p_chime.add_argument(
        "--at",
        default=":00",
        help="Minute within the hour to play the chime (default: ':00').",
    )
    p_chime.set_defaults(func=lambda args: _run_hourchime(args.sound_file, args.at))

    p_next = subparsers.add_parser(
        "next-action",
        aliases=["next_action"],
        help="Print a randomly suggested next action.",
    )
    p_next.set_defaults(func=lambda _args: next_action())

    p_quote = subparsers.add_parser(
        "programming-quote",
        aliases=["programming_quote"],
        help="Fetch and print a random programming quote.",
    )
    p_quote.set_defaults(func=lambda _args: programming_quote())

    p_pw = subparsers.add_parser(
        "randompw",
        help="Generate and print a random password.",
    )
    p_pw.add_argument(
        "length",
        nargs="?",
        type=int,
        default=20,
        help="Password length (default: 20).",
    )
    p_pw.set_defaults(func=lambda args: _run_randompw(args.length))

    return parser


def main(argv: Sequence[str] | None = None) -> None:
    """Entry point for the umbrella cb-scripts CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
