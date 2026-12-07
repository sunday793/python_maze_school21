"""Reinforcement learning environment for maze navigation."""

import random

from maze_generator.models.maze import Maze

Point = tuple[int, int]

ACTION_UP = 0
ACTION_RIGHT = 1
ACTION_DOWN = 2
ACTION_LEFT = 3
ACTIONS = (ACTION_UP, ACTION_RIGHT, ACTION_DOWN, ACTION_LEFT)

DELTAS: dict[int, tuple[int, int]] = {
    ACTION_UP: (-1, 0),
    ACTION_RIGHT: (0, 1),
    ACTION_DOWN: (1, 0),
    ACTION_LEFT: (0, -1),
}

STEP_REWARD = -1.0
WALL_PENALTY = -10.0
GOAL_REWARD = 100.0


class MazeEnvironment:
    """Grid environment wrapping a Maze with a fixed goal cell."""

    def __init__(self, maze: Maze, goal: Point) -> None:
        self._check_bounds(maze, goal)
        self.maze = maze
        self.goal = goal
        self.state: Point = (0, 0)

    @staticmethod
    def _check_bounds(maze: Maze, point: Point) -> None:
        row, col = point
        if not (0 <= row < maze.rows and 0 <= col < maze.cols):
            raise ValueError(f"Point {point} is out of maze bounds")

    def reset(
        self, start: Point | None = None, rng: random.Random | None = None
    ) -> Point:
        """Reset the agent to a given or random starting cell."""
        if start is not None:
            self._check_bounds(self.maze, start)
            self.state = start
        else:
            generator = rng if rng is not None else random
            self.state = (
                generator.randrange(self.maze.rows),
                generator.randrange(self.maze.cols),
            )
        return self.state

    def can_move(self, state: Point, action: int) -> bool:
        """Return True if moving in `action` from `state` is not blocked."""
        r, c = state
        if action == ACTION_UP:
            return not self.maze.has_wall_top(r, c)
        if action == ACTION_RIGHT:
            return not self.maze.has_wall_right(r, c)
        if action == ACTION_DOWN:
            return not self.maze.has_wall_bottom(r, c)
        if action == ACTION_LEFT:
            return not self.maze.has_wall_left(r, c)
        raise ValueError(f"Unknown action: {action}")

    def available_actions(self, state: Point | None = None) -> list[int]:
        """Return list of non-blocked actions from `state`."""
        pos = self.state if state is None else state
        return [a for a in ACTIONS if self.can_move(pos, a)]

    def step(self, action: int) -> tuple[Point, float, bool]:
        """Execute an action and return (next_state, reward, done)."""
        if action not in DELTAS:
            raise ValueError(f"Unknown action: {action}")

        if not self.can_move(self.state, action):
            return self.state, WALL_PENALTY, False

        dr, dc = DELTAS[action]
        next_state = (self.state[0] + dr, self.state[1] + dc)
        self.state = next_state

        if next_state == self.goal:
            return next_state, GOAL_REWARD, True
        return next_state, STEP_REWARD, False
