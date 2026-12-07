"""ML tab: train a Q-learning agent and query routes from any start."""

import tkinter as tk
from tkinter import filedialog, messagebox

from maze_generator.io.maze_io import load_maze
from maze_generator.maze.renderer import (
    FIELD_SIZE,
    cell_center,
    draw_maze,
    draw_path,
    point_to_cell,
)
from maze_generator.ml.agent import MazeAgent
from maze_generator.models.maze import Maze


class MLTab(tk.Frame):
    """Tab for training and interacting with the Q-learning maze agent."""

    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master)
        self.maze: Maze | None = None
        self.agent: MazeAgent | None = None
        self.goal_cell: tuple[int, int] | None = None
        self.start_cell: tuple[int, int] | None = None

        self._build_controls()

        self.canvas = tk.Canvas(
            self,
            width=FIELD_SIZE,
            height=FIELD_SIZE,
            bg="white",
            highlightthickness=0,
        )
        self.canvas.pack(padx=4, pady=4)
        self.canvas.bind("<Button-1>", self._on_canvas_click)

    def _build_controls(self) -> None:
        """Create maze load, goal/start selection and training controls."""
        row1 = tk.Frame(self)
        row1.pack(pady=2)

        self.load_button = tk.Button(
            row1, text="Load Maze", command=self._on_load
        )
        self.load_button.pack(side="left", padx=4)

        tk.Label(row1, text="Episodes:").pack(side="left")
        self.episodes_entry = tk.Entry(row1, width=6)
        self.episodes_entry.insert(0, "2000")
        self.episodes_entry.pack(side="left", padx=(0, 6))

        self.train_button = tk.Button(
            row1, text="Train Agent", command=self._on_train
        )
        self.train_button.pack(side="left", padx=4)

        self.route_button = tk.Button(
            row1, text="Find Route", command=self._on_find_route
        )
        self.route_button.pack(side="left", padx=4)

        self.status_label = tk.Label(
            self,
            text="Load a maze, click Goal cell, then Train Agent.",
        )
        self.status_label.pack(pady=2)

    def _on_load(self) -> None:
        """Load maze file for ML training."""
        path = filedialog.askopenfilename(
            title="Select maze file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            self.maze = load_maze(path)
        except (ValueError, OSError) as exc:
            messagebox.showerror("Load error", str(exc))
            return

        self.agent = None
        self.goal_cell = None
        self.start_cell = None
        draw_maze(self.canvas, self.maze)
        self.status_label.config(
            text="Click a cell to set Goal, then click Train Agent."
        )

    def _on_canvas_click(self, event: tk.Event) -> None:
        """Set goal (before training) or start cell (after training)."""
        if self.maze is None:
            return
        cell = point_to_cell(self.maze, event.x, event.y)
        if cell is None:
            return

        if self.agent is None:
            self.goal_cell = cell
            self.start_cell = None
            draw_maze(self.canvas, self.maze)
            self._draw_markers()
            self.status_label.config(
                text=f"Goal set to {cell}. Click Train Agent."
            )
        else:
            self.start_cell = cell
            draw_maze(self.canvas, self.maze)
            self._draw_markers()
            self._on_find_route()

    def _on_train(self) -> None:
        """Train Q-learning agent on the loaded maze and chosen goal."""
        if self.maze is None or self.goal_cell is None:
            messagebox.showinfo(
                "Train", "Load a maze and click a goal cell first"
            )
            return
        try:
            episodes = int(self.episodes_entry.get())
        except ValueError:
            messagebox.showerror("Train error", "Episodes must be an integer")
            return
        if episodes < 1:
            messagebox.showerror("Train error", "Episodes must be >= 1")
            return

        self.agent = MazeAgent(self.maze, self.goal_cell)
        self.agent.train(episodes=episodes)
        self.start_cell = None
        draw_maze(self.canvas, self.maze)
        self._draw_markers()
        self.status_label.config(
            text="Trained! Click any cell to set Start and show route."
        )

    def _on_find_route(self) -> None:
        """Display the route built by the trained agent."""
        if self.maze is None or self.agent is None:
            messagebox.showinfo("Route", "Train the agent first")
            return
        if self.start_cell is None:
            messagebox.showinfo("Route", "Click a starting cell")
            return

        path = self.agent.find_path(self.start_cell)
        draw_maze(self.canvas, self.maze)
        if not path:
            self._draw_markers()
            messagebox.showinfo(
                "Route", "No path found (try more training episodes)"
            )
            return
        draw_path(self.canvas, self.maze, path)
        self._draw_markers()

    def _draw_markers(self) -> None:
        """Draw start (green) and goal (blue) markers on canvas."""
        if self.maze is None:
            return
        if self.start_cell is not None:
            cx, cy = cell_center(self.maze, *self.start_cell)
            self.canvas.create_oval(
                cx - 4, cy - 4, cx + 4, cy + 4, fill="green", outline=""
            )
        if self.goal_cell is not None:
            cx, cy = cell_center(self.maze, *self.goal_cell)
            self.canvas.create_oval(
                cx - 4, cy - 4, cx + 4, cy + 4, fill="blue", outline=""
            )
