#!/usr/bin/env python3

"""Bingo Drum class."""

from random import shuffle

from cb_scripts.nameo.ball import bingo_balls


def bingo_drum():
    """Bingo Drum, shuffled."""
    drum = [ball for ball in bingo_balls()]
    for _ in range(100):
        shuffle(drum)
    return drum
