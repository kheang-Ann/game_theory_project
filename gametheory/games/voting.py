"""Plurality Voting 3-player game definition."""

from __future__ import annotations

from collections import Counter

from gametheory.core import Action, Game, PayoffVector, Player, Profile


class VotingGame(Game):
    """Three-voter plurality voting game with cyclical preferences and alphabetical tie-breaking."""

    CANDIDATES: tuple[Action, ...] = ("A", "B", "C")
    PREFERENCES: tuple[tuple[Action, ...], ...] = (
        ("A", "B", "C"),  # Voter 1: A > B > C
        ("B", "C", "A"),  # Voter 2: B > C > A
        ("C", "A", "B"),  # Voter 3: C > A > B
    )
    POINTS: tuple[int, ...] = (2, 1, 0)

    def __init__(self) -> None:
        self._players: tuple[Player, ...] = tuple(range(len(self.PREFERENCES)))
        self._payoff_lookup: tuple[dict[Action, float], ...] = tuple(
            {cand: float(pts) for cand, pts in zip(prefs, self.POINTS)}
            for prefs in self.PREFERENCES
        )

    @property
    def name(self) -> str:
        return "Voting"

    @property
    def players(self) -> tuple[Player, ...]:
        return self._players

    @property
    def description(self) -> str:
        return (
            "3 voters vote for A, B, or C under plurality rule (ties broken "
            "alphabetically). Preferences: V1 A>B>C, V2 B>C>A, V3 C>A>B; payoffs 2/1/0."
        )

    @property
    def parameters(self) -> dict[str, str]:
        return {
            "Candidates": ", ".join(self.CANDIDATES),
            "Voting Rule": "Plurality (ties broken alphabetically)",
            "Preferences": "V1: A>B>C | V2: B>C>A | V3: C>A>B",
            "Payoff Scale": "1st=2, 2nd=1, 3rd=0",
        }

    def player_label(self, player: Player) -> str:
        if player not in self._players:
            raise ValueError(f"Invalid player index: {player}")
        return f"Voter {player + 1}"

    def actions(self, player: Player) -> tuple[Action, ...]:
        if player not in self._players:
            raise ValueError(f"Invalid player index: {player}")
        return self.CANDIDATES

    def winner(self, profile: Profile) -> Action:
        """Determine the winning candidate under plurality with alphabetical tie-break."""
        self.validate_profile(profile)
        counts = Counter(profile)
        return min(counts, key=lambda cand: (-counts[cand], cand))

    def payoff(self, profile: Profile) -> PayoffVector:
        winning_candidate = self.winner(profile)
        return tuple(lookup[winning_candidate] for lookup in self._payoff_lookup)


def create_game() -> Game:
    """Create the 3-voter Plurality Voting game."""
    return VotingGame()
