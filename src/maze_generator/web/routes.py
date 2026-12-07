"""HTTP routes for the Maze web interface."""

import os
import tempfile
from typing import Any

from flask import Blueprint, Response, jsonify, render_template, request

from maze_generator.io.maze_io import load_maze
from maze_generator.maze.generator import generate_maze
from maze_generator.maze.solver import solve
from maze_generator.models.maze import Maze

web_bp = Blueprint("web", __name__)


def _serialize_maze(maze: Maze) -> dict[str, Any]:
    """Convert a Maze model to a JSON-serializable dictionary."""
    return {
        "rows": maze.rows,
        "cols": maze.cols,
        "right_walls": [
            [1 if w else 0 for w in row] for row in maze.right_walls
        ],
        "bottom_walls": [
            [1 if w else 0 for w in row] for row in maze.bottom_walls
        ],
    }


def _deserialize_maze(data: dict[str, Any]) -> Maze:
    """Build and validate a Maze from a JSON payload."""
    rows = int(data["rows"])
    cols = int(data["cols"])
    right = [[bool(v) for v in row] for row in data["right_walls"]]
    bottom = [[bool(v) for v in row] for row in data["bottom_walls"]]
    return Maze(
        rows=rows,
        cols=cols,
        right_walls=right,
        bottom_walls=bottom,
    )


@web_bp.route("/")
def index() -> str:
    """Render the single-page web UI."""
    return render_template("index.html")


@web_bp.route("/api/maze/generate", methods=["POST"])
def api_generate_maze() -> tuple[Response, int] | Response:
    """Generate a perfect maze with Eller's algorithm."""
    data = request.get_json(silent=True) or {}
    try:
        rows = int(data.get("rows", 10))
        cols = int(data.get("cols", 10))
        maze = generate_maze(rows, cols)
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(_serialize_maze(maze))


@web_bp.route("/api/maze/upload", methods=["POST"])
def api_upload_maze() -> tuple[Response, int] | Response:
    """Load and validate a maze uploaded as a text file."""
    uploaded = request.files.get("file")
    if uploaded is None or not uploaded.filename:
        return jsonify({"error": "No file provided"}), 400

    tmp_fd, tmp_path = tempfile.mkstemp(suffix=".txt")
    try:
        os.close(tmp_fd)
        uploaded.save(tmp_path)
        maze = load_maze(tmp_path)
    except (ValueError, OSError) as exc:
        return jsonify({"error": str(exc)}), 400
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    return jsonify(_serialize_maze(maze))


@web_bp.route("/api/maze/export", methods=["POST"])
def api_export_maze() -> tuple[Response, int] | Response:
    """Export the current maze in the standard text file format."""
    data = request.get_json(silent=True) or {}
    try:
        maze = _deserialize_maze(data)
    except (KeyError, TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    lines = [f"{maze.rows} {maze.cols}"]
    for row in maze.right_walls:
        lines.append(" ".join("1" if w else "0" for w in row))
    lines.append("")
    for row in maze.bottom_walls:
        lines.append(" ".join("1" if w else "0" for w in row))

    content = "\n".join(lines) + "\n"
    return Response(
        content,
        mimetype="text/plain",
        headers={"Content-Disposition": "attachment; filename=maze.txt"},
    )


@web_bp.route("/api/maze/solve", methods=["POST"])
def api_solve_maze() -> tuple[Response, int] | Response:
    """Solve a maze between start and end coordinates."""
    data = request.get_json(silent=True) or {}
    try:
        maze = _deserialize_maze(data["maze"])
        start = (int(data["start"][0]), int(data["start"][1]))
        end = (int(data["end"][0]), int(data["end"][1]))
        path = solve(maze, start, end)
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"path": [[r, c] for r, c in path]})
