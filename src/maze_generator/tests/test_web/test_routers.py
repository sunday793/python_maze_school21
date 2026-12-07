"""Tests for the Flask web interface routes."""

import io

from maze_generator.web.app import create_app


def test_index_page():
    app = create_app()
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert b"canvas" in res.data


def test_generate_upload_export_solve_flow():
    app = create_app()
    client = app.test_client()

    # Generate
    gen_res = client.post(
        "/api/maze/generate", json={"rows": 5, "cols": 5}
    )
    assert gen_res.status_code == 200
    maze_data = gen_res.get_json()
    assert maze_data["rows"] == 5
    assert maze_data["cols"] == 5

    # Solve
    solve_res = client.post(
        "/api/maze/solve",
        json={"maze": maze_data, "start": [0, 0], "end": [4, 4]},
    )
    assert solve_res.status_code == 200
    path = solve_res.get_json()["path"]
    assert path[0] == [0, 0]
    assert path[-1] == [4, 4]

    # Export
    exp_res = client.post("/api/maze/export", json=maze_data)
    assert exp_res.status_code == 200
    assert exp_res.data.startswith(b"5 5\n")

    # Upload exported content
    up_res = client.post(
        "/api/maze/upload",
        data={"file": (io.BytesIO(exp_res.data), "maze.txt")},
        content_type="multipart/form-data",
    )
    assert up_res.status_code == 200
    assert up_res.get_json() == maze_data


def test_api_error_handling():
    app = create_app()
    client = app.test_client()

    assert client.post(
        "/api/maze/generate", json={"rows": 0, "cols": 5}
    ).status_code == 400
    assert client.post("/api/maze/upload", data={}).status_code == 400
    assert client.post("/api/maze/export", json={}).status_code == 400
    assert client.post("/api/maze/solve", json={}).status_code == 400
