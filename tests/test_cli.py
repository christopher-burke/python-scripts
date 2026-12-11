"""Tests for CLI entry points in cb_scripts.cli."""

from __future__ import annotations

from datetime import datetime
from unittest import mock

import pytest

from cb_scripts import cli


def test_action_verb_prints_non_empty_verb(capsys: pytest.CaptureFixture[str]) -> None:
    cli.action_verb()
    output = capsys.readouterr().out.strip()
    assert output


def test_breathe_handles_keyboard_interrupt(capsys: pytest.CaptureFixture[str]) -> None:
    with mock.patch("cb_scripts.breathe.breathe", side_effect=KeyboardInterrupt):
        cli.breathe()
    assert "Thank you" in capsys.readouterr().out


def test_clipboardhistory_delegates_to_main() -> None:
    with mock.patch("cb_scripts.clipboard_history.main") as mock_main:
        cli.clipboardhistory()
    mock_main.assert_called_once_with()


@pytest.mark.parametrize(
    ("hour", "expected"),
    [
        (9, "Good Morning"),
        (14, "Good Afternoon"),
        (20, "Good Evening"),
    ],
)
def test_greet_prints_time_appropriate_salutation(
    hour: int,
    expected: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fake_now = datetime(2026, 1, 1, hour, 0, 0)
    with mock.patch("cb_scripts.cli.datetime") as mock_dt:
        mock_dt.now.return_value = fake_now
        cli.greet()
    assert capsys.readouterr().out.strip() == expected


def test_hourchime_schedules_and_exits_on_interrupt() -> None:
    mock_schedule = mock.MagicMock()
    mock_schedule.run_pending.side_effect = KeyboardInterrupt
    with (
        mock.patch.dict("sys.modules", {"schedule": mock_schedule}),
        mock.patch("cb_scripts.cli.time.sleep"),
    ):
        cli.hourchime(["chime.wav", "--at", ":15"])
    mock_schedule.every.return_value.hour.at.assert_called_once_with(":15")
    mock_schedule.every.return_value.hour.at.return_value.do.assert_called_once()


def test_hourchime_requires_sound_file() -> None:
    mock_schedule = mock.MagicMock()
    with (
        mock.patch.dict("sys.modules", {"schedule": mock_schedule}),
        pytest.raises(SystemExit),
    ):
        cli.hourchime([])


def test_next_action_prints_suggestion(capsys: pytest.CaptureFixture[str]) -> None:
    cli.next_action()
    output = capsys.readouterr().out.strip()
    assert output.startswith("You could ")
    assert output.endswith(".")


def test_programming_quote_prints_quote(capsys: pytest.CaptureFixture[str]) -> None:
    with mock.patch(
        "cb_scripts.programming_quotes.main",
        return_value="Talk is cheap. Show me the code.",
    ):
        cli.programming_quote()
    assert capsys.readouterr().out.strip() == "Talk is cheap. Show me the code."


def test_randompw_default_and_custom_length(capsys: pytest.CaptureFixture[str]) -> None:
    cli.randompw([])
    default_pw = capsys.readouterr().out.rstrip("\n")
    assert len(default_pw) == 20

    cli.randompw(["12"])
    custom_pw = capsys.readouterr().out.rstrip("\n")
    assert len(custom_pw) == 12


def test_randompw_invalid_length_exits() -> None:
    with pytest.raises(SystemExit):
        cli.randompw(["not-a-number"])


def test_umbrella_cli_dispatches_subcommands(
    capsys: pytest.CaptureFixture[str],
) -> None:
    cli.main(["action-verb"])
    assert capsys.readouterr().out.strip()

    cli.main(["action_verb"])
    assert capsys.readouterr().out.strip()

    cli.main(["next-action"])
    assert capsys.readouterr().out.strip().startswith("You could ")

    cli.main(["randompw", "10"])
    assert len(capsys.readouterr().out.rstrip("\n")) == 10

    with mock.patch("cb_scripts.cli._run_hourchime") as mock_chime:
        cli.main(["hourchime", "ding.wav", "--at", ":30"])
    mock_chime.assert_called_once_with("ding.wav", ":30")


def test_umbrella_cli_version_and_missing_subcommand(
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(SystemExit) as exc_info:
        cli.main(["--version"])
    assert exc_info.value.code == 0
    assert "cb-scripts" in capsys.readouterr().out

    with pytest.raises(SystemExit) as missing_exc:
        cli.main([])
    assert missing_exc.value.code != 0


def test_umbrella_cli_group1_generators(capsys: pytest.CaptureFixture[str]) -> None:
    cli.main(["wordle-starter"])
    word = capsys.readouterr().out.strip()
    assert len(word) == 5
    assert word.isalpha()

    cli.main(["random-name", "--count", "3"])
    names = capsys.readouterr().out.strip().splitlines()
    assert len(names) == 3
    assert all(len(name.split()) >= 2 for name in names)

    cli.main(["stpatty"])
    blessing = capsys.readouterr().out.strip()
    assert "Happy St.Patrick's Day" in blessing

    cli.main(["roll-dice", "--sides", "20", "--count", "4"])
    rolls = [int(x) for x in capsys.readouterr().out.strip().splitlines()]
    assert len(rolls) == 4
    assert all(1 <= r <= 20 for r in rolls)

    cli.main(["coin-flip"])
    assert capsys.readouterr().out.strip() in {"HEADS", "TAILS"}

    cli.main(["coin-flip", "5"])
    multi = capsys.readouterr().out.strip()
    assert "HEADS:" in multi and "TAILS:" in multi


@pytest.mark.parametrize(
    "argv",
    [
        ["random-name", "--count", "0"],
        ["roll-dice", "--sides", "0"],
        ["roll-dice", "--count", "-1"],
        ["coin-flip", "0"],
    ],
)
def test_umbrella_cli_group1_rejects_non_positive_counts(argv: list[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        cli.main(argv)
    assert exc_info.value.code != 0
