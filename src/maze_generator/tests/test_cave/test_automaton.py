"""Tests for cave cellular automaton."""

import pytest

from maze_generator.cave.automaton import (
    count_alive_neighbors,
    generate_random_cave,
    step,
)
from maze_generator.models.cave import Cave


def test_generate_random_cave_deterministic():
    c1 = generate_random_cave(10, 10, 0.5, seed=42)
    c2 = generate_random_cave(10, 10, 0.5, seed=42)
    assert c1.cells == c2.cells


def test_generate_random_cave_extremes():
    dead = generate_random_cave(5, 5, 0.0, seed=1)
    assert all(not cell for row in dead.cells for cell in row)
    alive = generate_random_cave(5, 5, 1.0, seed=1)
    assert all(cell for row in alive.cells for cell in row)


def test_generate_random_cave_invalid_chance():
    with pytest.raises(ValueError):
        generate_random_cave(5, 5, -0.1)
    with pytest.raises(ValueError):
        generate_random_cave(5, 5, 1.5)


def test_count_alive_neighbors_borders_count_as_alive():
    cave = Cave(rows=3, cols=3)
    # Corner (0, 0) has 5 out-of-bounds neighbors, all alive
    assert count_alive_neighbors(cave, 0, 0) == 5
    # Center (1, 1) has 0 alive neighbors
    assert count_alive_neighbors(cave, 1, 1) == 0


def test_step_birth_and_death_rules():
    cave = Cave(rows=3, cols=3)
    next_cave, changed = step(cave, birth_limit=4, death_limit=3)
    assert changed is True
    # Borders have >=5 out-of-bounds alive neighbors (> 4), so they are born
    assert next_cave.cells[0][0] is True
    # Center (1, 1) had 0 neighbors (<= 4), stays dead
    assert next_cave.cells[1][1] is False


def test_step_alive_cell_dies_below_death_limit():
    cave = Cave(
        rows=3,
        cols=3,
        cells=[
            [False, False, False],
            [False, True, False],
            [False, False, False],
        ],
    )
    next_cave, changed = step(cave, birth_limit=7, death_limit=3)
    assert changed is True
    assert next_cave.cells[1][1] is False


def test_step_stabilizes():
    cave = Cave(rows=3, cols=3, cells=[[True] * 3 for _ in range(3)])
    next_cave, changed = step(cave, birth_limit=4, death_limit=3)
    assert changed is False
    assert next_cave.cells == cave.cells


def test_step_invalid_limits():
    cave = Cave(rows=2, cols=2)
    with pytest.raises(ValueError):
        step(cave, birth_limit=-1, death_limit=3)
    with pytest.raises(ValueError):
        step(cave, birth_limit=4, death_limit=8)
