"""Unit tests for solvers, edge cases, strategies, and deterministic simulation."""

from __future__ import annotations

import random

import pytest

from gametheory.core import MatrixGame
from gametheory.games import REGISTRY
from gametheory.simulation import simulate
from gametheory.solvers import (
    dominant_strategy,
    maximax,
    maximin,
    mixed_equilibrium,
    pure_nash,
)
from gametheory.strategies import (
    DominantStrategy,
    FixedStrategy,
    MaximaxStrategy,
    MaximinStrategy,
    MixedStrategy,
    RandomStrategy,
)


def test_maximax_and_maximin_on_stag_hunt() -> None:
    stag_hunt = REGISTRY[2]
    assert maximax(stag_hunt, 0) == "Stag"
    assert maximax(stag_hunt, 1) == "Stag"
    assert maximin(stag_hunt, 0) == "Hare"
    assert maximin(stag_hunt, 1) == "Hare"


def test_dominant_strategy_strict_vs_weak() -> None:
    game = MatrixGame(
        name="Weak Dominance Example",
        action_sets=(("Top", "Bottom"), ("Left", "Right")),
        payoff_table={
            ("Top", "Left"): (2, 1),
            ("Top", "Right"): (1, 1),
            ("Bottom", "Left"): (2, 0),
            ("Bottom", "Right"): (0, 2),
        },
    )
    assert dominant_strategy(game, 0, strict=False) == "Top"
    assert dominant_strategy(game, 0, strict=True) is None


def test_mixed_equilibrium_zero_denominator_returns_none() -> None:
    # Payoff differences cancel out -> zero denominator in indifference formula
    degenerate = MatrixGame(
        name="Zero Denominator",
        action_sets=(("A", "B"), ("X", "Y")),
        payoff_table={
            ("A", "X"): (1, 1),
            ("A", "Y"): (1, 1),
            ("B", "X"): (1, 1),
            ("B", "Y"): (1, 1),
        },
    )
    assert mixed_equilibrium(degenerate) is None


def test_mixed_equilibrium_returns_none_for_non_2x2() -> None:
    commons = REGISTRY[4]
    voting = REGISTRY[5]
    assert mixed_equilibrium(commons) is None
    assert mixed_equilibrium(voting) is None


def test_float_tolerance_near_tie_dominance_and_nash() -> None:
    game = MatrixGame(
        name="Float Tolerance",
        action_sets=(("A", "B"), ("X", "Y")),
        payoff_table={
            ("A", "X"): (1.0, 1.0),
            ("A", "Y"): (1.0 + 1e-12, 1.0),
            ("B", "X"): (1.0, 1.0),
            ("B", "Y"): (1.0, 1.0),
        },
    )
    # Within 1e-9 tolerance, 1.0 + 1e-12 is indistinguishable from 1.0
    assert dominant_strategy(game, 0, strict=False) is None
    assert len(pure_nash(game)) == 4


def test_strategies_and_seeded_simulation_determinism() -> None:
    pd = REGISTRY[0]
    strats = [DominantStrategy(), RandomStrategy()]
    res1 = simulate(pd, strats, rounds=200, rng=random.Random(42))
    res2 = simulate(pd, strats, rounds=200, rng=random.Random(42))

    assert res1 == res2
    assert res1.rounds == 200
    assert res1.average_payoffs[0] == pytest.approx(res1.total_payoffs[0] / 200)

    # Verify MaximaxStrategy, MaximinStrategy, FixedStrategy, MixedStrategy execute cleanly
    sh = REGISTRY[2]
    rng = random.Random(42)
    assert MaximaxStrategy().choose(sh, 0, rng) == "Stag"
    assert MaximinStrategy().choose(sh, 0, rng) == "Hare"
    assert FixedStrategy("Stag").choose(sh, 0, rng) == "Stag"
    choice = MixedStrategy({"Stag": 0.75, "Hare": 0.25}).choose(sh, 0, rng)
    assert choice in ("Stag", "Hare")


def test_dominant_strategy_raises_without_fallback_when_none() -> None:
    mp = REGISTRY[3]
    with pytest.raises(ValueError, match="dominant strategy"):
        DominantStrategy().choose(mp, 0, random.Random(42))

    # Fallback works when provided
    assert DominantStrategy(fallback=FixedStrategy("Tails")).choose(
        mp, 0, random.Random(42)
    ) == "Tails"
