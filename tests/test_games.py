"""Unit tests verifying all six games and console reporting."""

from __future__ import annotations

import io

import pytest

from gametheory.games import REGISTRY
from gametheory.reporting import report_game
from gametheory.solvers import dominant_strategy, mixed_equilibrium, pure_nash


def _by_name(name: str):
    for game in REGISTRY:
        if game.name == name:
            return game
    raise AssertionError(f"Game {name!r} not found in REGISTRY")


def test_registry_has_six_games() -> None:
    assert len(REGISTRY) == 6


def test_prisoners_dilemma() -> None:
    pd = _by_name("Prisoner's Dilemma")
    assert dominant_strategy(pd, 0) == "Defect"
    assert dominant_strategy(pd, 1) == "Defect"
    assert pure_nash(pd) == [("Defect", "Defect")]
    assert mixed_equilibrium(pd) is None


def test_battle_of_the_sexes() -> None:
    bos = _by_name("Battle of the Sexes")
    assert set(pure_nash(bos)) == {("Opera", "Opera"), ("Football", "Football")}
    mixed = mixed_equilibrium(bos)
    assert mixed is not None
    assert mixed.probabilities[0]["Opera"] == pytest.approx(0.6)
    assert mixed.probabilities[0]["Football"] == pytest.approx(0.4)
    assert mixed.probabilities[1]["Opera"] == pytest.approx(0.4)
    assert mixed.probabilities[1]["Football"] == pytest.approx(0.6)


def test_stag_hunt() -> None:
    sh = _by_name("Stag Hunt")
    assert set(pure_nash(sh)) == {("Stag", "Stag"), ("Hare", "Hare")}
    mixed = mixed_equilibrium(sh)
    assert mixed is not None
    assert mixed.probabilities[0]["Stag"] == pytest.approx(0.75)
    assert mixed.probabilities[1]["Stag"] == pytest.approx(0.75)


def test_matching_pennies() -> None:
    mp = _by_name("Matching Pennies")
    assert pure_nash(mp) == []
    mixed = mixed_equilibrium(mp)
    assert mixed is not None
    for player_probs in mixed.probabilities:
        assert player_probs["Heads"] == pytest.approx(0.5)
        assert player_probs["Tails"] == pytest.approx(0.5)


def test_tragedy_of_the_commons() -> None:
    commons = _by_name("Tragedy of the Commons")
    all_high = ("High", "High", "High")
    all_medium = ("Medium", "Medium", "Medium")

    assert all_high in pure_nash(commons)
    assert pure_nash(commons) == [all_high]

    high_payoffs = commons.payoff(all_high)
    medium_payoffs = commons.payoff(all_medium)
    assert high_payoffs == (9.0, 9.0, 9.0)
    assert medium_payoffs == (12.0, 12.0, 12.0)
    assert all(h < m for h, m in zip(high_payoffs, medium_payoffs))


def test_voting_game() -> None:
    voting = _by_name("Voting")
    # 3-way tie broken alphabetically -> A wins; payoffs: V1=2, V2=0, V3=1
    assert voting.payoff(("A", "B", "C")) == (2.0, 0.0, 1.0)
    # Majority for C -> C wins; payoffs: V1=0, V2=1, V3=2
    assert voting.payoff(("A", "C", "C")) == (0.0, 1.0, 2.0)

    nash = set(pure_nash(voting))
    assert ("A", "A", "A") in nash
    assert ("B", "B", "B") in nash
    assert ("C", "C", "C") in nash
    assert ("A", "B", "C") not in nash


def test_console_report_runs_for_all_games() -> None:
    for game in REGISTRY:
        buf = io.StringIO()
        report_game(game, stream=buf)
        output = buf.getvalue()
        assert game.name in output
        assert "1. Payoff Structure:" in output
        assert "2. Single-Player Recommendations:" in output
        assert "3. Equilibria:" in output
        assert "4. Simulation (" in output


def test_console_report_color_and_ascii_modes() -> None:
    from gametheory.reporting import format_game_report

    bos = _by_name("Battle of the Sexes")
    colored = format_game_report(bos, color=True, unicode_box=True)
    ascii_only = format_game_report(bos, color=False, unicode_box=False)

    assert "\033[" in colored
    assert "Battle of the Sexes" in colored
    assert "Pure Nash Equilibrium" in colored
    assert "\033[" not in ascii_only
    assert "+-" in ascii_only


def test_console_report_animate_mode() -> None:
    from gametheory.reporting import report_game

    pd = _by_name("Prisoner's Dilemma")
    buf = io.StringIO()
    report_game(pd, stream=buf, color=False, animate=True)
    output = buf.getvalue()
    assert "Analyzing & simulating Prisoner's Dilemma" in output
    assert "Performance" in output
    assert "1. Payoff Structure:" in output


def test_showcase_cli_list_styled(capsys: pytest.CaptureFixture[str]) -> None:
    from game_theory_showcase import main

    main(["--list", "--no-color"])
    out = capsys.readouterr().out
    assert "Available Showcase Games" in out
    assert "prisoners_dilemma" in out
    assert "Tragedy of the Commons" in out


def test_showcase_cli_single_game_filter(capsys: pytest.CaptureFixture[str]) -> None:
    from game_theory_showcase import main

    for key, expected_name in [
        ("prisoners_dilemma", "Prisoner's Dilemma"),
        ("battle_of_the_sexes", "Battle of the Sexes"),
        ("stag_hunt", "Stag Hunt"),
        ("matching_pennies", "Matching Pennies"),
        ("tragedy_of_the_commons", "Tragedy of the Commons"),
        ("voting", "Voting"),
    ]:
        main(["--game", key])
        out = capsys.readouterr().out
        assert expected_name in out
        for other in REGISTRY:
            if other.name != expected_name:
                assert f"= {other.name} =" not in out
