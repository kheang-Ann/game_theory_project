<div align="center">

# 🎮 Game Theory Interactive Simulator

### *A Beautiful Terminal-Based Game Theory Analysis & Simulation Engine*

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-pytest-red.svg?style=for-the-badge&logo=pytest&logoColor=white)](https://pytest.org/)
[![Code Style](https://img.shields.io/badge/code%20style-type%20hints-purple.svg?style=for-the-badge)](https://docs.python.org/3/library/typing.html)

**A modular Python 3.10+ Game Theory course project** that models, solves, simulates, and visualizes six classic **2-player and 3-player normal-form games** in a stunning styled terminal interface with animated progress indicators and colorful output.

[Features](#-key-features) • [Quick Start](#-quick-start) • [Games](#-implemented-games) • [Technologies](#-technology-stack) • [Architecture](#-architecture) • [Documentation](#-documentation)

</div>

---

## 🎨 Terminal UI Preview

<div align="center">

![Terminal UI Preview](docs/terminal_preview.svg)

*Live ANSI colors, Unicode box-drawing, and spinner animations in your terminal!*

</div>

> **💡 Note:** The screenshot above shows the actual styled output. When you run `game_theory_showcase.py`, you'll see live progress animations with rotating spinners (⠋ ⠙ ⠹ ⠸), colorful tables, and dynamic progress bars in your terminal!

---

## ⚡ Quick Start

```bash
# Clone or navigate to the project directory
cd game_theory_project

# Run all six games with animations and colors
python game_theory_showcase.py --color --animate

# Run a specific game
python game_theory_showcase.py --game prisoners_dilemma

# List all available games
python game_theory_showcase.py --list

# Run the test suite
python -m pytest -v
```

### 🎯 Display Options

| Command | Effect |
|---------|--------|
| `--color` | 🎨 Force ANSI colors (auto-detected on TTY) |
| `--no-color` | ⚪ Plain monochrome output |
| `--animate` | ✨ Show progress spinner animation |
| `--no-animate` | ⏸️ Skip animations |
| `--list` | 📋 Display all registered games |
| `--game <name>` | 🎯 Run a specific game |

---

## 🏆 Key Features

<table>
<tr>
<td width="50%">

### 🎯 Unified Game Abstraction
**Clean, extensible architecture** where both 2-player matrix games and 3-player rule-based games share the same `Game` interface. Every solver works identically on any game - no special cases!

```python
# Both MatrixGame and rule-based games
# use the same interface
game.name
game.players
game.actions(player)
game.payoff(profile)
game.profiles()
```

</td>
<td width="50%">

### 🧮 Pure-Function Solvers
**Mathematical precision** with comprehensive game theory algorithms:
- ⚡ `maximax` & `maximin` decision criteria
- 🎲 `dominant_strategy` (strict & weak)
- ⭐ `pure_nash` equilibrium finder
- 🎪 `mixed_equilibrium` for 2x2 games
- ✅ `1e-9` float tolerance
- 🛡️ Zero-denominator protection

</td>
</tr>
<tr>
<td width="50%">

### 🤖 Pluggable Strategy System
**Flexible simulation engine** with built-in strategies and reproducible randomness:
- 🎲 `RandomStrategy` - uniform random choices
- 📌 `FixedStrategy` - single action
- 🎭 `MixedStrategy` - probability distribution
- 📊 `MaximaxStrategy` / `MaximinStrategy`
- 🎯 `DominantStrategy` - optimal play
- 🔒 Seeded RNG for reproducibility

</td>
<td width="50%">

### 🎨 Beautiful Terminal UI
**Production-quality console output** with animations and colors:
- 📦 Unicode box-drawing (`╭─╮`, `┌─┬─┐`)
- 🔄 Braille spinner animation (⠋ ⠙ ⠹ ⠸)
- 📊 Progress bars with block characters
- ⭐ Pure Nash marked with `★` in matrices
- 🎨 16-color ANSI palette
- 🔀 Automatic ASCII fallback
- 💻 Windows VT100 support

</td>
</tr>
</table>

### 🏗️ Clean Architecture
**Zero circular dependencies** with strict one-way imports:
```
core ← games & solvers ← strategies ← simulation ← reporting
```

---

## 🎨 Terminal Visual Guide

<div align="center">

### Color & Animation Scheme

</div>

<table>
<tr>
<th width="30%">Element</th>
<th width="35%">Visual Style</th>
<th width="35%">Meaning</th>
</tr>
<tr>
<td>🏷️ <b>Title Banner</b></td>
<td><code>╭─────────╮</code> Bright Cyan</td>
<td>Game name and section headers</td>
</tr>
<tr>
<td>📊 <b>Table Borders</b></td>
<td><code>┌─┬─┐</code> Dim Gray</td>
<td>Structural separation without clutter</td>
</tr>
<tr>
<td>🏷️ <b>Column Headers</b></td>
<td><b>Bold Yellow</b></td>
<td>Matrix actions, criteria names, keys</td>
</tr>
<tr>
<td>⭐ <b>Pure Nash (<code>★</code>)</b></td>
<td><b>Bright Green</b></td>
<td>Nash equilibrium cells in payoff matrix</td>
</tr>
<tr>
<td>✅ <b>Dominant Strategy</b></td>
<td><b>Bright Green</b></td>
<td>Best response regardless of opponent</td>
</tr>
<tr>
<td>⚠️ <b>No Equilibrium</b></td>
<td><code>none</code> Yellow</td>
<td>Zero pure-strategy equilibria found</td>
</tr>
<tr>
<td>🎪 <b>Mixed Equilibrium</b></td>
<td><b>Magenta</b></td>
<td>Theoretical probability distributions</td>
</tr>
<tr>
<td>🏆 <b>Best Strategy (<code>★ Best</code>)</b></td>
<td><b>Bold Green + <code>█</code> bar</b></td>
<td>Highest payoff across 1,000 rounds</td>
</tr>
<tr>
<td>⏳ <b>Progress Animation</b></td>
<td><code>⠋ ⠙ ⠹ ⠸ [████░░] 100%</code></td>
<td>Live spinner on TTY (clears after)</td>
</tr>
<tr>
<td>📦 <b>Performance Bars</b></td>
<td><code>█████░░░░░</code> 16-block scale</td>
<td>Relative comparison visualization</td>
</tr>
</table>

---

## 🎮 Implemented Games

<div align="center">

### 📋 All Available Games

</div>

<table>
<tr>
<th width="25%">🎮 Game</th>
<th width="15%">Type</th>
<th width="30%">CLI Command</th>
<th width="30%">Key Characteristics</th>
</tr>
<tr>
<td><b>🔒 Prisoner's Dilemma</b></td>
<td>2-Player Matrix</td>
<td><code>--game prisoners_dilemma</code></td>
<td>Mutual defection dominates cooperation</td>
</tr>
<tr>
<td><b>💑 Battle of the Sexes</b></td>
<td>2-Player Matrix</td>
<td><code>--game battle_of_the_sexes</code></td>
<td>Coordination game with 2 pure Nash equilibria</td>
</tr>
<tr>
<td><b>🦌 Stag Hunt</b></td>
<td>2-Player Matrix</td>
<td><code>--game stag_hunt</code></td>
<td>Cooperation risk vs. safe individual play</td>
</tr>
<tr>
<td><b>🪙 Matching Pennies</b></td>
<td>2-Player Matrix</td>
<td><code>--game matching_pennies</code></td>
<td>Zero-sum game with no pure Nash (only mixed)</td>
</tr>
<tr>
<td><b>🌾 Tragedy of Commons</b></td>
<td>3-Player Rule-Based</td>
<td><code>--game tragedy_of_the_commons</code></td>
<td>Resource depletion through overuse</td>
</tr>
<tr>
<td><b>🗳️ Voting</b></td>
<td>3-Player Rule-Based</td>
<td><code>--game voting</code></td>
<td>Majority rule with strategic voting</td>
</tr>
</table>

### 🚀 Running Individual Games

```bash
# List all games
python game_theory_showcase.py --list

# Run Prisoner's Dilemma
python game_theory_showcase.py --game prisoners_dilemma

# Run directly with Python (alternative)
python -c "from gametheory.games.prisoners_dilemma import create_game; from gametheory.reporting import report_game; report_game(create_game())"
```

---

## 💻 Technology Stack

<div align="center">

### Built with Python Standard Library + Type Safety

</div>

<table>
<tr>
<th width="30%">Technology</th>
<th width="70%">Role in Project</th>
</tr>
<tr>
<td>🐍 <b>Python 3.10+</b></td>
<td>Modern Python with <code>from __future__ import annotations</code> for full type hints and clean syntax</td>
</tr>
<tr>
<td>🔷 <b><code>abc</code></b> (Abstract Base Classes)</td>
<td>Enforces clean contracts via <code>Game</code> and <code>Strategy</code> abstract classes with <code>@abstractmethod</code></td>
</tr>
<tr>
<td>❄️ <b><code>dataclasses</code></b> (frozen=True)</td>
<td>Immutable result objects: <code>CriterionResult</code>, <code>MixedEquilibrium</code>, <code>SimulationResult</code>, <code>SimulationRow</code></td>
</tr>
<tr>
<td>🔁 <b><code>itertools.product</code></b></td>
<td>Cartesian-product profile generation across arbitrary numbers of players and actions</td>
</tr>
<tr>
<td>🎲 <b><code>random.Random(seed)</code></b></td>
<td>Isolated, reproducible RNG for simulations (never mutates global <code>random</code> state)</td>
</tr>
<tr>
<td>⚙️ <b><code>argparse</code> & <code>textwrap</code></b></td>
<td>Zero-dependency CLI with flags (<code>--game</code>, <code>--list</code>, <code>--color</code>, <code>--animate</code>) and formatted help text</td>
</tr>
<tr>
<td>🎨 <b><code>ctypes</code> + ANSI VT100</b></td>
<td>Enables Windows console virtual terminal colors with automatic non-TTY & ASCII fallbacks</td>
</tr>
<tr>
<td>✅ <b><code>pytest</code></b></td>
<td>Comprehensive automated test suite covering games, solvers, edge cases, and CLI output validation</td>
</tr>
<tr>
<td>📏 <b>Type Hints (PEP 484/585)</b></td>
<td>Full static typing with custom type aliases: <code>Action</code>, <code>Player</code>, <code>Profile</code>, <code>PayoffVector</code></td>
</tr>
<tr>
<td>🎯 <b>Zero External Dependencies*</b></td>
<td>Pure Python standard library implementation (*except <code>pytest</code> for testing)</td>
</tr>
</table>

---

## 🏗️ Architecture

<div align="center">

### 📂 Project Structure

</div>

```
game_theory_project/
│
├── 🎮 game_theory_showcase.py    # CLI entry point with argparse
├── 📖 README.md                  # This file!
├── 🚫 .gitignore
│
├── 📚 docs/
│   ├── report.md                 # Course report template
│   └── terminal_preview.svg      # Visual terminal preview for GitHub
│
├── ✅ tests/
│   ├── test_games.py             # Game creation & payoff validation
│   └── test_solvers.py           # Nash, dominance, mixed equilibrium
│
└── 📦 gametheory/                # Main package
    │
    ├── 🎯 core/                  # Foundation layer
    │   ├── game.py               # Game ABC & MatrixGame
    │   ├── types.py              # Type aliases & frozen dataclasses
    │   └── __init__.py           # Public API exports
    │
    ├── 🧮 solvers/               # Pure-function algorithms
    │   ├── criteria.py           # maximax, maximin
    │   ├── dominance.py          # dominant_strategy
    │   ├── nash.py               # pure_nash
    │   ├── mixed.py              # mixed_equilibrium (2x2)
    │   └── __init__.py
    │
    ├── 🤖 strategies/            # Pluggable decision strategies
    │   ├── base.py               # Strategy ABC
    │   ├── builtin.py            # Random, Fixed, Mixed, etc.
    │   └── __init__.py
    │
    ├── 🔄 simulation.py          # Repeated-play simulator
    │
    ├── 🎮 games/                 # Game implementations
    │   ├── prisoners_dilemma.py
    │   ├── battle_of_sexes.py
    │   ├── stag_hunt.py
    │   ├── matching_pennies.py
    │   ├── tragedy_of_commons.py
    │   ├── voting.py
    │   └── __init__.py           # REGISTRY for auto-discovery
    │
    └── 🎨 reporting/             # Terminal UI & output
        ├── console.py            # Styled reports with colors
        └── __init__.py
```

### 🔗 Dependency Flow

<div align="center">

```mermaid
graph LR
    A[🎯 core] --> B[🎮 games]
    A --> C[🧮 solvers]
    A --> D[🤖 strategies]
    B --> E[🔄 simulation]
    C --> E
    D --> E
    E --> F[🎨 reporting]
    
    style A fill:#4A90E2,stroke:#2E5C8A,color:#fff
    style B fill:#50C878,stroke:#2E7D4E,color:#fff
    style C fill:#9B59B6,stroke:#6C3483,color:#fff
    style D fill:#F39C12,stroke:#A56A0D,color:#fff
    style E fill:#E74C3C,stroke:#992D22,color:#fff
    style F fill:#1ABC9C,stroke:#117A65,color:#fff
```

**Strictly one-way:** No circular imports! Clean, testable, maintainable.

</div>

---

## 🧪 Testing & Development

### Run All Tests

```bash
# Verbose output with test names
python -m pytest -v

# With coverage report
python -m pytest --cov=gametheory --cov-report=term-missing

# Run specific test file
python -m pytest tests/test_games.py -v
```

### Test Solvers Directly

```bash
# Test Nash equilibrium on Stag Hunt
python -c "
from gametheory.games.stag_hunt import create_game
from gametheory.solvers import pure_nash, mixed_equilibrium
game = create_game()
print('Pure Nash:', pure_nash(game))
print('Mixed Nash:', mixed_equilibrium(game))
"

# Test dominant strategies on Prisoner's Dilemma
python -c "
from gametheory.games.prisoners_dilemma import create_game
from gametheory.solvers import dominant_strategy
game = create_game()
print('Player 1 Dominant:', dominant_strategy(game, 0))
print('Player 2 Dominant:', dominant_strategy(game, 1))
"
```

### Run Custom Simulations

```bash
# 10,000 rounds with different strategies
python -c "
import random
from gametheory.games.prisoners_dilemma import create_game
from gametheory.strategies import DominantStrategy, RandomStrategy, MaximinStrategy
from gametheory.simulation import simulate

game = create_game()
rng = random.Random(123)

# Dominant vs Random
result1 = simulate(game, [DominantStrategy(), RandomStrategy()], rounds=10000, rng=rng)
print('Dominant vs Random:', result1.average_payoffs)

# Maximin vs Maximin
result2 = simulate(game, [MaximinStrategy(), MaximinStrategy()], rounds=10000, rng=rng)
print('Maximin vs Maximin:', result2.average_payoffs)
"
```

---

## ➕ Adding New Games

Adding a game is **incredibly simple** - just two steps!

### Step 1️⃣: Create a Game Module

Create `gametheory/games/your_game.py`:

```python
from gametheory.core import Game, MatrixGame

def create_game() -> Game:
    """Create a Rock-Paper-Scissors game instance."""
    actions = ("Rock", "Paper", "Scissors")
    
    return MatrixGame(
        name="Rock-Paper-Scissors",
        action_sets=(actions, actions),
        payoff_table={
            ("Rock", "Rock"): (0, 0),
            ("Rock", "Paper"): (-1, 1),
            ("Rock", "Scissors"): (1, -1),
            ("Paper", "Rock"): (1, -1),
            ("Paper", "Paper"): (0, 0),
            ("Paper", "Scissors"): (-1, 1),
            ("Scissors", "Rock"): (-1, 1),
            ("Scissors", "Paper"): (1, -1),
            ("Scissors", "Scissors"): (0, 0),
        },
        description="Classic zero-sum simultaneous game",
    )
```

### Step 2️⃣: Register in the REGISTRY

Add one line to `gametheory/games/__init__.py`:

```python
from gametheory.games import (
    prisoners_dilemma,
    battle_of_sexes,
    # ... other games
    your_game,  # ← Add this import
)

REGISTRY: list[Game] = [
    prisoners_dilemma.create_game(),
    battle_of_sexes.create_game(),
    # ... other games
    your_game.create_game(),  # ← Add this registration
]
```

### ✅ That's it!

**No other code needs to change!** The showcase CLI, all solvers, simulation engine, and terminal UI will automatically work with your new game.

```bash
# Your game is now available!
python game_theory_showcase.py --game rock_paper_scissors
```

---

## 📊 Sample Output

<details>
<summary><b>🔒 Prisoner's Dilemma Output Example</b> (click to expand)</summary>

```
⠋ Analyzing & simulating Prisoner's Dilemma                    [████████████████] 100%

╭────────────────────────────────────────────────────────────────────────╮
│ Prisoner's Dilemma • 2-Player Matrix                                   │
╰────────────────────────────────────────────────────────────────────────╯

Two suspects choose independently to Cooperate or Defect; individual
temptation leads to mutual defection.

1. Payoff Structure:

┌─────────────┬────────────┬────────────┐
│ Player 1 \  │ Cooperate  │ Defect     │
│ Player 2    │            │            │
├─────────────┼────────────┼────────────┤
│ Cooperate   │ (3, 3)     │ (0, 5)     │
│ Defect      │ (5, 0)     │ (1, 1) ★   │
└─────────────┴────────────┴────────────┘

★ = Pure Nash Equilibrium

2. Single-Player Recommendations:

┌──────────┬─────────┬─────────┬────────────────────┐
│ Player   │ Maximax │ Maximin │ Dominant Strategy  │
├──────────┼─────────┼─────────┼────────────────────┤
│ Player 1 │ Defect  │ Defect  │ Defect             │
│ Player 2 │ Defect  │ Defect  │ Defect             │
└──────────┴─────────┴─────────┴────────────────────┘

3. Pure-Strategy Nash Equilibria:

(Defect, Defect)

4. Simulation (1000 rounds, seed=42, focal=Player 1, others=Random):

┌────────────────────────────┬──────────────────┬─────────────┐
│ Focal Strategy             │ Player 1 Avg     │ Performance │
│                            │ Payoff           │             │
├────────────────────────────┼──────────────────┼─────────────┤
│ Random (Uniform)           │ 2.2200           │ ███████░░░  │
│ Fixed Pure (Defect)        │ 2.9448           │ ██████████  │
│ Mixed (70% Defect / 30%    │ 2.4930           │ ████████░░  │
│ rest)                      │                  │             │
└────────────────────────────┴──────────────────┴─────────────┘

★ Best
```

</details>

<details>
<summary><b>🪙 Matching Pennies Output Example</b> (click to expand)</summary>

```
╭────────────────────────────────────────────────────────────────────────╮
│ Matching Pennies • 2-Player Matrix                                     │
╰────────────────────────────────────────────────────────────────────────╯

Classic zero-sum game: Player 1 wins if both choose the same side; Player
2 wins if they differ.

1. Payoff Structure:

┌─────────────┬────────────┬────────────┐
│ Player 1 \  │ Heads      │ Tails      │
│ Player 2    │            │            │
├─────────────┼────────────┼────────────┤
│ Heads       │ (1, -1)    │ (-1, 1)    │
│ Tails       │ (-1, 1)    │ (1, -1)    │
└─────────────┴────────────┴────────────┘

2. Single-Player Recommendations:

┌──────────┬─────────┬─────────┬────────────────────┐
│ Player   │ Maximax │ Maximin │ Dominant Strategy  │
├──────────┼─────────┼─────────┼────────────────────┤
│ Player 1 │ Heads   │ Heads   │ none               │
│ Player 2 │ Heads   │ Heads   │ none               │
└──────────┴─────────┴─────────┴────────────────────┘

3. Pure-Strategy Nash Equilibria:

none

3a. Mixed-Strategy Equilibrium (2x2 only):

Player 1: 50.0% Heads / 50.0% Tails → Expected payoff: 0.000
Player 2: 50.0% Heads / 50.0% Tails → Expected payoff: 0.000
```

</details>

---

## 📖 Documentation

### 📝 Core Concepts

<table>
<tr>
<td width="50%">

#### 🎯 Game Interface
Every game implements:
- `name: str` - Display name
- `players: tuple[int, ...]` - Player indices
- `actions(player)` - Legal actions
- `payoff(profile)` - Payoff vector
- `profiles()` - All action combinations

</td>
<td width="50%">

#### 🤖 Strategy Interface
Every strategy implements:
- `name: str` - Strategy identifier
- `choose(game, player, rng)` - Select action
- Pure strategies (deterministic)
- Mixed strategies (probability distribution)

</td>
</tr>
</table>

### 🔬 Solver Functions

| Function | Input | Output | Description |
|----------|-------|--------|-------------|
| `maximax(game, player)` | Game, Player | Action | Most optimistic choice |
| `maximin(game, player)` | Game, Player | Action | Most pessimistic/safe choice |
| `dominant_strategy(game, player, strict)` | Game, Player, bool | Action or None | Best response to all opponent actions |
| `pure_nash(game)` | Game | List[Profile] | All pure Nash equilibria |
| `mixed_equilibrium(game)` | 2x2 Game | MixedEquilibrium or None | Probability distributions for 2x2 games |

### 🎲 Built-in Strategies

| Strategy | Behavior | Use Case |
|----------|----------|----------|
| `RandomStrategy()` | Uniform random over all actions | Baseline comparison |
| `FixedStrategy(action)` | Always plays specified action | Testing specific profiles |
| `MixedStrategy(probs)` | Probabilistic action selection | Implementing mixed Nash |
| `MaximaxStrategy()` | Plays maximax recommendation | Optimistic player |
| `MaximinStrategy()` | Plays maximin recommendation | Risk-averse player |
| `DominantStrategy(strict)` | Plays dominant if exists | Rational best response |

---

## 🎓 Educational Value

This project demonstrates:

✅ **Clean Software Architecture** - Abstract interfaces, dependency injection, zero circular imports  
✅ **Modern Python** - Type hints, dataclasses, abstract base classes, itertools  
✅ **Game Theory Algorithms** - Nash equilibrium, dominant strategies, mixed strategies, criteria  
✅ **Testing Best Practices** - Pytest, edge cases, reproducible tests  
✅ **User Experience** - Beautiful terminal UI, colors, animations, progress feedback  
✅ **Extensibility** - Add new games without modifying existing code  
✅ **Documentation** - Comprehensive README, inline comments, type annotations  

---

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

- 🎮 Add new classic games (Chicken, Coordination Game, etc.)
- 🧮 Implement additional solvers (Nash for n-players, iterative elimination)
- 🤖 Create new strategies (Tit-for-Tat, learning algorithms)
- 🎨 Enhance terminal UI (graphs, charts, more colors)
- ✅ Expand test coverage
- 📖 Improve documentation

---

## 📜 License

This project is available under the MIT License - see LICENSE file for details.

---

<div align="center">

### 🌟 Star this project if you find it useful!

**Made with ❤️ for Game Theory education**

</div>
