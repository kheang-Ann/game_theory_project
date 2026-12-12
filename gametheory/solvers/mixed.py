"""Mixed-strategy Nash equilibrium solver for 2x2 games."""

from __future__ import annotations

from gametheory.core import Game, MixedEquilibrium, TOL
from gametheory.solvers.dominance import dominant_strategy


def _indifference_probability(
    u_opt0_opp0: float,
    u_opt0_opp1: float,
    u_opt1_opp0: float,
    u_opt1_opp1: float,
) -> float | None:
    """Solve for the opponent's probability of opp0 that leaves the focal player indifferent."""
    diff_opp0 = u_opt0_opp0 - u_opt1_opp0
    diff_opp1 = u_opt0_opp1 - u_opt1_opp1
    denom = diff_opp0 - diff_opp1
    if abs(denom) <= TOL:
        return None

    prob = -diff_opp1 / denom
    if prob <= TOL or prob >= 1.0 - TOL:
        return None
    return prob


def mixed_equilibrium(game: Game) -> MixedEquilibrium | None:
    """Compute the interior mixed-strategy Nash equilibrium for a 2x2 game, or None."""
    if len(game.players) != 2:
        return None

    actions_0 = game.actions(0)
    actions_1 = game.actions(1)
    if len(actions_0) != 2 or len(actions_1) != 2:
        return None

    if dominant_strategy(game, 0) is not None or dominant_strategy(game, 1) is not None:
        return None

    a0, a1 = actions_0
    b0, b1 = actions_1

    u00 = game.payoff((a0, b0))
    u01 = game.payoff((a0, b1))
    u10 = game.payoff((a1, b0))
    u11 = game.payoff((a1, b1))

    # Probability q that Player 1 plays b0 so Player 0 is indifferent between a0 and a1.
    q = _indifference_probability(u00[0], u01[0], u10[0], u11[0])
    # Probability p that Player 0 plays a0 so Player 1 is indifferent between b0 and b1.
    p = _indifference_probability(u00[1], u10[1], u01[1], u11[1])

    if p is None or q is None:
        return None

    probs_0 = {a0: p, a1: 1.0 - p}
    probs_1 = {b0: q, b1: 1.0 - q}

    expected_0 = (
        p * q * u00[0]
        + p * (1.0 - q) * u01[0]
        + (1.0 - p) * q * u10[0]
        + (1.0 - p) * (1.0 - q) * u11[0]
    )
    expected_1 = (
        p * q * u00[1]
        + p * (1.0 - q) * u01[1]
        + (1.0 - p) * q * u10[1]
        + (1.0 - p) * (1.0 - q) * u11[1]
    )

    return MixedEquilibrium(
        probabilities=(probs_0, probs_1),
        expected_payoffs=(expected_0, expected_1),
    )
