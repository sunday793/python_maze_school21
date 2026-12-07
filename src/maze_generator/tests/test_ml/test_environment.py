"""Tests for MazeEnvironment."""

import pytest

from maze_generator.ml.environment import (
    ACTION_DOWN,
    ACTION_LEFT,
    ACTION_RIGHT,
    ACTION_UP,
    GOAL_REWARD,
    STEP_REWARD,
    WALL_PENALTY,
    MazeEnvironment,
)
from maze_generator.models.maze import Maze


def _corridor_1x3() -> Maze:
    return Maze(
        rows=1,
        cols=3,
        right_walls=[[False, False, True]],
        bottom_walls=[[True, True, True]],
    )


def test_env_bounds_validation():
    maze = _corridor_1x3()
    with pytest.raises(ValueError):
        MazeEnvironment(maze, (5, 0))
    env = MazeEnvironment(maze, (0, 2))
    with pytest.raises(ValueError):
        env.reset((0, 5))


def test_env_step_and_rewards():
    env = MazeEnvironment(_corridor_1x3(), goal=(0, 2))
    assert env.reset((0, 0)) == (0, 0)

    # Hitting left outer wall
    state, reward, done = env.step(ACTION_LEFT)
    assert state == (0, 0)
    assert reward == WALL_PENALTY
    assert done is False

    # Normal step
    state, reward, done = env.step(ACTION_RIGHT)
    assert state == (0, 1)
    assert reward == STEP_REWARD
    assert done is False

    # Reaching goal
    state, reward, done = env.step(ACTION_RIGHT)
    assert state == (0, 2)
    assert reward == GOAL_REWARD
    assert done is True


def test_env_available_actions_and_invalid_action():
    env = MazeEnvironment(_corridor_1x3(), goal=(0, 2))
    assert env.available_actions((0, 1)) == [ACTION_RIGHT, ACTION_LEFT]
    assert env.available_actions((0, 0)) == [ACTION_RIGHT]
    with pytest.raises(ValueError):
        env.can_move((0, 0), 99)
    with pytest.raises(ValueError):
        env.step(99)
    assert ACTION_UP not in env.available_actions((0, 1))
    assert ACTION_DOWN not in env.available_actions((0, 1))
