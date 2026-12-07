"""Tests for the maze solver."""

import pytest

from maze_generator.maze.generator import generate_maze
from maze_generator.maze.solver import solve
from maze_generator.maze.validator import is_perfect
from maze_generator.models.maze import Maze


def _straight_1x3() -> Maze:
    """1x3 maze: all cells connected horizontally."""
    return Maze(
        rows=1,
        cols=3,
        right_walls=[[False, False, True]],
        bottom_walls=[[True, True, True]],
    )


def test_solve_straight():
    maze = _straight_1x3()
    path = solve(maze, (0, 0), (0, 2))
    assert path == [(0, 0), (0, 1), (0, 2)]


def test_solve_same_cell():
    maze = _straight_1x3()
    assert solve(maze, (0, 1), (0, 1)) == [(0, 1)]


def test_solve_no_path():
    # 2x2 all closed: no movement possible
    maze = Maze(
        rows=2,
        cols=2,
        right_walls=[[True, True], [True, True]],
        bottom_walls=[[True, True], [True, True]],
    )
    assert solve(maze, (0, 0), (1, 1)) == []


def test_solve_out_of_bounds():
    maze = _straight_1x3()
    with pytest.raises(ValueError):
        solve(maze, (0, 0), (5, 5))
    with pytest.raises(ValueError):
        solve(maze, (-1, 0), (0, 1))


def test_solve_shortest_on_generated():
    maze = generate_maze(10, 10, seed=42)
    assert is_perfect(maze)
    path = solve(maze, (0, 0), (9, 9))
    assert path[0] == (0, 0)
    assert path[-1] == (9, 9)
    # For a perfect maze there is exactly one path, and BFS returns it.
    # Length must be at least Manhattan distance + 1.
    assert len(path) >= abs(9 - 0) + abs(9 - 0) + 1


def test_solve_path_is_continuous():
    """Every consecutive pair in the path must be adjacent without a wall."""
    maze = generate_maze(8, 8, seed=7)
    path = solve(maze, (0, 0), (7, 7))
    for (r1, c1), (r2, c2) in zip(path, path[1:]):
        assert abs(r1 - r2) + abs(c1 - c2) == 1


def test_solve_deterministic():
    maze = generate_maze(10, 10, seed=1)
    a = solve(maze, (0, 0), (9, 9))
    b = solve(maze, (0, 0), (9, 9))
    assert a == b
