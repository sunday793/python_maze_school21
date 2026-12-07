"""Tests for cave file input/output."""

import pytest

from maze_generator.io.cave_io import load_cave, save_cave


def test_cave_roundtrip(tmp_path):
    path = tmp_path / "cave.txt"
    path.write_text("4 4\n0 1 0 1\n1 0 0 1\n0 1 0 0\n0 0 1 1\n")
    cave = load_cave(str(path))
    assert cave.rows == 4
    assert cave.cols == 4
    assert cave.cells[0] == [False, True, False, True]

    out = tmp_path / "out.txt"
    save_cave(cave, str(out))
    cave2 = load_cave(str(out))
    assert cave2.cells == cave.cells


def test_load_cave_errors(tmp_path):
    empty = tmp_path / "empty.txt"
    empty.write_text("")
    with pytest.raises(ValueError):
        load_cave(str(empty))

    bad_header = tmp_path / "bad_header.txt"
    bad_header.write_text("abc\n")
    with pytest.raises(ValueError):
        load_cave(str(bad_header))

    bad_size = tmp_path / "bad_size.txt"
    bad_size.write_text("51 2\n")
    with pytest.raises(ValueError):
        load_cave(str(bad_size))

    too_short = tmp_path / "short.txt"
    too_short.write_text("2 2\n0 1\n")
    with pytest.raises(ValueError):
        load_cave(str(too_short))

    bad_width = tmp_path / "width.txt"
    bad_width.write_text("2 2\n0 1 0\n0 1\n")
    with pytest.raises(ValueError):
        load_cave(str(bad_width))

    bad_val = tmp_path / "val.txt"
    bad_val.write_text("2 2\n0 2\n0 1\n")
    with pytest.raises(ValueError):
        load_cave(str(bad_val))
