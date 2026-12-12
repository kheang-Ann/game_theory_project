"""Prisoner's Dilemma game definition."""

from __future__ import annotations

from gametheory.core import Game, MatrixGame


def create_game() -> Game:
    """Create the classic 2-player Prisoner's Dilemma matrix game."""
    actions = ("Cooperate", "Defect")
    return MatrixGame(
        name="Prisoner's Dilemma",
        action_sets=(actions, actions),
        payoff_table={
            ("Cooperate", "Cooperate"): (3, 3),
            ("Cooperate", "Defect"): (0, 5),
            ("Defect", "Cooperate"): (5, 0),
            ("Defect", "Defect"): (1, 1),
        },
        description=(
            "Two suspects choose independently to Cooperate or Defect; "
            "individual temptation leads to mutual defection."
        ),
    )
