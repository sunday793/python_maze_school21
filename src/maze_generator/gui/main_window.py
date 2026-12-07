"""Main application window."""

import tkinter as tk
from tkinter import ttk

from maze_generator.gui.cave_tab import CaveTab
from maze_generator.gui.maze_tab import MazeTab
from maze_generator.gui.ml_tab import MLTab


class MainWindow(tk.Tk):
    """Main window with a notebook containing the Maze tab."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Maze Generator")
        self.resizable(False, False)

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True)

        self.maze_tab = MazeTab(notebook)
        notebook.add(self.maze_tab, text="Maze")

        self.cave_tab = CaveTab(notebook)
        notebook.add(self.cave_tab, text="Cave")

        self.ml_tab = MLTab(notebook)
        notebook.add(self.ml_tab, text="ML Agent")
