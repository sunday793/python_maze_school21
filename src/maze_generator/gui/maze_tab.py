"""Maze tab: load, generate, save, display and solve a maze."""

import tkinter as tk
from tkinter import filedialog, messagebox

from maze_generator.io.maze_io import load_maze, save_maze
from maze_generator.maze.generator import generate_maze
from maze_generator.maze.renderer import (
    FIELD_SIZE,
    cell_center,
    draw_maze,
    draw_path,
    point_to_cell,
)
from maze_generator.maze.solver import solve


class MazeTab(tk.Frame):
    """Tab for loading, generating, saving, displaying and solving a maze."""

    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master)
        self.maze = None
        self.start_cell: tuple[int, int] | None = None
        self.end_cell: tuple[int, int] | None = None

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
        """Create buttons and size inputs."""
        controls = tk.Frame(self)
        controls.pack(pady=4)

        tk.Label(controls, text="Rows:").pack(side="left")
        self.rows_entry = tk.Entry(controls, width=4)
        self.rows_entry.insert(0, "10")
        self.rows_entry.pack(side="left", padx=(0, 8))

        tk.Label(controls, text="Cols:").pack(side="left")
        self.cols_entry = tk.Entry(controls, width=4)
        self.cols_entry.insert(0, "10")
        self.cols_entry.pack(side="left", padx=(0, 8))

        self.generate_button = tk.Button(
            controls, text="Generate", command=self._on_generate
        )
        self.generate_button.pack(side="left")

        buttons = tk.Frame(self)
        buttons.pack(pady=2)

        self.load_button = tk.Button(
            buttons, text="Load Maze", command=self._on_load
        )
        self.load_button.pack(side="left", padx=4)

        self.save_button = tk.Button(
            buttons, text="Save Maze", command=self._on_save
        )
        self.save_button.pack(side="left", padx=4)

        self.solve_button = tk.Button(
            buttons, text="Solve", command=self._on_solve
        )
        self.solve_button.pack(side="left", padx=4)

        self.clear_button = tk.Button(
            buttons, text="Clear Path", command=self._on_clear
        )
        self.clear_button.pack(side="left", padx=4)

    def _on_load(self) -> None:
        """Load a maze from a file chosen by the user."""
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
        self._reset_selection()
        draw_maze(self.canvas, self.maze)

    def _on_generate(self) -> None:
        """Generate a perfect maze using the entered dimensions."""
        try:
            rows = int(self.rows_entry.get())
            cols = int(self.cols_entry.get())
        except ValueError:
            messagebox.showerror(
                        "Generate error", "Rows and cols must be integers"
                    )
            return

        try:
            self.maze = generate_maze(rows, cols)
        except ValueError as exc:
            messagebox.showerror("Generate error", str(exc))
            return

        self._reset_selection()
        draw_maze(self.canvas, self.maze)

    def _on_save(self) -> None:
        """Save the current maze to a file chosen by the user."""
        if self.maze is None:
            messagebox.showinfo("Save", "Nothing to save")
            return

        path = filedialog.asksaveasfilename(
            title="Save maze",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not path:
            return

        try:
            save_maze(self.maze, path)
        except OSError as exc:
            messagebox.showerror("Save error", str(exc))

    def _on_canvas_click(self, event: tk.Event) -> None:
        """Select start on the first click, end on the second click."""
        if self.maze is None:
            return
        cell = point_to_cell(self.maze, event.x, event.y)
        if cell is None:
            return

        if self.start_cell is None or self.end_cell is not None:
            # First click or restart: set start, clear end.
            self.start_cell = cell
            self.end_cell = None
            draw_maze(self.canvas, self.maze)
            self._draw_markers()
        else:
            # Second click: set end.
            self.end_cell = cell
            self._draw_markers()

    def _on_solve(self) -> None:
        """Solve the maze between the selected start and end."""
        if self.maze is None:
            messagebox.showinfo(
                        "Solve", "Click two cells to set start and end"
                    )
            return
        if self.start_cell is None or self.end_cell is None:
            messagebox.showinfo(
                        "Solve", "Click two cells to set start and end"
                    )
            return

        path = solve(self.maze, self.start_cell, self.end_cell)
        if not path:
            messagebox.showinfo("Solve", "No path found")
            return
        draw_path(self.canvas, self.maze, path)

    def _on_clear(self) -> None:
        """Clear the selected start/end and the drawn path."""
        self._reset_selection()
        if self.maze is not None:
            draw_maze(self.canvas, self.maze)

    def _reset_selection(self) -> None:
        """Forget the currently selected start and end cells."""
        self.start_cell = None
        self.end_cell = None

    def _draw_markers(self) -> None:
        """Draw small markers at the selected start and end cells."""
        if self.maze is None:
            return
        if self.start_cell is not None:
            cx, cy = cell_center(self.maze, *self.start_cell)
            self.canvas.create_oval(
                cx - 4, cy - 4, cx + 4, cy + 4, fill="green", outline=""
            )
        if self.end_cell is not None:
            cx, cy = cell_center(self.maze, *self.end_cell)
            self.canvas.create_oval(
                cx - 4, cy - 4, cx + 4, cy + 4, fill="blue", outline=""
            )
