"""Maze data model."""

from dataclasses import dataclass, field


@dataclass
class Maze:
    """Represents a maze with thin walls.

    Attributes:
        rows: Number of rows in the maze.
        cols: Number of columns in the maze.
        right_walls: 2D list where right_walls[i][j] is True if there is
            a wall to the right of cell (i, j).
        bottom_walls: 2D list where bottom_walls[i][j] is True if there is
            a wall below cell (i, j).
    """

    rows: int
    cols: int
    right_walls: list[list[bool]] = field(default_factory=list)
    bottom_walls: list[list[bool]] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate dimensions and initialize walls if empty."""
        if not (1 <= self.rows <= 50 and 1 <= self.cols <= 50):
            raise ValueError(
                        "Maze size must be between 1 and 50, "
                        f"got {self.rows}x{self.cols}"
                    )
        if not self.right_walls:
            self.right_walls = [[False] * self.cols for _ in range(self.rows)]
        if not self.bottom_walls:
            self.bottom_walls = [[False] * self.cols for _ in range(self.rows)]
        self._validate_walls()

    def _validate_walls(self) -> None:
        """Ensure wall matrices match maze dimensions."""
        if len(self.right_walls) != self.rows:
            raise ValueError("right_walls row count mismatch")
        if len(self.bottom_walls) != self.rows:
            raise ValueError("bottom_walls row count mismatch")
        for i in range(self.rows):
            if len(self.right_walls[i]) != self.cols:
                raise ValueError(f"right_walls col count mismatch at row {i}")
            if len(self.bottom_walls[i]) != self.cols:
                raise ValueError(f"bottom_walls col count mismatch at row {i}")

    def has_wall_right(self, row: int, col: int) -> bool:
        """Return True if there is a wall to the right of cell (row, col)."""
        if col == self.cols - 1:
            return True
        return self.right_walls[row][col]

    def has_wall_bottom(self, row: int, col: int) -> bool:
        """Return True if there is a wall below cell (row, col)."""
        if row == self.rows - 1:
            return True
        return self.bottom_walls[row][col]

    def has_wall_left(self, row: int, col: int) -> bool:
        """Return True if there is a wall to the left of cell (row, col)."""
        if col == 0:
            return True
        return self.right_walls[row][col - 1]

    def has_wall_top(self, row: int, col: int) -> bool:
        """Return True if there is a wall above cell (row, col)."""
        if row == 0:
            return True
        return self.bottom_walls[row - 1][col]
