"""Trained RL agent that finds paths in a fixed maze to a fixed goal."""

from maze_generator.ml.environment import DELTAS, MazeEnvironment, Point
from maze_generator.ml.q_learning import QLearningTrainer, QTable
from maze_generator.models.maze import Maze


class MazeAgent:
    """Q-learning agent bound to a single maze and a fixed endpoint."""

    def __init__(self, maze: Maze, goal: Point) -> None:
        self.env = MazeEnvironment(maze, goal)
        self.maze = maze
        self.goal = goal
        self.q_table: QTable | None = None

    def train(
        self,
        episodes: int | None = None,
        seed: int | None = None,
    ) -> None:
        """Train the agent on the configured maze and goal."""
        ep_count = (
            episodes
            if episodes is not None
            else max(1000, self.maze.rows * self.maze.cols * 15)
        )
        trainer = QLearningTrainer()
        self.q_table = trainer.train(
            self.env, episodes=ep_count, seed=seed
        )

    def find_path(self, start: Point) -> list[Point]:
        """Build a path from `start` to `goal` using the learned Q-table.

        Args:
            start: Starting cell (row, col).

        Returns:
            List of cells from start to goal, or empty list if unreachable.

        Raises:
            RuntimeError: If the agent has not been trained yet.
            ValueError: If `start` is out of maze bounds.
        """
        if self.q_table is None:
            raise RuntimeError("Agent must be trained before finding paths")

        self.env.reset(start=start)
        if start == self.goal:
            return [start]

        path: list[Point] = [start]
        visited: set[Point] = {start}
        current = start
        max_steps = self.maze.rows * self.maze.cols

        for _ in range(max_steps):
            valid = self.env.available_actions(current)
            if not valid:
                return []

            r, c = current
            best_action = max(valid, key=lambda a: self.q_table[r][c][a])
            dr, dc = DELTAS[best_action]
            nxt = (r + dr, c + dc)

            if nxt in visited:
                return []
            path.append(nxt)
            if nxt == self.goal:
                return path
            visited.add(nxt)
            current = nxt

        return []
