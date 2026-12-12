"""Battle of the Sexes game definition."""

from __future__ import annotations

from gametheory.core import Game, MatrixGame


def create_game() -> Game:
    """Create the 2-player Battle of the Sexes coordination game."""
    actions = ("Opera", "Football")
    return MatrixGame(
        name="Battle of the Sexes",
        action_sets=(actions, actions),
        payoff_table={
            ("Opera", "Opera"): (3, 2),
            ("Opera", "Football"): (0, 0),
            ("Football", "Opera"): (0, 0),
            ("Football", "Football"): (2, 3),
        },
        description=(
            "Two players want to coordinate on Opera or Football, "
            "but Player 1 prefers Opera and Player 2 prefers Football."
        ),
    )
