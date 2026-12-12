"""Entry point for the Game Theory course mini-project showcase."""

from __future__ import annotations

import argparse
from typing import Sequence

from gametheory.games import REGISTRY
from gametheory.reporting import report_game, report_game_list


def _slugify(name: str) -> str:
    """Convert a game name into a shell-friendly CLI identifier."""
    stripped = name.replace("'", "")
    cleaned = "".join(ch.lower() if ch.isalnum() else "_" for ch in stripped)
    return "_".join(part for part in cleaned.split("_") if part)


def main(argv: Sequence[str] | None = None) -> None:
    """Print the analytical and simulation report for registered games."""
    parser = argparse.ArgumentParser(
        description="Analyze and simulate registered Game Theory showcase games."
    )
    parser.add_argument(
        "--game",
        help="Run a single game by CLI key or name (e.g. prisoners_dilemma).",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available game keys and exit.",
    )
    color_group = parser.add_mutually_exclusive_group()
    color_group.add_argument(
        "--color",
        action="store_const",
        const=True,
        dest="color",
        default=None,
        help="Force ANSI color output.",
    )
    color_group.add_argument(
        "--no-color",
        action="store_const",
        const=False,
        dest="color",
        help="Disable ANSI color output.",
    )
    anim_group = parser.add_mutually_exclusive_group()
    anim_group.add_argument(
        "--animate",
        action="store_const",
        const=True,
        dest="animate",
        default=None,
        help="Show progress spinner animation before each game report.",
    )
    anim_group.add_argument(
        "--no-animate",
        action="store_const",
        const=False,
        dest="animate",
        help="Disable progress animation.",
    )
    args = parser.parse_args(argv)

    if args.list:
        report_game_list(
            [(_slugify(game.name), game) for game in REGISTRY],
            color=args.color,
        )
        return

    games = REGISTRY
    if args.game is not None:
        target = _slugify(args.game)
        games = [game for game in REGISTRY if _slugify(game.name) == target]
        if not games:
            available = ", ".join(_slugify(game.name) for game in REGISTRY)
            parser.error(f"Unknown game {args.game!r}. Available: {available}")

    for game in games:
        report_game(game, color=args.color, animate=args.animate)


if __name__ == "__main__":
    main()
