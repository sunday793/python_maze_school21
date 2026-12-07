"""Cellular automaton logic for cave generation."""

import random

from maze_generator.models.cave import Cave


def generate_random_cave(
    rows: int, cols: int, chance: float, seed: int | None = None
) -> Cave:
    """Initialize a cave randomly.

    Args:
        rows: Number of rows (1..50).
        cols: Number of columns (1..50).
        chance: Probability (0.0..1.0) that a cell starts alive.
        seed: Optional random seed for reproducibility.

    Returns:
        A randomly initialized Cave.

    Raises:
        ValueError: If size or chance is out of range.
    """
    if not (0.0 <= chance <= 1.0):
        raise ValueError(f"Chance must be in [0.0, 1.0], got {chance}")

    rng = random.Random(seed)
    cells = [
        [rng.random() < chance for _ in range(cols)] for _ in range(rows)
    ]
    return Cave(rows=rows, cols=cols, cells=cells)


def count_alive_neighbors(cave: Cave, row: int, col: int) -> int:
    """Count alive neighbors among the 8 surrounding cells.

    Cells outside the cave borders are considered alive.
    """
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            if cave.is_alive(row + dr, col + dc):
                count += 1
    return count


def step(
    cave: Cave, birth_limit: int, death_limit: int
) -> tuple[Cave, bool]:
    """Perform one iteration of the cellular automaton.

    Args:
        cave: Current cave state.
        birth_limit: Dead cells with > birth_limit alive neighbors become
            alive (0..7).
        death_limit: Alive cells with < death_limit alive neighbors die
            (0..7).

    Returns:
        Tuple of (next_cave, changed), where changed is True if any cell
        flipped state.

    Raises:
        ValueError: If birth_limit or death_limit is outside 0..7.
    """
    if not (0 <= birth_limit <= 7):
        raise ValueError(f"birth_limit must be 0..7, got {birth_limit}")
    if not (0 <= death_limit <= 7):
        raise ValueError(f"death_limit must be 0..7, got {death_limit}")

    next_cells: list[list[bool]] = []
    changed = False

    for r in range(cave.rows):
        new_row: list[bool] = []
        for c in range(cave.cols):
            alive_neighbors = count_alive_neighbors(cave, r, c)
            current = cave.cells[r][c]
            if current:
                nxt = alive_neighbors >= death_limit
            else:
                nxt = alive_neighbors > birth_limit
            if nxt != current:
                changed = True
            new_row.append(nxt)
        next_cells.append(new_row)

    return Cave(rows=cave.rows, cols=cave.cols, cells=next_cells), changed
