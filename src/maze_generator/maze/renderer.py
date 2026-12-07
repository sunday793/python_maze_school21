"""Maze rendering on a Tkinter Canvas."""

import tkinter as tk

from maze_generator.models.maze import Maze

FIELD_SIZE = 500
WALL_WIDTH = 2
PADDING = 2
PATH_COLOR = "red"
PATH_WIDTH = 2


def cell_size(maze: Maze) -> float:
    return (FIELD_SIZE - 2 * PADDING) / max(maze.rows, maze.cols)


def draw_maze(canvas: tk.Canvas, maze: Maze) -> None:
    """Draw a maze on the given canvas.

    Args:
        canvas: Tkinter Canvas widget of size FIELD_SIZE x FIELD_SIZE.
        maze: Maze to render.
    """
    canvas.delete("all")
    size = cell_size(maze)
    offset_x = (FIELD_SIZE - size * maze.cols) / 2
    offset_y = (FIELD_SIZE - size * maze.rows) / 2

    # Background
    canvas.create_rectangle(
            0, 0, FIELD_SIZE, FIELD_SIZE, fill="white", outline=""
        )

    # Outer border
    canvas.create_rectangle(
        offset_x,
        offset_y,
        offset_x + size * maze.cols,
        offset_y + size * maze.rows,
        outline="black",
        width=WALL_WIDTH,
    )

    # Internal walls
    for i in range(maze.rows):
        for j in range(maze.cols):
            x0 = offset_x + j * size
            y0 = offset_y + i * size

            if maze.right_walls[i][j] and j < maze.cols - 1:
                canvas.create_line(
                    x0 + size,
                    y0,
                    x0 + size,
                    y0 + size,
                    fill="black",
                    width=WALL_WIDTH,
                )
            if maze.bottom_walls[i][j] and i < maze.rows - 1:
                canvas.create_line(
                    x0,
                    y0 + size,
                    x0 + size,
                    y0 + size,
                    fill="black",
                    width=WALL_WIDTH,
                )


def cell_center(maze: Maze, row: int, col: int) -> tuple[float, float]:
    """Return pixel center of a cell."""
    size = cell_size(maze)
    offset_x = (FIELD_SIZE - size * maze.cols) / 2
    offset_y = (FIELD_SIZE - size * maze.rows) / 2
    return offset_x + (col + 0.5) * size, offset_y + (row + 0.5) * size


def point_to_cell(maze: Maze, x: float, y: float) -> tuple[int, int] | None:
    """Convert canvas pixel coordinates to (row, col), or None if outside."""
    size = cell_size(maze)
    offset_x = (FIELD_SIZE - size * maze.cols) / 2
    offset_y = (FIELD_SIZE - size * maze.rows) / 2

    col = int((x - offset_x) // size)
    row = int((y - offset_y) // size)

    if 0 <= row < maze.rows and 0 <= col < maze.cols:
        return row, col
    return None


def draw_path(
    canvas: tk.Canvas, maze: Maze, path: list[tuple[int, int]]
) -> None:
    """Draw the solution path as a 2px line through cell centers."""
    if len(path) < 2:
        return
    coords: list[float] = []
    for row, col in path:
        cx, cy = cell_center(maze, row, col)
        coords.extend([cx, cy])
    canvas.create_line(*coords, fill=PATH_COLOR, width=PATH_WIDTH)
