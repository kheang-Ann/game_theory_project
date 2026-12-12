"""Built-in strategy implementations."""

from __future__ import annotations

import random
from typing import Mapping

from gametheory.core import Action, Game, Player, TOL
from gametheory.solvers import dominant_strategy, maximax, maximin
from gametheory.strategies.base import Strategy


class RandomStrategy(Strategy):
    """Uniformly random choice over the player's available actions."""

    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        actions = game.actions(player)
        return rng.choice(actions)


class FixedStrategy(Strategy):
    """Always plays a fixed, predetermined action."""

    def __init__(self, action: Action) -> None:
        self._action = action

    @property
    def action(self) -> Action:
        return self._action

    @property
    def name(self) -> str:
        return f"Fixed({self._action})"

    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        legal = game.actions(player)
        if self._action not in legal:
            raise ValueError(
                f"Fixed action {self._action!r} is not legal for player {player}: {legal}"
            )
        return self._action


class MixedStrategy(Strategy):
    """Samples actions according to a fixed probability distribution."""

    def __init__(self, probs: Mapping[Action, float]) -> None:
        if not probs:
            raise ValueError("MixedStrategy requires a non-empty probability mapping.")

        total = sum(probs.values())
        if total <= TOL:
            raise ValueError("MixedStrategy probabilities must have a positive sum.")

        for action, prob in probs.items():
            if prob < -TOL:
                raise ValueError(f"Negative probability {prob} for action {action!r}.")

        if abs(total - 1.0) > 1e-6:
            raise ValueError(f"MixedStrategy probabilities must sum to 1.0, got {total}.")

        self._probs: dict[Action, float] = {
            action: max(0.0, float(prob)) / total for action, prob in probs.items()
        }

    @property
    def probs(self) -> dict[Action, float]:
        """Normalized copy of the action probability distribution."""
        return dict(self._probs)

    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        legal = game.actions(player)
        unknown = set(self._probs) - set(legal)
        if unknown:
            raise ValueError(
                f"MixedStrategy contains illegal actions for player {player}: {sorted(unknown)}"
            )

        draw = rng.random()
        cumulative = 0.0
        chosen = legal[-1]
        for action in legal:
            weight = self._probs.get(action, 0.0)
            if weight <= 0.0:
                continue
            cumulative += weight
            chosen = action
            if draw <= cumulative:
                return action
        return chosen


class MaximaxStrategy(Strategy):
    """Always selects the player's Maximax action."""

    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        return maximax(game, player)


class MaximinStrategy(Strategy):
    """Always selects the player's Maximin action."""

    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        return maximin(game, player)


class DominantStrategy(Strategy):
    """Plays the player's dominant strategy, optionally delegating to a fallback."""

    def __init__(
        self,
        strict: bool = False,
        fallback: Strategy | None = None,
    ) -> None:
        self._strict = strict
        self._fallback = fallback

    def choose(self, game: Game, player: Player, rng: random.Random) -> Action:
        action = dominant_strategy(game, player, strict=self._strict)
        if action is not None:
            return action
        if self._fallback is not None:
            return self._fallback.choose(game, player, rng)
        raise ValueError(
            f"No {'strict ' if self._strict else ''}dominant strategy exists for player {player}."
        )
