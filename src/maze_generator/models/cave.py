"""Cave data model."""

from dataclasses import dataclass, field


@dataclass
class Cave:
    """Represents a cave grid for cellular automaton generation.

    Attributes:
        rows: Number of rows (1..50).
        cols: Number of columns (1..50).
        cells: 2D list where True represents an alive (wall) cell and
            False represents a dead (empty) cell.
    """

    rows: int
    cols: int
    cells: list[list[bool]] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate dimensions and initialize empty cells if omitted."""
        if not (1 <= self.rows <= 50 and 1 <= self.cols <= 50):
            raise ValueError(
                f"Cave size must be between 1 and 50, "
                f"got {self.rows}x{self.cols}"
            )
        if not self.cells:
            self.cells = [[False] * self.cols for _ in range(self.rows)]
        self._validate_cells()

    def _validate_cells(self) -> None:
        """Ensure cell matrix dimensions match rows and cols."""
        if len(self.cells) != self.rows:
            raise ValueError("cells row count mismatch")
        for i in range(self.rows):
            if len(self.cells[i]) != self.cols:
                raise ValueError(f"cells col count mismatch at row {i}")

    def is_alive(self, row: int, col: int) -> bool:
        """Return True if cell is alive; out-of-bounds cells are alive."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.cells[row][col]
        return True
