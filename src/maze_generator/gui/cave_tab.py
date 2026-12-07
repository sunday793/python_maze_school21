"""Cave tab: load, generate, step and auto-simulate caves."""

import tkinter as tk
from tkinter import filedialog, messagebox

from maze_generator.cave.automaton import generate_random_cave, step
from maze_generator.cave.renderer import FIELD_SIZE, draw_cave
from maze_generator.io.cave_io import load_cave
from maze_generator.models.cave import Cave


class CaveTab(tk.Frame):
    """Tab for loading, generating and simulating cellular automaton caves."""

    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master)
        self.cave: Cave | None = None
        self._after_id: str | None = None

        self._build_controls()

        self.canvas = tk.Canvas(
            self,
            width=FIELD_SIZE,
            height=FIELD_SIZE,
            bg="white",
            highlightthickness=0,
        )
        self.canvas.pack(padx=4, pady=4)

    def _build_controls(self) -> None:
        """Create parameter inputs and action buttons."""
        row1 = tk.Frame(self)
        row1.pack(pady=2)

        tk.Label(row1, text="Rows:").pack(side="left")
        self.rows_entry = tk.Entry(row1, width=3)
        self.rows_entry.insert(0, "20")
        self.rows_entry.pack(side="left", padx=(0, 6))

        tk.Label(row1, text="Cols:").pack(side="left")
        self.cols_entry = tk.Entry(row1, width=3)
        self.cols_entry.insert(0, "20")
        self.cols_entry.pack(side="left", padx=(0, 6))

        tk.Label(row1, text="Chance (%):").pack(side="left")
        self.chance_entry = tk.Entry(row1, width=4)
        self.chance_entry.insert(0, "50")
        self.chance_entry.pack(side="left", padx=(0, 6))

        self.gen_button = tk.Button(
            row1, text="Generate", command=self._on_generate
        )
        self.gen_button.pack(side="left", padx=2)

        self.load_button = tk.Button(
            row1, text="Load Cave", command=self._on_load
        )
        self.load_button.pack(side="left", padx=2)

        row2 = tk.Frame(self)
        row2.pack(pady=2)

        tk.Label(row2, text="Birth (0..7):").pack(side="left")
        self.birth_entry = tk.Entry(row2, width=3)
        self.birth_entry.insert(0, "4")
        self.birth_entry.pack(side="left", padx=(0, 6))

        tk.Label(row2, text="Death (0..7):").pack(side="left")
        self.death_entry = tk.Entry(row2, width=3)
        self.death_entry.insert(0, "3")
        self.death_entry.pack(side="left", padx=(0, 6))

        tk.Label(row2, text="Interval (ms):").pack(side="left")
        self.interval_entry = tk.Entry(row2, width=5)
        self.interval_entry.insert(0, "200")
        self.interval_entry.pack(side="left", padx=(0, 6))

        self.step_button = tk.Button(
            row2, text="Next Step", command=self._on_step
        )
        self.step_button.pack(side="left", padx=2)

        self.auto_button = tk.Button(
            row2, text="Auto", command=self._on_toggle_auto
        )
        self.auto_button.pack(side="left", padx=2)

    def _read_limits(self) -> tuple[int, int] | None:
        """Parse birth and death limits from UI."""
        try:
            birth = int(self.birth_entry.get())
            death = int(self.death_entry.get())
        except ValueError:
            messagebox.showerror(
                "Input error", "Birth and death limits must be integers"
            )
            return None
        if not (0 <= birth <= 7 and 0 <= death <= 7):
            messagebox.showerror(
                "Input error", "Birth and death limits must be in 0..7"
            )
            return None
        return birth, death

    def _on_load(self) -> None:
        """Load a cave file chosen by the user."""
        self._stop_auto()
        path = filedialog.askopenfilename(
            title="Select cave file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            self.cave = load_cave(path)
        except (ValueError, OSError) as exc:
            messagebox.showerror("Load error", str(exc))
            return
        draw_cave(self.canvas, self.cave)

    def _on_generate(self) -> None:
        """Generate a random cave using UI parameters."""
        self._stop_auto()
        try:
            rows = int(self.rows_entry.get())
            cols = int(self.cols_entry.get())
            chance_pct = float(self.chance_entry.get())
        except ValueError:
            messagebox.showerror(
                "Generate error", "Rows, cols and chance must be numbers"
            )
            return

        if not (0.0 <= chance_pct <= 100.0):
            messagebox.showerror(
                "Generate error", "Chance must be between 0 and 100"
            )
            return

        try:
            self.cave = generate_random_cave(rows, cols, chance_pct / 100.0)
        except ValueError as exc:
            messagebox.showerror("Generate error", str(exc))
            return
        draw_cave(self.canvas, self.cave)

    def _on_step(self) -> None:
        """Run one automaton iteration."""
        if self.cave is None:
            messagebox.showinfo("Step", "Load or generate a cave first")
            return
        limits = self._read_limits()
        if limits is None:
            return
        self.cave, _ = step(self.cave, *limits)
        draw_cave(self.canvas, self.cave)

    def _on_toggle_auto(self) -> None:
        """Start or stop automatic step-by-step simulation."""
        if self._after_id is not None:
            self._stop_auto()
            return
        if self.cave is None:
            messagebox.showinfo("Auto", "Load or generate a cave first")
            return
        self.auto_button.config(text="Stop")
        self._auto_tick()

    def _auto_tick(self) -> None:
        """Execute one step and schedule the next tick."""
        if self.cave is None:
            self._stop_auto()
            return
        limits = self._read_limits()
        if limits is None:
            self._stop_auto()
            return
        try:
            interval = int(self.interval_entry.get())
        except ValueError:
            messagebox.showerror(
                "Interval error", "Interval must be an integer (ms)"
            )
            self._stop_auto()
            return
        if interval < 1:
            messagebox.showerror(
                "Interval error", "Interval must be >= 1 ms"
            )
            self._stop_auto()
            return

        self.cave, changed = step(self.cave, *limits)
        draw_cave(self.canvas, self.cave)
        if not changed:
            self._stop_auto()
            return
        self._after_id = self.after(interval, self._auto_tick)

    def _stop_auto(self) -> None:
        """Cancel scheduled automatic updates."""
        if self._after_id is not None:
            self.after_cancel(self._after_id)
            self._after_id = None
        self.auto_button.config(text="Auto")
