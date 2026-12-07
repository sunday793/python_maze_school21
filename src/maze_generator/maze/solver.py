"""Maze solver: shortest path between two cells (BFS)."""

from collections import deque

from maze_generator.maze.validator import neighbors
from maze_generator.models.maze import Maze

Point = tuple[int, int]


def solve(maze: Maze, start: Point, end: Point) -> list[Point]:
    """Find the shortest path from start to end using BFS.

    Args:
        maze: Maze to solve.
        start: Starting cell (row, col).
        end: Ending cell (row, col).

    Returns:
        List of cells from start to end inclusive. Empty list if no path.

    Raises:
        ValueError: If start or end is out of bounds.
    """
    _check_bounds(maze, start)
    _check_bounds(maze, end)

    if start == end:
        return [start]

    visited: set[Point] = {start}
    parent: dict[Point, Point] = {}
    queue: deque[Point] = deque([start])

    while queue:
        current = queue.popleft()
        for nxt in neighbors(maze, current[0], current[1]):
            if nxt in visited:
                continue
            visited.add(nxt)
            parent[nxt] = current
            if nxt == end:
                return _reconstruct(parent, start, end)
            queue.append(nxt)

    return []


def _check_bounds(maze: Maze, point: Point) -> None:
    """Raise ValueError if the point is outside the maze."""
    row, col = point
    if not (0 <= row < maze.rows and 0 <= col < maze.cols):
        raise ValueError(f"Point {point} is out of maze bounds")


def _reconstruct(
    parent: dict[Point, Point], start: Point, end: Point
) -> list[Point]:
    """Rebuild the path from start to end using the parent map."""
    path: list[Point] = []
    current: Point | None = end
    while current is not None and current != start:
        path.append(current)
        current = parent.get(current)
    path.append(start)
    path.reverse()
    return path
