"""Tragedy of the Commons 3-player game definition."""

from __future__ import annotations

from gametheory.core import Action, Game, PayoffVector, Player, Profile


class TragedyOfCommonsGame(Game):
    """Three-player shared-resource extraction game computed from rules."""

    EXTRACTION: dict[Action, int] = {"Low": 1, "Medium": 2, "High": 3}
    CAPACITY: int = 12
    NUM_PLAYERS: int = 3

    def __init__(self) -> None:
        self._players: tuple[Player, ...] = tuple(range(self.NUM_PLAYERS))
        self._actions: tuple[Action, ...] = tuple(self.EXTRACTION.keys())

    @property
    def name(self) -> str:
        return "Tragedy of the Commons"

    @property
    def players(self) -> tuple[Player, ...]:
        return self._players

    @property
    def description(self) -> str:
        return (
            "3 players choose Low (1), Medium (2), or High (3) extraction. "
            "With T = sum(x_i), payoff_i = x_i * max(0, 12 - T)."
        )

    @property
    def parameters(self) -> dict[str, str]:
        all_medium = self.payoff(("Medium", "Medium", "Medium"))
        all_high = self.payoff(("High", "High", "High"))
        return {
            "Extraction Units": ", ".join(f"{k}={v}" for k, v in self.EXTRACTION.items()),
            "Capacity Constant": str(self.CAPACITY),
            "Payoff Rule": "x_i * max(0, 12 - T) where T = sum(x_j)",
            "Benchmark (All-Medium vs All-High)": (
                f"All-Medium={tuple(int(v) for v in all_medium)} vs "
                f"All-High={tuple(int(v) for v in all_high)}"
            ),
        }

    def actions(self, player: Player) -> tuple[Action, ...]:
        if player not in self._players:
            raise ValueError(f"Invalid player index: {player}")
        return self._actions

    def payoff(self, profile: Profile) -> PayoffVector:
        self.validate_profile(profile)
        units = tuple(self.EXTRACTION[action] for action in profile)
        remaining = max(0, self.CAPACITY - sum(units))
        return tuple(float(x * remaining) for x in units)


def create_game() -> Game:
    """Create the 3-player Tragedy of the Commons game."""
    return TragedyOfCommonsGame()
