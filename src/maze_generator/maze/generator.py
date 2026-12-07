"""Perfect maze generation using Eller's algorithm."""

import random

from maze_generator.models.maze import Maze


def generate_maze(rows: int, cols: int, seed: int | None = None) -> Maze:
    """Generate a perfect maze of the given size using Eller's algorithm.

    Args:
        rows: Number of rows (1..50).
        cols: Number of columns (1..50).
        seed: Optional random seed for reproducibility.

    Returns:
        A perfect Maze: connected, no loops, exactly one path between any
        two cells.
    """
    if not (1 <= rows <= 50 and 1 <= cols <= 50):
        raise ValueError(f"Maze size must be 1..50, got {rows}x{cols}")

    rng = random.Random(seed)

    right_walls = [[True] * cols for _ in range(rows)]
    bottom_walls = [[True] * cols for _ in range(rows)]

    # set_id[j] = set number for the current row's column j
    set_id = list(range(cols))
    next_set = cols

    for row in range(rows):
        # 1. Randomly add right passages between cells in different sets.
        for col in range(cols - 1):
            if set_id[col] != set_id[col + 1] and rng.random() < 0.5:
                right_walls[row][col] = False
                old_set = set_id[col + 1]
                new_set = set_id[col]
                for k in range(cols):
                    if set_id[k] == old_set:
                        set_id[k] = new_set

        # Last row: join all remaining sets horizontally.
        if row == rows - 1:
            for col in range(cols - 1):
                if set_id[col] != set_id[col + 1]:
                    right_walls[row][col] = False
                    old_set = set_id[col + 1]
                    new_set = set_id[col]
                    for k in range(cols):
                        if set_id[k] == old_set:
                            set_id[k] = new_set
            break

        # 2. For each set, open at least one bottom passage.
        set_members: dict[int, list[int]] = {}
        for col in range(cols):
            set_members.setdefault(set_id[col], []).append(col)

        next_row_set = [0] * cols
        for members in set_members.values():
            # At least one cell must go down
            down = rng.sample(members, k=1)
            for col in members:
                if col in down or rng.random() < 0.5:
                    bottom_walls[row][col] = False
                    next_row_set[col] = set_id[col]
                else:
                    next_row_set[col] = next_set
                    next_set += 1

        set_id = next_row_set

    return Maze(
        rows=rows,
        cols=cols,
        right_walls=right_walls,
        bottom_walls=bottom_walls,
    )
