# Game Theory Mini-Project

A modular **Python 3.10+** Game Theory course project built strictly with the **Python Standard Library** (`pytest` for testing) that models, solves, simulates, and visualizes six classic 2-player and 3-player normal-form games in a styled terminal interface.

---

## Terminal UI Preview

![Terminal UI Preview](docs/terminal_preview.svg)

> **Note:** GitHub renders `docs/terminal_preview.svg` as a visual preview (`README.md` cannot execute Python code). Live ANSI colors and the spinner animation run when you execute `game_theory_showcase.py` in an interactive terminal (or pass `--color --animate` in an IDE output panel).

---

## Technologies Used

| Technology / Module | Role in Project |
| :--- | :--- |
| **Python 3.10+** | Core language with full type hints (`from __future__ import annotations`) |
| **`abc`** | Abstract base classes (`Game`, `Strategy`) enforcing clean contracts |
| **`dataclasses` (`frozen=True`)** | Immutable result objects (`CriterionResult`, `MixedEquilibrium`, `SimulationResult`, `SimulationRow`) |
| **`itertools.product`** | Cartesian-product profile generation across arbitrary numbers of players |
| **`random.Random(seed)`** | Isolated, reproducible RNG for repeated-play simulations (never mutates global `random`) |
| **`argparse` & `textwrap`** | Zero-dependency CLI flags (`--game`, `--list`, `--color`, `--animate`) and wrapped descriptions |
| **`ctypes` + ANSI VT100** | Enables Windows console virtual terminal colors with automatic non-TTY & ASCII fallbacks |
| **`pytest`** | Automated unit test suite covering games, solvers, edge cases, and CLI output |

---

## Important Features

- **Unified Game Abstraction (`core`)**: Both 2-player matrix games (`MatrixGame`) and rule-computed 3-player games (`TragedyOfCommonsGame`, `VotingGame`) share the exact same `Game` interface (`name`, `players`, `actions`, `payoff`, `profiles`), so every solver works identically on any game.
- **Pure-Function Solvers (`solvers`)**:
  - `maximax` & `maximin` single-player decision criteria
  - `dominant_strategy` supporting both weak (`strict=False`) and strict (`strict=True`) dominance
  - `pure_nash` finding all pure-strategy Nash equilibria (returning `[]` cleanly when none exist, e.g. Matching Pennies)
  - `mixed_equilibrium` solving 2x2 indifference probabilities with `1e-9` float tolerance, dominant-strategy guards, and zero-denominator protection
- **Pluggable Strategy & Seeded Simulation Engine (`strategies`, `simulation.py`)**:
  - Built-in `RandomStrategy`, `FixedStrategy`, `MixedStrategy`, `MaximaxStrategy`, `MaximinStrategy`, and `DominantStrategy`
  - Deterministic repeated-play `simulate(game, strategies, rounds=1000, rng=...)` returning `SimulationResult`
- **Styled & Animated Terminal UI (`reporting`)**:
  - Rounded Unicode box banners (`╭─╮` / `╰─╯`) and pixel-aligned box tables (`┌─┬─┐`), with automatic ASCII fallback (`+-|`) on non-UTF-8 streams
  - Inline Braille spinner + progress bar animation (`_animate_progress`) before each game report
  - Pure Nash cells marked `★` directly inside 2-player payoff matrices
  - 16-block relative `Performance` bar (`█`/`░`) with `★ Best` badge in the simulation comparison table
- **Strictly One-Way Architecture**: `core` <- `games` & `solvers` <- `strategies` <- `simulation` <- `reporting` (no circular imports).

### Terminal Color & Animation Guide

| Element | Visual Style | Meaning |
| :--- | :--- | :--- |
| **Title Banner & Section Headers** | Bright Cyan (`╭─╮`, `1.`–`4.`) | Game name, player mode badge, and report sections |
| **Table Borders** | Dim Gray (`┌─┬─┐`) | Clean structural separation without visual clutter |
| **Column Headers & Parameter Keys** | Bold Yellow | Matrix actions, criteria headers, and game parameters |
| **Dominant Strategy & Pure Nash (`★`)** | Bright Green | Dominant actions, Pure Nash equilibria, and matrix `★` cells |
| **No Pure Nash (`none`)** | Yellow | Normal zero-equilibrium outcome (e.g. Matching Pennies) |
| **Mixed Equilibrium** | Magenta | Theoretical 2x2 indifference probabilities & expected payoffs |
| **Simulation Winner (`★ Best`)** | Bold Green + `█` Bar | Highest average payoff strategy for Player 1 across 1,000 rounds |
| **Progress Animation** | `⠋ ⠙ ⠹ ⠸` + `[████░░] 100%` | Live spinner shown on TTYs before clearing cleanly into the report |

---

## Quick Start

Run all six games from the project root (`game_theory_project/`):

```bash
python game_theory_showcase.py
```

### Display & Animation Options

```bash
python game_theory_showcase.py --color --animate   # Force ANSI colors and spinner animation
python game_theory_showcase.py --no-color          # Plain monochrome output (also respects NO_COLOR)
python game_theory_showcase.py --no-animate        # Skip spinner animation
```

---

## How to Run Each Game Individually

List all registered CLI keys in a styled table:

```bash
python game_theory_showcase.py --list
```

Run any single game via `--game` or directly with Python:

| Game | Type | Showcase CLI Command | Direct Python Command |
| :--- | :--- | :--- | :--- |
| Prisoner's Dilemma | 2-player matrix | `python game_theory_showcase.py --game prisoners_dilemma` | `python -c "from gametheory.games.prisoners_dilemma import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Battle of the Sexes | 2-player matrix | `python game_theory_showcase.py --game battle_of_the_sexes` | `python -c "from gametheory.games.battle_of_sexes import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Stag Hunt | 2-player matrix | `python game_theory_showcase.py --game stag_hunt` | `python -c "from gametheory.games.stag_hunt import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Matching Pennies | 2-player matrix | `python game_theory_showcase.py --game matching_pennies` | `python -c "from gametheory.games.matching_pennies import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Tragedy of the Commons | 3-player rule | `python game_theory_showcase.py --game tragedy_of_the_commons` | `python -c "from gametheory.games.tragedy_of_commons import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |
| Voting | 3-player rule | `python game_theory_showcase.py --game voting` | `python -c "from gametheory.games.voting import create_game; from gametheory.reporting import report_game; report_game(create_game())"` |

---

## How to Run Tests, Solvers, and Simulations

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

---

## Project Architecture

```text
game_theory_project/
├── game_theory_showcase.py      # CLI entry point looping over REGISTRY
├── README.md
├── .gitignore
├── docs/
│   ├── report.md                # Course report template
│   └── terminal_preview.svg     # Visual terminal preview for GitHub/Markdown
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

---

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
