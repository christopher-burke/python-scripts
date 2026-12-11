#!/usr/bin/env python3

"""Get the numbers for the superbowl box pools."""

from random import shuffle


def generate_box_numbers() -> list[int]:
    """Return digits 0-9 in a random order."""
    numbers = list(range(10))
    shuffle(numbers)
    return numbers


if __name__ == "__main__":
    team1 = input("Who is the home team? ")
    team2 = input("Who is the away team? ")

    teams = {"home": team1, "away": team2}

    away = generate_box_numbers()
    home = generate_box_numbers()

    home_nums = " ".join(map(str, home))
    away_nums = " ".join(map(str, away))

    print(f"{teams['home']} \tnumbers are: {home_nums}")
    print(f"{teams['away']} \tnumbers are: {away_nums}")
