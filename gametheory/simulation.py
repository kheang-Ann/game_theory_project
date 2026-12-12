"""Repeated-play simulation engine."""

from __future__ import annotations

import random
from typing import Sequence

from gametheory.core import Game, SimulationResult
from gametheory.strategies import Strategy

DEFAULT_ROUNDS: int = 1000
DEFAULT_SEED: int = 42


def simulate(
    game: Game,
    strategies: Sequence[Strategy],
    rounds: int = DEFAULT_ROUNDS,
    rng: random.Random | None = None,
) -> SimulationResult:
    """Simulate `rounds` independent plays of `game` and return payoff summaries."""
    if rounds <= 0:
        raise ValueError(f"rounds must be positive, got {rounds}.")
    if len(strategies) != len(game.players):
        raise ValueError(
            f"Expected {len(game.players)} strategies for {game.name}, "
            f"got {len(strategies)}."
        )

    local_rng = rng if rng is not None else random.Random(DEFAULT_SEED)
    totals = [0.0 for _ in game.players]

    for _ in range(rounds):
        profile = tuple(
            strategy.choose(game, player, local_rng)
            for player, strategy in zip(game.players, strategies)
        )
        payoffs = game.payoff(profile)
        for idx, value in enumerate(payoffs):
            totals[idx] += value

    total_tuple = tuple(totals)
    avg_tuple = tuple(total / rounds for total in totals)
    return SimulationResult(
        rounds=rounds,
        total_payoffs=total_tuple,
        average_payoffs=avg_tuple,
    )
