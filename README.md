# Game Theory Mini-Project

A modular Python 3.10+ showcase (standard library only; `pytest` for tests) analyzing and simulating six classic 2-player and 3-player normal-form games with a styled terminal UI.

## Quick Start

Open a terminal in the project root (`game_theory_project/`):

```bash
python game_theory_showcase.py
```

For each registered game, the showcase prints:
1. **Payoff Structure** — boxed matrix grid for 2-player games (with Pure Nash cells marked `★`) or parameter table for multiplayer games
2. **Single-Player Recommendations** — Maximax, Maximin, and Dominant Strategy per player
3. **Equilibria** — all Pure Nash equilibria and theoretical 2x2 Mixed-Strategy Nash equilibrium
4. **Simulation** — 1,000-round simulation (`seed=42`) comparing Random, Fixed Pure (Maximin), and Mixed strategies for Player 1 against uniform random opponents, with visual performance bars

### Display & Animation Options

Colors and the inline progress spinner are enabled automatically in interactive terminals and disabled automatically when output is piped or redirected:

```bash
python game_theory_showcase.py --color --animate   # Force colors and spinner animation
python game_theory_showcase.py --no-color          # Plain monochrome output (also respects NO_COLOR)
python game_theory_showcase.py --no-animate        # Skip spinner animation
```

## How to Run Each Game Individually

List all available CLI keys:

```bash
python game_theory_showcase.py --list
```

Run any single game with `--game` (or run its module directly via Python):

| Game | Type | Showcase CLI Command | Direct Python Command |
| :--- | :--- | :--- | :--- |
| Prisoner's Dilemma | 2-player matrix | `python game_theory_showcase.py --game prisoners_dilemma` | `python -c "from gametheory.games.prisoners_dilemma import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Battle of the Sexes | 2-player matrix | `python game_theory_showcase.py --game battle_of_the_sexes` | `python -c "from gametheory.games.battle_of_sexes import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Stag Hunt | 2-player matrix | `python game_theory_showcase.py --game stag_hunt` | `python -c "from gametheory.games.stag_hunt import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Matching Pennies | 2-player matrix | `python game_theory_showcase.py --game matching_pennies` | `python -c "from gametheory.games.matching_pennies import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Tragedy of the Commons | 3-player rule | `python game_theory_showcase.py --game tragedy_of_the_commons` | `python -c "from gametheory.games.tragedy_of_commons import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Voting | 3-player rule | `python game_theory_showcase.py --game voting` | `python -c "from gametheory.games.voting import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |

## How to Run Solvers, Strategies, Simulation, and Tests

### Run the Test Suite

```bash
python -m pytest -v
```

### Run Solvers or Simulations Directly

```bash
# Inspect solvers on any game
python -c "from gametheory.games.stag_hunt import create_game; from gametheory.solvers import maximax, maximin, pure_nash, mixed_equilibrium; g = create_game(); print(maximax(g, 0), maximin(g, 0), pure_nash(g), mixed_equilibrium(g))"

# Run a custom 1,000-round seeded simulation
python -c "import random; from gametheory.games.prisoners_dilemma import create_game; from gametheory.strategies import DominantStrategy, RandomStrategy; from gametheory.simulation import simulate; print(simulate(create_game(), [DominantStrategy(), RandomStrategy()], rounds=1000, rng=random.Random(42)))"
```

## Project Architecture

```text
game_theory_project/
├── game_theory_showcase.py      # CLI entry point looping over REGISTRY
├── README.md
├── .gitignore
├── docs/
│   └── report.md                # Course report template
├── tests/
│   ├── test_games.py
│   └── test_solvers.py
└── gametheory/
    ├── core/                    # Game ABC, MatrixGame, frozen result dataclasses, TOL
    ├── solvers/                 # Pure functions: criteria, dominance, pure Nash, 2x2 mixed
    ├── strategies/              # Strategy ABC and built-in strategy classes
    ├── simulation.py            # Seeded repeated-play simulator
    ├── games/                   # Six game modules + REGISTRY
    └── reporting/               # Styled console report & game-list formatters
```

Dependency direction is strictly one-way (`core` <- `games` & `solvers` <- `strategies` <- `simulation` <- `reporting`).

## How to Add a New Game

Adding a game requires only two steps:

1. **Create a new module** in `gametheory/games/`, e.g. `gametheory/games/rock_paper_scissors.py`, defining `create_game() -> Game` (either using `MatrixGame` or subclassing `Game`):

   ```python
   from gametheory.core import Game, MatrixGame

   def create_game() -> Game:
       actions = ("Rock", "Paper", "Scissors")
       return MatrixGame(
           name="Rock-Paper-Scissors",
           action_sets=(actions, actions),
           payoff_table={...},
       )
   ```

2. **Register it** with one line in `gametheory/games/__init__.py`:

   ```python
   from gametheory.games import ..., rock_paper_scissors

   REGISTRY: list[Game] = [
       ...,
       rock_paper_scissors.create_game(),
   ]
   ```

No solver, simulation, CLI, or reporting code needs to change.
