"""Tests for cave renderer."""

from unittest.mock import MagicMock

from maze_generator.cave.renderer import (
    FIELD_SIZE,
    cell_height,
    cell_width,
    draw_cave,
)
from maze_generator.models.cave import Cave


def test_cell_dimensions_fill_field():
    cave = Cave(rows=10, cols=20)
    assert cell_width(cave) == FIELD_SIZE / 20
    assert cell_height(cave) == FIELD_SIZE / 10
    assert cell_width(cave) * cave.cols == FIELD_SIZE
    assert cell_height(cave) * cave.rows == FIELD_SIZE


def test_draw_cave_draws_background_and_alive_cells():
    cave = Cave(rows=2, cols=2, cells=[[True, False], [False, True]])
    canvas = MagicMock()
    draw_cave(canvas, cave)
    canvas.delete.assert_called_once_with("all")
    # 1 background rectangle + 2 alive cell rectangles
    assert canvas.create_rectangle.call_count == 3
