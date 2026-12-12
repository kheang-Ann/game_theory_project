"""Matching Pennies game definition."""

from __future__ import annotations

from gametheory.core import Game, MatrixGame


def create_game() -> Game:
    """Create the 2-player zero-sum Matching Pennies game."""
    actions = ("Heads", "Tails")
    return MatrixGame(
        name="Matching Pennies",
        action_sets=(actions, actions),
        payoff_table={
            ("Heads", "Heads"): (1, -1),
            ("Heads", "Tails"): (-1, 1),
            ("Tails", "Heads"): (-1, 1),
            ("Tails", "Tails"): (1, -1),
        },
        description=(
            "Zero-sum game: Player 1 wins on matching faces; "
            "Player 2 wins on mismatched faces."
        ),
    )
