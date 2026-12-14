import random
import pytest

import number_guessing_game


def run_game(monkeypatch, capsys, responses):
    answers = iter(responses)
    random_calls = []

    def fake_input(prompt=""):
        print(prompt, end="")
        return next(answers)

    def fake_randint(start, stop):
        random_calls.append((start, stop))
        return 42

    monkeypatch.setattr("builtins.input", fake_input)
    monkeypatch.setattr(random, "randint", fake_randint)

    number_guessing_game.main()
    return capsys.readouterr().out, random_calls


def test_displays_welcome_rules_and_difficulty_options(monkeypatch, capsys):
    output, _ = run_game(monkeypatch, capsys, ["2", "42"])

    assert "Welcome to the Number Guessing Game" in output
    assert "between 1 and 100" in output
    assert "Easy" in output and "10 chances" in output
    assert "Medium" in output and "5 chances" in output
    assert "Hard" in output and "3 chances" in output


def test_reports_guess_direction_and_attempts_on_a_win(monkeypatch, capsys):
    output, _ = run_game(monkeypatch, capsys, ["2", "40", "43", "42"])

    assert "greater than 40" in output
    assert "less than 43" in output
    assert "Congratulations" in output
    assert "3 attempts" in output


def test_can_win_on_the_last_hard_difficulty_chance(monkeypatch, capsys):
    output, _ = run_game(monkeypatch, capsys, ["3", "10", "20", "42"])

    assert "3 chances" in output
    assert "Congratulations" in output
    assert "3 attempts" in output


def test_game_ends_after_all_medium_chances_are_used(monkeypatch, capsys):
    output, _ = run_game(monkeypatch, capsys, ["2", "1", "2", "3", "4", "5"])

    assert output.count("Enter your guess") == 5
    assert "Game over" in output


def test_selects_secret_from_one_through_one_hundred(monkeypatch, capsys):
    _, random_calls = run_game(monkeypatch, capsys, ["3", "42"])

    assert random_calls == [(1, 100)]
