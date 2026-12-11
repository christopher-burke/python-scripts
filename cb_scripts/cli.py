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


def _positive_int(value: str) -> int:
    parsed = int(value)
    if parsed < 1:
        raise argparse.ArgumentTypeError("value must be >= 1")
    return parsed


def wordle_starter() -> None:
    """Print a random Wordle starter word."""
    from cb_scripts.wordle_starter import main as get_wordle_starter

    print(get_wordle_starter())


def _run_random_name(count: int = 1) -> None:
    from cb_scripts.random_name import main as get_random_name

    for _ in range(count):
        print(get_random_name())


def stpatty() -> None:
    """Print a random St. Patrick's Day blessing."""
    from cb_scripts.stpatty import main as get_blessing

    print(get_blessing())


def _run_roll_dice(sides: int = 6, count: int = 1) -> None:
    from cb_scripts.roll_dice import roll_dice as do_roll_dice

    for _ in range(count):
        print(do_roll_dice(sides=sides))


def _run_coin_flip(times: int = 1) -> None:
    from cb_scripts.coin_flip import main as do_coin_flip

    print(do_coin_flip(times))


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

    p_wordle = subparsers.add_parser(
        "wordle-starter",
        aliases=["wordle_starter"],
        help="Print a random Wordle starter word.",
    )
    p_wordle.set_defaults(func=lambda _args: wordle_starter())

    p_name = subparsers.add_parser(
        "random-name",
        aliases=["random_name"],
        help="Generate one or more random names.",
    )
    p_name.add_argument(
        "-n",
        "--count",
        type=_positive_int,
        default=1,
        help="Number of names to generate (default: 1).",
    )
    p_name.set_defaults(func=lambda args: _run_random_name(args.count))

    p_stpatty = subparsers.add_parser(
        "stpatty",
        help="Print a random St. Patrick's Day blessing.",
    )
    p_stpatty.set_defaults(func=lambda _args: stpatty())

    p_dice = subparsers.add_parser(
        "roll-dice",
        aliases=["roll_dice"],
        help="Roll one or more dice.",
    )
    p_dice.add_argument(
        "-s",
        "--sides",
        type=_positive_int,
        default=6,
        help="Number of sides per die (default: 6).",
    )
    p_dice.add_argument(
        "-n",
        "--count",
        type=_positive_int,
        default=1,
        help="Number of rolls (default: 1).",
    )
    p_dice.set_defaults(func=lambda args: _run_roll_dice(args.sides, args.count))

    p_coin = subparsers.add_parser(
        "coin-flip",
        aliases=["coin_flip"],
        help="Flip a coin one or more times.",
    )
    p_coin.add_argument(
        "times",
        nargs="?",
        type=_positive_int,
        default=1,
        help="Number of coin flips (default: 1).",
    )
    p_coin.set_defaults(func=lambda args: _run_coin_flip(args.times))

    return parser


def main(argv: Sequence[str] | None = None) -> None:
    """Entry point for the umbrella cb-scripts CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
