"""Maze file input/output."""

from maze_generator.models.maze import Maze


def load_maze(path: str) -> Maze:
    """Load a maze from a text file.

    File format:
        Line 1: "rows cols"
        Next `rows` lines: `cols` integers (0/1) for right walls.
        Next `rows` lines: `cols` integers (0/1) for bottom walls.
        Empty lines are ignored.

    Args:
        path: Path to the maze file.

    Returns:
        A Maze instance.

    Raises:
        ValueError: If the file content is invalid.
        OSError: If the file cannot be read.
    """
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        raise ValueError("Empty maze file")

    try:
        rows, cols = map(int, lines[0].split())
    except ValueError as exc:
        raise ValueError(
                "First line must contain two integers: rows cols"
            ) from exc

    if not (1 <= rows <= 50 and 1 <= cols <= 50):
        raise ValueError(f"Maze size must be 1..50, got {rows}x{cols}")

    expected = 1 + 2 * rows
    if len(lines) < expected:
        raise ValueError(f"Expected {expected} lines, got {len(lines)}")

    right_walls = []
    for i in range(rows):
        row = list(map(int, lines[1 + i].split()))
        if len(row) != cols:
            raise ValueError(
                f"Right wall row {i} has {len(row)} values, expected {cols}"
            )
        right_walls.append([bool(v) for v in row])

    bottom_walls = []
    for i in range(rows):
        row = list(map(int, lines[1 + rows + i].split()))
        if len(row) != cols:
            raise ValueError(
                f"Bottom wall row {i} has {len(row)} values, expected {cols}"
            )
        bottom_walls.append([bool(v) for v in row])

    return Maze(
        rows=rows,
        cols=cols,
        right_walls=right_walls,
        bottom_walls=bottom_walls,
    )


def save_maze(maze: Maze, path: str) -> None:
    """Save a maze to a text file in the same format as load_maze."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{maze.rows} {maze.cols}\n")
        for row in maze.right_walls:
            f.write(" ".join("1" if w else "0" for w in row) + "\n")
        f.write("\n")
        for row in maze.bottom_walls:
            f.write(" ".join("1" if w else "0" for w in row) + "\n")
