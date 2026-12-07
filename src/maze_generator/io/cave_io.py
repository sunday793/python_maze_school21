"""Cave file input/output."""

from maze_generator.models.cave import Cave


def load_cave(path: str) -> Cave:
    """Load a cave from a text file.

    File format:
        Line 1: "rows cols"
        Next `rows` lines: `cols` integers (0/1) for dead/alive cells.
        Empty lines are ignored.

    Args:
        path: Path to the cave file.

    Returns:
        A Cave instance.

    Raises:
        ValueError: If the file format or dimensions are invalid.
        OSError: If the file cannot be read.
    """
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        raise ValueError("Empty cave file")

    try:
        rows, cols = map(int, lines[0].split())
    except ValueError as exc:
        raise ValueError(
            "First line must contain two integers: rows cols"
        ) from exc

    if not (1 <= rows <= 50 and 1 <= cols <= 50):
        raise ValueError(f"Cave size must be 1..50, got {rows}x{cols}")

    expected = 1 + rows
    if len(lines) < expected:
        raise ValueError(f"Expected {expected} lines, got {len(lines)}")

    cells: list[list[bool]] = []
    for i in range(rows):
        values = list(map(int, lines[1 + i].split()))
        if len(values) != cols:
            raise ValueError(
                f"Cave row {i} has {len(values)} values, expected {cols}"
            )
        if any(v not in (0, 1) for v in values):
            raise ValueError(f"Cave row {i} must contain only 0 or 1")
        cells.append([bool(v) for v in values])

    return Cave(rows=rows, cols=cols, cells=cells)


def save_cave(cave: Cave, path: str) -> None:
    """Save a cave to a text file in the same format as load_cave."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{cave.rows} {cave.cols}\n")
        for row in cave.cells:
            f.write(" ".join("1" if c else "0" for c in row) + "\n")
