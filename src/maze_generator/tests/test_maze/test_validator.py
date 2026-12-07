"""Tests for maze validator."""

from maze_generator.maze.validator import (
    count_passages,
    has_loops,
    is_connected,
    is_perfect,
    neighbors,
)
from maze_generator.models.maze import Maze


def _closed_2x2() -> Maze:
    """2x2 maze with all walls closed (isolated cells)."""
    return Maze(
        rows=2,
        cols=2,
        right_walls=[[True, True], [True, True]],
        bottom_walls=[[True, True], [True, True]],
    )


def _perfect_2x2() -> Maze:
    """Perfect 2x2 maze (tree with 3 passages)."""
    return Maze(
        rows=2,
        cols=2,
        right_walls=[
            [False, True],
            [False, True],
        ],
        bottom_walls=[
            [False, True],
            [True, True],
        ],
    )


def test_count_passages_perfect_2x2():
    assert count_passages(_perfect_2x2()) == 3


def test_is_connected_perfect_2x2():
    assert is_connected(_perfect_2x2()) is True


def test_has_loops_perfect_2x2():
    assert has_loops(_perfect_2x2()) is False


def test_is_perfect_2x2():
    assert is_perfect(_perfect_2x2()) is True


def test_isolated_cells_not_connected():
    maze = _closed_2x2()
    assert is_connected(maze) is False
    assert is_perfect(maze) is False


def test_loop_detected():
    maze = Maze(
        rows=2,
        cols=2,
        right_walls=[[False, True], [False, True]],
        bottom_walls=[[False, False], [True, True]],
    )
    assert is_connected(maze) is True
    assert has_loops(maze) is True
    assert is_perfect(maze) is False


def test_neighbors_respects_walls():
    maze = _closed_2x2()
    assert neighbors(maze, 0, 0) == []


def test_neighbors_open_passage():
    maze = Maze(
        rows=2,
        cols=2,
        right_walls=[[False, True], [True, True]],
        bottom_walls=[[True, True], [True, True]],
    )
    assert (0, 1) in neighbors(maze, 0, 0)
    assert (0, 0) in neighbors(maze, 0, 1)
