"""Cave rendering on a Tkinter Canvas."""

import tkinter as tk

from maze_generator.models.cave import Cave

FIELD_SIZE = 500
ALIVE_COLOR = "black"
DEAD_COLOR = "white"


def cell_width(cave: Cave) -> float:
    """Return pixel width of one cave cell so it fills the 500px field."""
    return FIELD_SIZE / cave.cols


def cell_height(cave: Cave) -> float:
    """Return pixel height of one cave cell so it fills the 500px field."""
    return FIELD_SIZE / cave.rows


def draw_cave(canvas: tk.Canvas, cave: Cave) -> None:
    """Draw the cave on the given 500x500 canvas."""
    canvas.delete("all")
    canvas.create_rectangle(
        0, 0, FIELD_SIZE, FIELD_SIZE, fill=DEAD_COLOR, outline=""
    )

    cw = cell_width(cave)
    ch = cell_height(cave)

    for r in range(cave.rows):
        for c in range(cave.cols):
            if cave.cells[r][c]:
                x0 = c * cw
                y0 = r * ch
                canvas.create_rectangle(
                    x0,
                    y0,
                    x0 + cw,
                    y0 + ch,
                    fill=ALIVE_COLOR,
                    outline="",
                )
