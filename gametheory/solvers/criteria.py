"""Single-player decision criteria solvers: Maximax and Maximin."""

from __future__ import annotations

from typing import Callable

from gametheory.core import Action, CriterionResult, Game, Player, TOL


def _evaluate_criterion(
    game: Game,
    player: Player,
    aggregate: Callable[[list[float]], float],
) -> CriterionResult:
    """Evaluate all actions for `player` using `aggregate` over opponent profiles."""
    if player not in game.players:
        raise ValueError(f"Invalid player index: {player}")

    actions = game.actions(player)
    grouped: dict[Action, list[float]] = {action: [] for action in actions}
    for profile in game.profiles():
        grouped[profile[player]].append(game.payoff(profile)[player])

    best_action = actions[0]
    best_value = aggregate(grouped[best_action])
    for action in actions[1:]:
        value = aggregate(grouped[action])
        if value > best_value + TOL:
            best_action = action
            best_value = value

    return CriterionResult(player=player, action=best_action, value=best_value)


def evaluate_maximax(game: Game, player: Player) -> CriterionResult:
    """Return the Maximax CriterionResult (action and best-case payoff) for `player`."""
    return _evaluate_criterion(game, player, max)


def evaluate_maximin(game: Game, player: Player) -> CriterionResult:
    """Return the Maximin CriterionResult (action and worst-case payoff) for `player`."""
    return _evaluate_criterion(game, player, min)


def maximax(game: Game, player: Player) -> Action:
    """Return the action with the highest possible payoff over all opponent profiles."""
    return evaluate_maximax(game, player).action


def maximin(game: Game, player: Player) -> Action:
    """Return the action with the highest worst-case payoff over all opponent profiles."""
    return evaluate_maximin(game, player).action
