"""Tests for the Maze model."""

import pytest

from maze_generator.models.maze import Maze


def test_default_walls_are_closed():
    maze = Maze(rows=3, cols=3)
    assert all(not w for row in maze.right_walls for w in row)
    assert all(not w for row in maze.bottom_walls for w in row)


def test_outer_walls_always_present():
    maze = Maze(rows=3, cols=3)
    assert maze.has_wall_left(1, 0) is True
    assert maze.has_wall_top(0, 1) is True
    assert maze.has_wall_right(1, 2) is True
    assert maze.has_wall_bottom(2, 1) is True


def test_inner_walls_from_matrices():
    maze = Maze(
        rows=2,
        cols=2,
        right_walls=[[False, True], [False, False]],
        bottom_walls=[[True, False], [False, False]],
    )
    assert maze.has_wall_right(0, 0) is False
    assert maze.has_wall_right(0, 1) is True
    assert maze.has_wall_bottom(0, 0) is True
    assert maze.has_wall_left(0, 1) is False   # right_walls[0][0] == False
    assert maze.has_wall_left(0, 0) is True    # col == 0 -> outer border


def test_size_validation():
    with pytest.raises(ValueError):
        Maze(rows=0, cols=5)
    with pytest.raises(ValueError):
        Maze(rows=51, cols=5)


def test_wrong_right_walls_rows():
    with pytest.raises(ValueError):
        Maze(rows=2, cols=2, right_walls=[[False, False]])


def test_wrong_bottom_walls_rows():
    with pytest.raises(ValueError):
        Maze(rows=2, cols=2, bottom_walls=[[False, False]])


def test_wrong_right_walls_cols():
    with pytest.raises(ValueError):
        Maze(rows=2, cols=2, right_walls=[[False], [False]])


def test_wrong_bottom_walls_cols():
    with pytest.raises(ValueError):
        Maze(rows=2, cols=2, bottom_walls=[[False], [False]])


def test_has_wall_bottom_outer():
    maze = Maze(rows=2, cols=2)
    assert maze.has_wall_bottom(1, 0) is True


def test_has_wall_top_inner():
    maze = Maze(
        rows=2,
        cols=2,
        bottom_walls=[[True, False], [False, False]],
    )
    assert maze.has_wall_top(1, 0) is True
    assert maze.has_wall_top(1, 1) is False
