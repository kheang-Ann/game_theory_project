"""Styled console reporting for analyzed and simulated games."""

from __future__ import annotations

import os
import random
import sys
import textwrap
import time
from dataclasses import dataclass
from typing import Sequence, TextIO

from gametheory.core import Action, Game, MixedEquilibrium, TOL
from gametheory.simulation import DEFAULT_ROUNDS, DEFAULT_SEED, simulate
from gametheory.solvers import (
    dominant_strategy,
    maximax,
    maximin,
    mixed_equilibrium,
    pure_nash,
)
from gametheory.strategies import FixedStrategy, MixedStrategy, RandomStrategy

_BANNER_WIDTH = 72


@dataclass(frozen=True)
class SimulationRow:
    """Single row of the focal-player simulation summary table."""

    label: str
    focal_average: float
    all_averages: tuple[float, ...]


@dataclass(frozen=True)
class _Palette:
    """ANSI escape codes (all empty when color output is disabled)."""

    enabled: bool
    reset: str = ""
    bold: str = ""
    dim: str = ""
    border: str = ""
    banner: str = ""
    title: str = ""
    section: str = ""
    header: str = ""
    good: str = ""
    warn: str = ""
    accent: str = ""
    highlight: str = ""

    @classmethod
    def create(cls, enabled: bool) -> _Palette:
        if not enabled:
            return cls(enabled=False)
        return cls(
            enabled=True,
            reset="\033[0m",
            bold="\033[1m",
            dim="\033[2m",
            border="\033[90m",
            banner="\033[1;96m",
            title="\033[1;97m",
            section="\033[1;36m",
            header="\033[1;33m",
            good="\033[92m",
            warn="\033[33m",
            accent="\033[95m",
            highlight="\033[1;92m",
        )


@dataclass(frozen=True)
class _BoxChars:
    """Box-drawing character set (Unicode with ASCII fallback)."""

    tl: str
    tr: str
    bl: str
    br: str
    h: str
    v: str
    lj: str
    rj: str
    tj: str
    bj: str
    cj: str
    ctl: str
    ctr: str
    cbl: str
    cbr: str
    star: str
    bar: str
    empty: str
    bullet: str
    spinner: tuple[str, ...]

    @classmethod
    def for_stream(cls, unicode_ok: bool) -> _BoxChars:
        if unicode_ok:
            return cls(
                tl="┌",
                tr="┐",
                bl="└",
                br="┘",
                h="─",
                v="│",
                lj="├",
                rj="┤",
                tj="┬",
                bj="┴",
                cj="┼",
                ctl="╭",
                ctr="╮",
                cbl="╰",
                cbr="╯",
                star="★",
                bar="█",
                empty="░",
                bullet="•",
                spinner=("⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"),
            )
        return cls(
            tl="+",
            tr="+",
            bl="+",
            br="+",
            h="-",
            v="|",
            lj="+",
            rj="+",
            tj="+",
            bj="+",
            cj="+",
            ctl="+",
            ctr="+",
            cbl="+",
            cbr="+",
            star="*",
            bar="#",
            empty="-",
            bullet="-",
            spinner=("|", "/", "-", "\\"),
        )


def _enable_windows_ansi() -> None:
    """Enable virtual terminal processing on Windows consoles when available."""
    if os.name != "nt":
        return
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass


def _should_use_color(stream: TextIO, color: bool | None) -> bool:
    """Resolve whether ANSI colors should be emitted for `stream`."""
    if color is not None:
        return color
    if os.environ.get("NO_COLOR") is not None:
        return False
    if os.environ.get("FORCE_COLOR") is not None:
        return True
    if hasattr(stream, "isatty") and stream.isatty():
        return True
    if stream is sys.__stdout__:
        ide_vars = ("WT_SESSION", "TERM_PROGRAM", "COLORTERM", "PYCHARM_HOSTED", "ANSICON")
        return any(var in os.environ for var in ide_vars)
    return False


def _supports_unicode(stream: TextIO) -> bool:
    """Check whether `stream` can encode Unicode box-drawing characters."""
    encoding = getattr(stream, "encoding", None) or "utf-8"
    try:
        "╭─│★█░•⠋".encode(encoding)
        return True
    except (LookupError, UnicodeEncodeError):
        return False


def _paint(text: str, style: str, palette: _Palette) -> str:
    """Wrap `text` in `style` ANSI sequence if color is enabled."""
    if not palette.enabled or not style:
        return text
    return f"{style}{text}{palette.reset}"


def _fmt_num(value: float) -> str:
    """Format whole numbers without '.0' and non-integers to 2 decimal places."""
    if abs(value - round(value)) <= TOL:
        return str(int(round(value)))
    return f"{value:.2f}"


def _fmt_payoff(payoffs: tuple[float, ...]) -> str:
    """Format a payoff tuple like '(3, 3)'."""
    return "(" + ", ".join(_fmt_num(v) for v in payoffs) + ")"


def _render_box_table(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    alignments: Sequence[str],
    palette: _Palette,
    box: _BoxChars,
    indent: str = "  ",
    header_styles: Sequence[str] | None = None,
    cell_styles: Sequence[Sequence[str]] | None = None,
) -> list[str]:
    """Render a cleanly aligned box-drawn table with optional per-cell ANSI styles."""
    col_count = len(headers)
    widths = [
        max(len(headers[i]), *(len(row[i]) for row in rows)) if rows else len(headers[i])
        for i in range(col_count)
    ]

    def border_line(left: str, mid: str, right: str) -> str:
        segments = mid.join(box.h * (w + 2) for w in widths)
        return indent + _paint(f"{left}{segments}{right}", palette.border, palette)

    vbar = _paint(box.v, palette.border, palette)

    header_cells: list[str] = []
    for i, (text, width) in enumerate(zip(headers, widths)):
        padded = f"{text:^{width}}"
        style = header_styles[i] if header_styles is not None else palette.header
        header_cells.append(_paint(padded, style, palette))

    lines = [
        border_line(box.tl, box.tj, box.tr),
        f"{indent}{vbar} " + f" {vbar} ".join(header_cells) + f" {vbar}",
        border_line(box.lj, box.cj, box.rj),
    ]

    for r_idx, row in enumerate(rows):
        formatted_cells: list[str] = []
        for c_idx, (val, width, align) in enumerate(zip(row, widths, alignments)):
            padded = f"{val:{align}{width}}"
            style = cell_styles[r_idx][c_idx] if cell_styles is not None else ""
            formatted_cells.append(_paint(padded, style, palette))
        lines.append(f"{indent}{vbar} " + f" {vbar} ".join(formatted_cells) + f" {vbar}")

    lines.append(border_line(box.bl, box.bj, box.br))
    return lines


def _format_matrix(
    game: Game,
    nash_set: set[tuple[Action, ...]],
    palette: _Palette,
    box: _BoxChars,
) -> list[str]:
    """Render a boxed payoff matrix for a 2-player game, highlighting Nash cells."""
    row_actions = game.actions(0)
    col_actions = game.actions(1)

    corner = f"{game.player_label(0)} \\ {game.player_label(1)}"
    headers = [corner, *col_actions]
    rows: list[list[str]] = []
    styles: list[list[str]] = []

    for r in row_actions:
        row_vals = [r]
        row_style = [palette.bold]
        for c in col_actions:
            payoff_str = _fmt_payoff(game.payoff((r, c)))
            is_nash = (r, c) in nash_set
            row_vals.append(f"{payoff_str} {box.star}" if is_nash else payoff_str)
            row_style.append(palette.good if is_nash else "")
        rows.append(row_vals)
        styles.append(row_style)

    alignments = ["<", *("^" for _ in col_actions)]
    header_styles = [palette.dim, *(palette.header for _ in col_actions)]
    table = _render_box_table(
        headers=headers,
        rows=rows,
        alignments=alignments,
        palette=palette,
        box=box,
        header_styles=header_styles,
        cell_styles=styles,
    )
    if nash_set:
        legend = _paint(f"  {box.star} = Pure Nash Equilibrium", palette.dim, palette)
        table.append(legend)
    return table


def _format_multiplayer_structure(
    game: Game, palette: _Palette, box: _BoxChars
) -> list[str]:
    """Render parameters and action sets for a multiplayer (>2) game."""
    rows: list[list[str]] = [
        [
            f"Players ({len(game.players)})",
            ", ".join(game.player_label(p) for p in game.players),
        ]
    ]
    action_sets = [game.actions(p) for p in game.players]
    if len(set(action_sets)) == 1:
        rows.append(["Actions (all)", ", ".join(action_sets[0])])
    else:
        for p in game.players:
            rows.append([f"Actions ({game.player_label(p)})", ", ".join(game.actions(p))])

    for key, val in game.parameters.items():
        rows.append([key, val])

    styles = [[palette.bold, ""] for _ in rows]
    return _render_box_table(
        headers=("Parameter", "Details"),
        rows=rows,
        alignments=("<", "<"),
        palette=palette,
        box=box,
        cell_styles=styles,
    )


def _fallback_mixed_probs(
    game: Game, focal_player: int, maximin_action: Action
) -> dict[Action, float]:
    """Build 70% maximin + 30% uniform-over-others fallback distribution."""
    actions = game.actions(focal_player)
    if len(actions) == 1:
        return {actions[0]: 1.0}
    other_weight = 0.30 / (len(actions) - 1)
    return {
        action: (0.70 if action == maximin_action else other_weight)
        for action in actions
    }


def _format_mixed_probs(game: Game, eq: MixedEquilibrium) -> str:
    """Format mixed equilibrium probabilities per player."""
    parts: list[str] = []
    for player, dist in zip(game.players, eq.probabilities):
        entries = ", ".join(
            f"{action}: {dist[action]:.2%}" for action in game.actions(player)
        )
        parts.append(f"{game.player_label(player)} [{entries}]")
    return " | ".join(parts)


def run_focal_simulations(
    game: Game,
    mixed_eq: MixedEquilibrium | None,
    rounds: int = DEFAULT_ROUNDS,
    seed: int = DEFAULT_SEED,
) -> list[SimulationRow]:
    """Simulate Random, Fixed Pure (maximin), and Mixed strategies for player 0."""
    focal = game.players[0]
    focal_maximin = maximin(game, focal)
    others = [RandomStrategy() for _ in game.players[1:]]

    if mixed_eq is not None:
        mixed_probs = mixed_eq.probabilities[focal]
        mixed_label = "Mixed (Equilibrium)"
    else:
        mixed_probs = _fallback_mixed_probs(game, focal, focal_maximin)
        mixed_label = f"Mixed (70% {focal_maximin} / 30% rest)"

    cases = [
        ("Random (Uniform)", RandomStrategy()),
        (f"Fixed Pure ({focal_maximin})", FixedStrategy(focal_maximin)),
        (mixed_label, MixedStrategy(mixed_probs)),
    ]

    rows: list[SimulationRow] = []
    for label, focal_strategy in cases:
        result = simulate(
            game,
            [focal_strategy, *others],
            rounds=rounds,
            rng=random.Random(seed),
        )
        rows.append(
            SimulationRow(
                label=label,
                focal_average=result.average_payoffs[focal],
                all_averages=result.average_payoffs,
            )
        )
    return rows


def _render_banner(title: str, palette: _Palette, box: _BoxChars) -> list[str]:
    """Render a rounded/boxed title banner."""
    inner_w = _BANNER_WIDTH - 2
    top = _paint(f"{box.ctl}{box.h * inner_w}{box.ctr}", palette.banner, palette)
    v = _paint(box.v, palette.banner, palette)
    title_text = _paint(f"{title:^{inner_w}}", palette.title, palette)
    bottom = _paint(f"{box.cbl}{box.h * inner_w}{box.cbr}", palette.banner, palette)
    return [top, f"{v}{title_text}{v}", bottom]


def _prepare_stream(
    stream: TextIO | None,
    color: bool | None,
) -> tuple[TextIO, bool, bool]:
    """Resolve target stream, color mode, and Unicode capability."""
    target = stream if stream is not None else sys.stdout
    use_color = _should_use_color(target, color)
    if use_color:
        _enable_windows_ansi()
    return target, use_color, _supports_unicode(target)


def format_game_list(
    entries: Sequence[tuple[str, Game]],
    *,
    color: bool = False,
    unicode_box: bool = True,
) -> str:
    """Build a styled table listing available CLI game keys and metadata."""
    palette = _Palette.create(color)
    box = _BoxChars.for_stream(unicode_box)

    lines = _render_banner("Available Showcase Games", palette, box)
    lines.append("")

    rows: list[list[str]] = []
    styles: list[list[str]] = []
    for key, game in entries:
        mode = "2-player matrix" if len(game.players) == 2 else f"{len(game.players)}-player rule"
        rows.append([key, game.name, mode])
        styles.append([palette.good, palette.bold, palette.dim])

    lines.extend(
        _render_box_table(
            headers=("CLI Key", "Game Name", "Type"),
            rows=rows,
            alignments=("<", "<", "<"),
            palette=palette,
            box=box,
            cell_styles=styles,
        )
    )
    lines.append("")
    hint = _paint("python game_theory_showcase.py --game <CLI Key>", palette.section, palette)
    lines.append(f"  Run one game : {hint}")
    lines.append(f"  Run all games: {_paint('python game_theory_showcase.py', palette.section, palette)}")
    return "\n".join(lines)


def report_game_list(
    entries: Sequence[tuple[str, Game]],
    stream: TextIO | None = None,
    color: bool | None = None,
) -> None:
    """Print the styled list of available showcase games."""
    target, use_color, unicode_ok = _prepare_stream(stream, color)
    print(
        format_game_list(entries, color=use_color, unicode_box=unicode_ok),
        file=target,
    )


def _performance_bar(
    value: float,
    min_val: float,
    max_val: float,
    box: _BoxChars,
) -> str:
    """Build a 16-character relative payoff bar."""
    width = 16
    if min_val >= 0.0 and max_val > TOL:
        filled = round(width * value / max_val)
    elif max_val - min_val > TOL:
        filled = round(2 + (width - 2) * (value - min_val) / (max_val - min_val))
    else:
        filled = width // 2
    filled = max(0, min(width, filled))
    return f"{box.bar * filled}{box.empty * (width - filled)}"


def _animate_progress(
    label: str,
    stream: TextIO,
    palette: _Palette,
    box: _BoxChars,
    frame_delay: float = 0.025,
) -> None:
    """Display a brief inline spinner and progress bar, then clear the line."""
    steps = 8
    bar_width = 12
    last_len = 0
    for step in range(1, steps + 1):
        pct = int(step * 100 / steps)
        filled = int(bar_width * step / steps)
        bar_str = f"{box.bar * filled}{box.empty * (bar_width - filled)}"
        spin = box.spinner[(step - 1) % len(box.spinner)]
        plain = f"  {spin} {label}  [{bar_str}] {pct:>3}%"
        last_len = max(last_len, len(plain))
        styled = (
            f"  {_paint(spin, palette.banner, palette)} "
            f"{_paint(label, palette.dim, palette)}  "
            f"[{_paint(bar_str, palette.good, palette)}] "
            f"{_paint(f'{pct:>3}%', palette.header, palette)}"
        )
        stream.write("\r" + styled)
        stream.flush()
        time.sleep(frame_delay)

    stream.write("\r" + (" " * last_len) + "\r")
    stream.flush()


def format_game_report(
    game: Game,
    rounds: int = DEFAULT_ROUNDS,
    seed: int = DEFAULT_SEED,
    *,
    color: bool = False,
    unicode_box: bool = True,
) -> str:
    """Build the complete console report string for a single game."""
    palette = _Palette.create(color)
    box = _BoxChars.for_stream(unicode_box)

    mode_tag = f"{len(game.players)}-Player Matrix" if len(game.players) == 2 else f"{len(game.players)}-Player Rule"
    banner_title = f"{game.name}  {box.bullet}  {mode_tag}"
    lines = _render_banner(banner_title, palette, box)
    if game.description:
        for wrapped in textwrap.wrap(game.description, width=_BANNER_WIDTH - 2):
            lines.append("  " + _paint(wrapped, palette.dim, palette))

    nash_profiles = pure_nash(game)
    nash_set = set(nash_profiles)

    lines.append("")
    lines.append(_paint("1. Payoff Structure:", palette.section, palette))
    if len(game.players) == 2:
        lines.extend(_format_matrix(game, nash_set, palette, box))
    else:
        lines.extend(_format_multiplayer_structure(game, palette, box))

    lines.append("")
    lines.append(_paint("2. Single-Player Recommendations:", palette.section, palette))
    rec_headers = ("Player", "Maximax", "Maximin", "Dominant Strategy")
    rec_rows: list[list[str]] = []
    rec_styles: list[list[str]] = []
    for player in game.players:
        dom = dominant_strategy(game, player)
        dom_text = dom if dom is not None else "no dominant strategy"
        dom_style = palette.good if dom is not None else palette.dim
        rec_rows.append(
            [
                game.player_label(player),
                maximax(game, player),
                maximin(game, player),
                dom_text,
            ]
        )
        rec_styles.append([palette.bold, "", "", dom_style])

    lines.extend(
        _render_box_table(
            headers=rec_headers,
            rows=rec_rows,
            alignments=("<", "<", "<", "<"),
            palette=palette,
            box=box,
            cell_styles=rec_styles,
        )
    )

    lines.append("")
    lines.append(_paint("3. Equilibria:", palette.section, palette))
    if nash_profiles:
        nash_text = ", ".join("(" + ", ".join(p) + ")" for p in nash_profiles)
        nash_style = palette.good
    else:
        nash_text = "none"
        nash_style = palette.warn

    mixed_eq = mixed_equilibrium(game)
    eq_rows: list[list[str]] = [["Pure Nash Equilibria", nash_text]]
    eq_styles: list[list[str]] = [[palette.bold, nash_style]]

    if mixed_eq is not None:
        eq_rows.append(["Mixed Equilibrium", _format_mixed_probs(game, mixed_eq)])
        eq_styles.append([palette.bold, palette.accent])
        eq_rows.append(["Mixed Expected Payoffs", _fmt_payoff(mixed_eq.expected_payoffs)])
        eq_styles.append([palette.bold, palette.accent])
    else:
        eq_rows.append(["Mixed Equilibrium", "n/a"])
        eq_styles.append([palette.bold, palette.dim])

    lines.extend(
        _render_box_table(
            headers=("Equilibrium Concept", "Outcome"),
            rows=eq_rows,
            alignments=("<", "<"),
            palette=palette,
            box=box,
            cell_styles=eq_styles,
        )
    )

    lines.append("")
    sim_heading = (
        f"4. Simulation ({rounds} rounds, seed={seed}, focal={game.player_label(0)}, "
        "others=Random):"
    )
    lines.append(_paint(sim_heading, palette.section, palette))

    sim_rows = run_focal_simulations(game, mixed_eq, rounds=rounds, seed=seed)
    min_avg = min(r.focal_average for r in sim_rows)
    best_avg = max(r.focal_average for r in sim_rows)
    sim_headers = ("Focal Strategy", f"{game.player_label(0)} Avg Payoff", "Performance")
    table_rows: list[list[str]] = []
    table_styles: list[list[str]] = []
    for sim_row in sim_rows:
        is_best = abs(sim_row.focal_average - best_avg) <= TOL
        badge = f" {box.star} Best" if is_best else "       "
        avg_text = f"{sim_row.focal_average:.4f}"
        bar_text = _performance_bar(sim_row.focal_average, min_avg, best_avg, box) + badge
        row_style = palette.highlight if is_best else ""
        bar_style = palette.highlight if is_best else palette.dim
        table_rows.append([sim_row.label, avg_text, bar_text])
        table_styles.append([row_style, row_style, bar_style])

    lines.extend(
        _render_box_table(
            headers=sim_headers,
            rows=table_rows,
            alignments=("<", ">", "<"),
            palette=palette,
            box=box,
            cell_styles=table_styles,
        )
    )
    lines.append("")
    return "\n".join(lines)


def report_game(
    game: Game,
    rounds: int = DEFAULT_ROUNDS,
    seed: int = DEFAULT_SEED,
    stream: TextIO | None = None,
    color: bool | None = None,
    animate: bool | None = None,
) -> None:
    """Print the formatted analysis and simulation report for `game`."""
    target, use_color, unicode_ok = _prepare_stream(stream, color)
    should_animate = (
        animate
        if animate is not None
        else bool(hasattr(target, "isatty") and target.isatty())
    )
    if should_animate:
        palette = _Palette.create(use_color)
        box = _BoxChars.for_stream(unicode_ok)
        _animate_progress(f"Analyzing & simulating {game.name}", target, palette, box)

    print(
        format_game_report(
            game,
            rounds=rounds,
            seed=seed,
            color=use_color,
            unicode_box=unicode_ok,
        ),
        file=target,
    )
