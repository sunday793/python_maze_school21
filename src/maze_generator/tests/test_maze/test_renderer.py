from maze_generator.maze.renderer import FIELD_SIZE, PADDING, cell_size
from maze_generator.models.maze import Maze


def test_cell_size_square():
    maze = Maze(rows=10, cols=10)
    assert cell_size(maze) == (FIELD_SIZE - 2 * PADDING) / 10


def test_cell_size_rectangular():
    maze = Maze(rows=5, cols=10)
    assert cell_size(maze) == (FIELD_SIZE - 2 * PADDING) / 10


def test_cell_size_max():
    maze = Maze(rows=50, cols=50)
    assert cell_size(maze) == (FIELD_SIZE - 2 * PADDING) / 50
