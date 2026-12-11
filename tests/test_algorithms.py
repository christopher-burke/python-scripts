"""Unit tests for pure-Python algorithm and utility modules."""

from itertools import islice

import pytest

from cb_scripts.cipher.rotational_cipher import apply_cipher, create_cipher
from cb_scripts.collatz_conjecture import collatz_conjecture
from cb_scripts.fibonacci import fibonacci, fibonacci_gen
from cb_scripts.isogram import isogram
from cb_scripts.isomorphic import isomorphic
from cb_scripts.leap_year import leap_year
from cb_scripts.prime_factorization import prime_factorization
from cb_scripts.qb_rating import Nfl_Qb_Rating
from cb_scripts.sorting.bubble_sort import bubble_sort
from cb_scripts.sorting.insertion_sort import insertion_sort
from cb_scripts.sorting.merge_sort import merge_sort


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("lumberjacks", True),
        ("six-year-old", True),
        ("isograms", False),
        ("Alphabet", False),
    ],
)
def test_isogram(word, expected):
    assert isogram(word) is expected


@pytest.mark.parametrize(
    ("s1", "s2", "expected"),
    [
        ("egg", "odd", True),
        ("paper", "title", True),
        ("foo", "bar", False),
    ],
)
def test_isomorphic(s1, s2, expected):
    assert isomorphic(s1, s2) is expected


def test_fibonacci_and_generator():
    assert [fibonacci(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert list(islice(fibonacci_gen(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
    with pytest.raises(ValueError):
        fibonacci(-1)
    with pytest.raises(TypeError):
        fibonacci("5")


@pytest.mark.parametrize(
    ("year", "expected"),
    [
        (2000, "2000 is a leap year."),
        (2024, "2024 is a leap year."),
        (1900, "1900 is not a leap year."),
        (2025, "2025 is not a leap year."),
    ],
)
def test_leap_year(year, expected):
    assert leap_year(year) == expected


def test_collatz_conjecture():
    assert collatz_conjecture(1) == 0
    assert collatz_conjecture(6) == 8
    assert collatz_conjecture(27) == 111


def test_rotational_cipher():
    assert apply_cipher("omg", create_cipher(5)) == "trl"
    assert apply_cipher("AbC", create_cipher(0)) == "AbC"
    assert apply_cipher("Awesome", create_cipher(26)) == "Awesome"
    rot13 = create_cipher(13)
    sample = "Pack my box with five dozen liquor jugs."
    encoded = apply_cipher(sample, rot13)
    assert encoded == "Cnpx zl obk jvgu svir qbmra yvdhbe whtf."
    assert apply_cipher(encoded, rot13) == sample
    with pytest.raises(ValueError):
        create_cipher(27)


@pytest.mark.parametrize("sort_fn", [bubble_sort, insertion_sort, merge_sort])
def test_sorting_algorithms(sort_fn):
    assert sort_fn([15, 30, 21, 44, 11]) == [11, 15, 21, 30, 44]
    assert sort_fn([]) == []
    assert sort_fn([1]) == [1]


def test_qb_rating():
    steve_young_1994 = Nfl_Qb_Rating(324, 461, 3969, 35, 10)
    assert steve_young_1994.qb_rating() == "112.8"
    assert steve_young_1994.stat("TDS") == 35
    assert steve_young_1994.stat("unknown") == "Unknown stat not found."


def test_prime_factorization():
    assert prime_factorization(28) == {2, 7}
    assert prime_factorization(30) == {2, 3, 5}
