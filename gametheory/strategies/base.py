"""Abstract base class for player decision strategies."""

from __future__ import annotations

import random
from abc import ABC, abstractmethod

from gametheory.core import Action, Game, Player


class Strategy(ABC):
    """Abstract strategy that chooses an action for a player in a game."""

    @property
    def name(self) -> str:
        """Human-readable name of the strategy."""
        return self.__class__.__name__

    @abstractmethod
    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        """Select a legal action for `player` in `game` using `rng`."""
