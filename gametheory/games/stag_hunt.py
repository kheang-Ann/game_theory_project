"""Stag Hunt game definition."""

from __future__ import annotations

from gametheory.core import Game, MatrixGame


def create_game() -> Game:
    """Create the 2-player Stag Hunt trust/coordination game."""
    actions = ("Stag", "Hare")
    return MatrixGame(
        name="Stag Hunt",
        action_sets=(actions, actions),
        payoff_table={
            ("Stag", "Stag"): (4, 4),
            ("Stag", "Hare"): (0, 3),
            ("Hare", "Stag"): (3, 0),
            ("Hare", "Hare"): (3, 3),
        },
        description=(
            "Hunters can cooperate on a Stag for maximum reward or safely "
            "hunt a Hare alone."
        ),
    )
