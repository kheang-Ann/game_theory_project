"""Registry of all games included in the showcase."""

from __future__ import annotations

from gametheory.core import Game
from gametheory.games import (
    battle_of_sexes,
    matching_pennies,
    prisoners_dilemma,
    stag_hunt,
    tragedy_of_commons,
    voting,
)

REGISTRY: list[Game] = [
    prisoners_dilemma.create_game(),
    battle_of_sexes.create_game(),
    stag_hunt.create_game(),
    matching_pennies.create_game(),
    tragedy_of_commons.create_game(),
    voting.create_game(),
]

__all__ = ["REGISTRY"]
