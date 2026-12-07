"""Tabular Q-learning trainer implemented from scratch."""

import random

from maze_generator.ml.environment import ACTIONS, MazeEnvironment

QTable = list[list[list[float]]]


class QLearningTrainer:
    """Trains a tabular Q-function on a fixed MazeEnvironment."""

    def __init__(
        self,
        alpha: float = 0.8,
        gamma: float = 0.99,
        epsilon_start: float = 0.5,
        epsilon_end: float = 0.05,
    ) -> None:
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon_start = epsilon_start
        self.epsilon_end = epsilon_end

    def create_q_table(self, rows: int, cols: int) -> QTable:
        """Initialize Q-table of shape [rows][cols][4] with zeros."""
        return [
            [[0.0 for _ in ACTIONS] for _ in range(cols)]
            for _ in range(rows)
        ]

    def choose_action(
        self,
        env: MazeEnvironment,
        q_table: QTable,
        state: tuple[int, int],
        epsilon: float,
        rng: random.Random,
    ) -> int | None:
        """Select an available action using epsilon-greedy policy."""
        valid = env.available_actions(state)
        if not valid:
            return None

        if rng.random() < epsilon:
            return rng.choice(valid)

        r, c = state
        q_vals = q_table[r][c]
        best_q = max(q_vals[a] for a in valid)
        best_actions = [a for a in valid if q_vals[a] == best_q]
        return rng.choice(best_actions)

    def train(
        self,
        env: MazeEnvironment,
        episodes: int = 1500,
        max_steps: int | None = None,
        seed: int | None = None,
    ) -> QTable:
        """Run Q-learning episodes on `env` and return the learned Q-table."""
        if episodes < 1:
            raise ValueError(f"episodes must be >= 1, got {episodes}")

        rng = random.Random(seed)
        rows, cols = env.maze.rows, env.maze.cols
        q_table = self.create_q_table(rows, cols)
        step_limit = (
            max_steps if max_steps is not None else max(50, rows * cols * 4)
        )

        for ep in range(episodes):
            progress = ep / max(1, episodes - 1)
            epsilon = (
                self.epsilon_start
                + (self.epsilon_end - self.epsilon_start) * progress
            )
            state = env.reset(rng=rng)
            if state == env.goal:
                continue

            for _ in range(step_limit):
                action = self.choose_action(env, q_table, state, epsilon, rng)
                if action is None:
                    break
                next_state, reward, done = env.step(action)

                r, c = state
                nr, nc = next_state
                if done:
                    target = reward
                else:
                    nxt_valid = env.available_actions(next_state)
                    max_next = (
                        max(q_table[nr][nc][a] for a in nxt_valid)
                        if nxt_valid
                        else 0.0
                    )
                    target = reward + self.gamma * max_next

                q_table[r][c][action] += self.alpha * (
                    target - q_table[r][c][action]
                )
                state = next_state
                if done:
                    break

        return q_table
