#!/usr/bin/python

"""Get the numbers for the superbowl box pools."""

from random import shuffle

if __name__ == "__main__":
    team1 = input("Who is the home team? ")
    team2 = input("Who is the away team? ")

    teams = {"home": team1, "away": team2}

    away = range(0, 10)
    home = range(0, 10)

    shuffle(away)
    shuffle(home)

    home_nums = " ".join(map(str, home))
    away_nums = " ".join(map(str, away))

    print(f"{teams['home']} \tnumbers are: {' '.join(home_nums)}")
    print(f"{teams['away']} \tnumbers are: {' '.join(away_nums)}")
