"""Tests for the Cave model."""

import pytest

from maze_generator.models.cave import Cave


def test_default_cells_are_dead():
    cave = Cave(rows=3, cols=4)
    assert len(cave.cells) == 3
    assert len(cave.cells[0]) == 4
    assert all(not c for row in cave.cells for c in row)


def test_out_of_bounds_is_alive():
    cave = Cave(rows=2, cols=2)
    assert cave.is_alive(-1, 0) is True
    assert cave.is_alive(0, -1) is True
    assert cave.is_alive(2, 0) is True
    assert cave.is_alive(0, 2) is True
    assert cave.is_alive(0, 0) is False


def test_size_validation():
    with pytest.raises(ValueError):
        Cave(rows=0, cols=5)
    with pytest.raises(ValueError):
        Cave(rows=5, cols=51)


def test_cells_dimension_mismatch():
    with pytest.raises(ValueError):
        Cave(rows=2, cols=2, cells=[[False, False]])
    with pytest.raises(ValueError):
        Cave(rows=2, cols=2, cells=[[False], [False]])
