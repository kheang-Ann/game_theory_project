"""Dominant-strategy solver."""

from __future__ import annotations

from gametheory.core import Action, Game, Player, Profile, TOL


def dominant_strategy(
    game: Game,
    player: Player,
    strict: bool = False,
) -> Action | None:
    """Return a strictly or weakly dominant action for `player`, or None if none exists."""
    if player not in game.players:
        raise ValueError(f"Invalid player index: {player}")

    actions = game.actions(player)
    if len(actions) == 1:
        return actions[0]

    by_action: dict[Action, dict[Profile, float]] = {action: {} for action in actions}
    for profile in game.profiles():
        opp_profile = profile[:player] + profile[player + 1 :]
        by_action[profile[player]][opp_profile] = game.payoff(profile)[player]

    opp_profiles = tuple(by_action[actions[0]].keys())

    for candidate in actions:
        dominates_all = True
        for other in actions:
            if other == candidate:
                continue

            if strict:
                if not all(
                    by_action[candidate][opp] > by_action[other][opp] + TOL
                    for opp in opp_profiles
                ):
                    dominates_all = False
                    break
            else:
                never_worse = all(
                    by_action[candidate][opp] >= by_action[other][opp] - TOL
                    for opp in opp_profiles
                )
                sometimes_better = any(
                    by_action[candidate][opp] > by_action[other][opp] + TOL
                    for opp in opp_profiles
                )
                if not (never_worse and sometimes_better):
                    dominates_all = False
                    break

        if dominates_all:
            return candidate

    return None
