"""Pure-strategy Nash equilibrium solver."""

from __future__ import annotations

from gametheory.core import Game, PayoffVector, Profile, TOL


def pure_nash(game: Game) -> list[Profile]:
    """Return all pure-strategy Nash equilibrium profiles, or [] if none exist."""
    payoffs: dict[Profile, PayoffVector] = {
        profile: game.payoff(profile) for profile in game.profiles()
    }

    equilibria: list[Profile] = []
    for profile, current_payoffs in payoffs.items():
        is_nash = True
        for player in game.players:
            current_val = current_payoffs[player]
            for alt_action in game.actions(player):
                if alt_action == profile[player]:
                    continue
                deviated = profile[:player] + (alt_action,) + profile[player + 1 :]
                if payoffs[deviated][player] > current_val + TOL:
                    is_nash = False
                    break
            if not is_nash:
                break

        if is_nash:
            equilibria.append(profile)

    return equilibria
