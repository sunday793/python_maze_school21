"""Maze validation utilities: perfect maze, connectivity, loops."""

from collections import deque

from maze_generator.models.maze import Maze

Point = tuple[int, int]


def neighbors(maze: Maze, row: int, col: int) -> list[Point]:
    """Return list of cells reachable from (row, col) without crossing a wall.

    Args:
        maze: Maze to inspect.
        row: Row index.
        col: Column index.

    Returns:
        List of (row, col) neighbors that are not separated by a wall.
    """
    result: list[Point] = []

    if not maze.has_wall_top(row, col):
        result.append((row - 1, col))
    if not maze.has_wall_bottom(row, col):
        result.append((row + 1, col))
    if not maze.has_wall_left(row, col):
        result.append((row, col - 1))
    if not maze.has_wall_right(row, col):
        result.append((row, col + 1))

    return result


def count_passages(maze: Maze) -> int:
    """Count open passages (edges) between cells.

    Each open passage is counted once: the wall to the right and the wall
    to the bottom of every cell are checked.
    """
    count = 0
    for i in range(maze.rows):
        for j in range(maze.cols):
            if j < maze.cols - 1 and not maze.right_walls[i][j]:
                count += 1
            if i < maze.rows - 1 and not maze.bottom_walls[i][j]:
                count += 1
    return count


def is_connected(maze: Maze) -> bool:
    """Return True if every cell is reachable from (0, 0)."""
    total = maze.rows * maze.cols
    visited = {(0, 0)}
    queue = deque([(0, 0)])

    while queue:
        r, c = queue.popleft()
        for nr, nc in neighbors(maze, r, c):
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc))

    return len(visited) == total


def has_loops(maze: Maze) -> bool:
    """Return True if the maze contains at least one loop.

    For a connected graph on V vertices, the maze is a tree (no loops)
    iff the number of edges equals V - 1.
    """
    total = maze.rows * maze.cols
    return count_passages(maze) != total - 1


def is_perfect(maze: Maze) -> bool:
    """Return True if the maze is perfect: connected and without loops."""
    return is_connected(maze) and not has_loops(maze)
