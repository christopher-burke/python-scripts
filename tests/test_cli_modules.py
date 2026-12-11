"""Unit tests for hardened CLI modules."""

from __future__ import annotations

import json
from pathlib import Path
from unittest import mock

import pytest

from cb_scripts import action_verb, clipboard_history, hour_chime, programming_quotes
from cb_scripts.random_password_gen import ALPHABET, RandomPassword


def test_clipboard_history_write_creates_and_appends_valid_json(
    tmp_path: Path,
) -> None:
    history_file = tmp_path / "clipboard_history.json"
    first = clipboard_history.CopiedItem("hello", "2026-12-10", "10:00:00AM")
    second = clipboard_history.CopiedItem("world", "2026-12-10", "10:01:00AM")

    clipboard_history.write(first, history_file=history_file)
    clipboard_history.write(second, history_file=history_file)

    data = json.loads(history_file.read_text(encoding="utf-8"))
    assert data == [first._asdict(), second._asdict()]


def test_random_password_uses_expected_alphabet_and_validates_length() -> None:
    pw = RandomPassword(32).password_gen()
    assert len(pw) == 32
    assert all(ch in ALPHABET for ch in pw)

    assert RandomPassword(0).password_gen() == ""

    with pytest.raises(ValueError, match="non-negative"):
        RandomPassword(-1)


def test_hour_chime_alert_avoids_shell_true() -> None:
    fake_result = mock.MagicMock(stdout=b"")
    with mock.patch(
        "cb_scripts.hour_chime.subprocess.run", return_value=fake_result
    ) as mock_run:
        hour_chime.alert("/path/with spaces/chime.wav")

    mock_run.assert_called_once_with(
        ["afplay", "/path/with spaces/chime.wav"],
        capture_output=True,
        check=False,
    )


def test_programming_quotes_get_source_uses_timeout_and_checks_status() -> None:
    fake_response = mock.MagicMock(content=b"<html></html>")
    with mock.patch(
        "cb_scripts.programming_quotes.requests.get", return_value=fake_response
    ) as mock_get:
        result = programming_quotes.get_source(timeout=5.0)

    mock_get.assert_called_once_with(
        "http://quotes.cat-v.org/programming/",
        timeout=5.0,
    )
    fake_response.raise_for_status.assert_called_once_with()
    assert result == b"<html></html>"


def test_action_verb_load_respects_key_argument(tmp_path: Path) -> None:
    custom_json = tmp_path / "verbs.json"
    custom_json.write_text(json.dumps({"CUSTOM": ["BUILD", "SHIP"]}), encoding="utf-8")

    result = action_verb.load(action_verb_json=str(custom_json), key="CUSTOM")
    assert result == ["BUILD", "SHIP"]


def test_readme_check_passes_and_detects_stale(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from cb_scripts import readme

    monkeypatch.chdir(tmp_path)
    (tmp_path / "README.md").write_text("# Fresh\n", encoding="utf-8")

    with mock.patch.object(readme, "render_readme", return_value="# Fresh\n"):
        readme.main(["--check"])

    with (
        mock.patch.object(readme, "render_readme", return_value="# Updated\n"),
        pytest.raises(SystemExit) as exc_info,
    ):
        readme.main(["--check"])
    assert exc_info.value.code == 1
