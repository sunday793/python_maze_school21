"""Tests for Eller's maze generator."""

import pytest

from maze_generator.maze.generator import generate_maze
from maze_generator.maze.validator import is_perfect


@pytest.mark.parametrize(
    "rows,cols",
    [
        (1, 1),
        (1, 5),
        (5, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (10, 10),
        (5, 10),
        (10, 5),
        (20, 20),
    ],
)
def test_generated_maze_is_perfect(rows: int, cols: int) -> None:
    maze = generate_maze(rows, cols, seed=42)
    assert maze.rows == rows
    assert maze.cols == cols
    assert is_perfect(maze) is True


def test_deterministic_with_seed() -> None:
    a = generate_maze(10, 10, seed=123)
    b = generate_maze(10, 10, seed=123)
    assert a.right_walls == b.right_walls
    assert a.bottom_walls == b.bottom_walls


def test_different_seeds_differ() -> None:
    a = generate_maze(10, 10, seed=1)
    b = generate_maze(10, 10, seed=2)
    assert (a.right_walls, a.bottom_walls) != (b.right_walls, b.bottom_walls)


def test_size_validation() -> None:
    with pytest.raises(ValueError):
        generate_maze(0, 5)
    with pytest.raises(ValueError):
        generate_maze(5, 51)


def test_max_size() -> None:
    maze = generate_maze(50, 50, seed=7)
    assert is_perfect(maze) is True
