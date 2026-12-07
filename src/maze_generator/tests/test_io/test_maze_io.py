"""Tests for maze file input/output."""

from pathlib import Path

import pytest

from maze_generator.io.maze_io import load_maze, save_maze

DATA_DIR = Path(__file__).parent.parent / "data"


def test_load_example():
    maze = load_maze(str(DATA_DIR / "maze4.txt"))
    assert maze.rows == 4
    assert maze.cols == 4
    assert maze.right_walls[0][3] is True
    assert maze.bottom_walls[0][0] is True


def test_roundtrip(tmp_path):
    path = tmp_path / "maze.txt"
    path.write_text("2 2\n0 1\n0 0\n\n1 0\n0 0\n")
    maze = load_maze(str(path))
    out = tmp_path / "out.txt"
    save_maze(maze, str(out))
    maze2 = load_maze(str(out))
    assert maze2.right_walls == maze.right_walls
    assert maze2.bottom_walls == maze.bottom_walls


def test_load_invalid_size(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("51 1\n" + "0\n" * 51 + "\n" + "0\n" * 51)
    with pytest.raises(ValueError):
        load_maze(str(path))


def test_load_empty_file(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("")
    with pytest.raises(ValueError):
        load_maze(str(path))


def test_load_bad_first_line(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("hello\n")
    with pytest.raises(ValueError):
        load_maze(str(path))


def test_load_wrong_right_wall_width(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("2 2\n0 1 0\n0 0\n\n1 0\n0 0\n")
    with pytest.raises(ValueError):
        load_maze(str(path))


def test_load_wrong_bottom_wall_width(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("2 2\n0 1\n0 0\n\n1 0 0\n0 0\n")
    with pytest.raises(ValueError):
        load_maze(str(path))


def test_load_too_few_lines(tmp_path):
    path = tmp_path / "bad.txt"
    path.write_text("2 2\n0 1\n0 0\n")
    with pytest.raises(ValueError):
        load_maze(str(path))
