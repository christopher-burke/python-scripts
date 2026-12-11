"""Regression tests for fixed Python 3 runtime and safety bugs."""

from __future__ import annotations

import subprocess
from unittest import mock

from cb_scripts import dev_utils, sitstand, timetogo
from cb_scripts.baseball.pitcher import Pitcher
from cb_scripts.baseball.player import Player
from cb_scripts.superbowl_numbers import generate_box_numbers
from cb_scripts.two_sum import two_sums, two_sums_brute_force


def test_two_sum_does_not_reuse_same_index() -> None:
    assert two_sums([3, 2, 4], 6) == "[1, 2]"
    assert two_sums_brute_force([3, 2, 4], 6) == "[1, 2]"
    assert two_sums([3, 3], 6) == "[0, 1]"
    assert two_sums_brute_force([3, 3], 6) == "[0, 1]"
    assert two_sums_brute_force([1, 2, 3], 99) == "No two sum solution"


def test_superbowl_generate_box_numbers_returns_permutation() -> None:
    nums = generate_box_numbers()
    assert sorted(nums) == list(range(10))


def test_pitcher_subclasses_player() -> None:
    assert issubclass(Pitcher, Player)


def test_dev_utils_say_invokes_popen_for_both_time_modes() -> None:
    with mock.patch("cb_scripts.dev_utils.subprocess.Popen") as mock_popen:
        dev_utils.say("Hello", time=True)
        dev_utils.say("Hello", time=False)

    assert mock_popen.call_count == 2
    first_args, first_kwargs = mock_popen.call_args_list[0]
    assert first_args[0][0] == "say"
    assert "Hello" in first_args[0][1]
    assert "shell" not in first_kwargs

    second_args, second_kwargs = mock_popen.call_args_list[1]
    assert second_args[0] == ["say", "Hello"]
    assert "shell" not in second_kwargs


def test_dev_utils_shell_avoids_shell_true() -> None:
    fake_result = mock.MagicMock(stdout=b"ok\n")
    with mock.patch(
        "cb_scripts.dev_utils.subprocess.run", return_value=fake_result
    ) as mock_run:
        output = dev_utils.shell("echo hello")

    mock_run.assert_called_once_with(
        ["echo", "hello"],
        capture_output=True,
        check=False,
    )
    assert output == b"ok\n"


def test_sitstand_and_timetogo_say_avoid_shell_true() -> None:
    with mock.patch("cb_scripts.sitstand.Popen") as mock_sit:
        sitstand.say("Stand up")
    sit_args, sit_kwargs = mock_sit.call_args
    assert sit_args[0][0] == "say"
    assert "Stand up" in sit_args[0][1]
    assert sit_kwargs == {"stdout": subprocess.PIPE}

    with mock.patch("cb_scripts.timetogo.Popen") as mock_go:
        timetogo.say("Time to go")
    go_args, go_kwargs = mock_go.call_args
    assert go_args[0][0] == "say"
    assert "Time to go" in go_args[0][1]
    assert go_kwargs == {"stdout": subprocess.PIPE}
