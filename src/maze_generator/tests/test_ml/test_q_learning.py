"""Tests for Q-learning trainer and MazeAgent."""

import pytest

from maze_generator.maze.generator import generate_maze
from maze_generator.maze.solver import solve
from maze_generator.ml.agent import MazeAgent
from maze_generator.ml.environment import MazeEnvironment
from maze_generator.ml.q_learning import QLearningTrainer
from maze_generator.models.maze import Maze


def test_trainer_validation():
    maze = generate_maze(3, 3, seed=1)
    env = MazeEnvironment(maze, (2, 2))
    trainer = QLearningTrainer()
    with pytest.raises(ValueError):
        trainer.train(env, episodes=0)


def test_agent_requires_training():
    maze = generate_maze(3, 3, seed=1)
    agent = MazeAgent(maze, (2, 2))
    with pytest.raises(RuntimeError):
        agent.find_path((0, 0))


def test_agent_finds_shortest_path_from_all_starts():
    maze = generate_maze(5, 5, seed=42)
    goal = (4, 4)
    agent = MazeAgent(maze, goal)
    agent.train(episodes=1500, seed=42)

    for r in range(maze.rows):
        for c in range(maze.cols):
            start = (r, c)
            agent_path = agent.find_path(start)
            bfs_path = solve(maze, start, goal)
            assert agent_path[0] == start
            assert agent_path[-1] == goal
            assert len(agent_path) == len(bfs_path)


def test_agent_handles_isolated_cell():
    maze = Maze(
        rows=2,
        cols=2,
        right_walls=[[True, True], [True, True]],
        bottom_walls=[[True, True], [True, True]],
    )
    agent = MazeAgent(maze, (1, 1))
    agent.train(episodes=50, seed=1)
    assert agent.find_path((0, 0)) == []
    assert agent.find_path((1, 1)) == [(1, 1)]
