"""Core types, constants, and frozen result dataclasses for game theory."""

from __future__ import annotations

from dataclasses import dataclass

TOL: float = 1e-9

Player = int
Action = str
Profile = tuple[Action, ...]
PayoffVector = tuple[float, ...]


@dataclass(frozen=True)
class CriterionResult:
    """Result of a single-player decision criterion (e.g., Maximax or Maximin)."""

    player: Player
    action: Action
    value: float


@dataclass(frozen=True)
class MixedEquilibrium:
    """Mixed-strategy Nash equilibrium for a 2x2 game."""

    probabilities: tuple[dict[Action, float], ...]
    expected_payoffs: PayoffVector


@dataclass(frozen=True)
class SimulationResult:
    """Aggregated outcome of simulating repeated rounds of a game."""

    rounds: int
    total_payoffs: PayoffVector
    average_payoffs: PayoffVector
