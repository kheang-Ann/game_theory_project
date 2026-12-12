# Game Theory Mini-Project

A modular Python 3.10+ showcase (standard library only; `pytest` for tests) analyzing and simulating six classic 2-player and 3-player normal-form games.

## Running the Showcase

From the project root (`game_theory_project/`), run all six games together:

```bash
python game_theory_showcase.py
```

Colors are enabled automatically in interactive terminals (`--color` / `--no-color` can override this, and `NO_COLOR` is respected).

This prints a structured console report for every game in `gametheory.games.REGISTRY`:
1. Payoff structure (matrix grid for 2-player games, parameters for multiplayer games)
2. Maximax, Maximin, and Dominant Strategy recommendations per player
3. Pure Nash equilibria and theoretical 2x2 mixed-strategy Nash equilibrium
4. 1,000-round simulation results (`seed=42`) comparing Random, Fixed Pure (Maximin), and Mixed strategies for the focal player against uniform random opponents

### Running Each Game Individually

List all available game keys:

```bash
python game_theory_showcase.py --list
```

Run any single game via `--game`:

| Game | Command |
| :--- | :--- |
| Prisoner's Dilemma | `python game_theory_showcase.py --game prisoners_dilemma` |
| Battle of the Sexes | `python game_theory_showcase.py --game battle_of_the_sexes` |
| Stag Hunt | `python game_theory_showcase.py --game stag_hunt` |
| Matching Pennies | `python game_theory_showcase.py --game matching_pennies` |
| Tragedy of the Commons | `python game_theory_showcase.py --game tragedy_of_the_commons` |
| Voting | `python game_theory_showcase.py --game voting` |

You can also run a game directly from Python without modifying any files:

```bash
python -c "from gametheory.games.prisoners_dilemma import create_game; from gametheory.reporting import report_game; report_game(create_game())"
```

## Running Tests

```bash
python -m pytest
```

## Project Architecture

```text
game_theory_project/
├── game_theory_showcase.py      # Thin entry point looping over REGISTRY
├── README.md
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
    └── reporting/               # Console report formatter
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

No solver, simulation, or reporting code needs to change.
