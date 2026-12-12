"""Core Game abstractions: Game ABC and MatrixGame."""

from __future__ import annotations

from abc import ABC, abstractmethod
from itertools import product
from typing import Iterator, Mapping, Sequence

from gametheory.core.types import Action, PayoffVector, Player, Profile


class Game(ABC):
    """Abstract base class for finite normal-form games."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable name of the game."""

    @property
    @abstractmethod
    def players(self) -> tuple[Player, ...]:
        """Tuple of player indices (0, 1, ..., n-1)."""

    @property
    def description(self) -> str:
        """Optional short summary of the game rules or setup."""
        return ""

    @property
    def parameters(self) -> dict[str, str]:
        """Optional key-value parameters describing rule-based games."""
        return {}

    def player_label(self, player: Player) -> str:
        """Human-readable label for a player index."""
        if player not in self.players:
            raise ValueError(f"Invalid player index: {player}")
        return f"Player {player + 1}"

    @abstractmethod
    def actions(self, player: Player) -> tuple[Action, ...]:
        """Ordered tuple of available actions for `player`."""

    @abstractmethod
    def payoff(self, profile: Profile) -> PayoffVector:
        """Payoff vector for all players given a complete action profile."""

    def profiles(self) -> Iterator[Profile]:
        """Cartesian product of all players' action spaces."""
        return product(*(self.actions(player) for player in self.players))

    def validate_profile(self, profile: Profile) -> None:
        """Validate that `profile` has one legal action per player."""
        if len(profile) != len(self.players):
            raise ValueError(
                f"Expected profile of length {len(self.players)}, got {len(profile)}."
            )
        for player, action in zip(self.players, profile):
            legal = self.actions(player)
            if action not in legal:
                raise ValueError(
                    f"Illegal action {action!r} for {self.player_label(player)}; "
                    f"expected one of {legal}."
                )


class MatrixGame(Game):
    """Normal-form game backed by an explicit payoff matrix dictionary."""

    def __init__(
        self,
        name: str,
        action_sets: Sequence[Sequence[Action]],
        payoff_table: Mapping[Profile, Sequence[float]],
        description: str = "",
        player_labels: Sequence[str] | None = None,
    ) -> None:
        if not action_sets:
            raise ValueError("MatrixGame requires at least one player.")

        self._name = name
        self._description = description
        self._players: tuple[Player, ...] = tuple(range(len(action_sets)))
        self._action_sets: tuple[tuple[Action, ...], ...] = tuple(
            tuple(actions) for actions in action_sets
        )
        for player, actions in zip(self._players, self._action_sets):
            if not actions:
                raise ValueError(f"Player {player} must have at least one action.")

        if player_labels is not None:
            if len(player_labels) != len(self._players):
                raise ValueError("player_labels length must match number of players.")
            self._player_labels = tuple(player_labels)
        else:
            self._player_labels = tuple(f"Player {i + 1}" for i in self._players)

        self._payoffs: dict[Profile, PayoffVector] = {}
        for profile in self.profiles():
            if profile not in payoff_table:
                raise ValueError(f"Missing payoff entry for profile {profile}.")
            raw_payoffs = payoff_table[profile]
            if len(raw_payoffs) != len(self._players):
                raise ValueError(
                    f"Payoff for {profile} must have {len(self._players)} entries."
                )
            self._payoffs[profile] = tuple(float(v) for v in raw_payoffs)

    @property
    def name(self) -> str:
        return self._name

    @property
    def players(self) -> tuple[Player, ...]:
        return self._players

    @property
    def description(self) -> str:
        return self._description

    def player_label(self, player: Player) -> str:
        if player not in self._players:
            raise ValueError(f"Invalid player index: {player}")
        return self._player_labels[player]

    def actions(self, player: Player) -> tuple[Action, ...]:
        if player not in self._players:
            raise ValueError(f"Invalid player index: {player}")
        return self._action_sets[player]

    def payoff(self, profile: Profile) -> PayoffVector:
        self.validate_profile(profile)
        return self._payoffs[profile]
