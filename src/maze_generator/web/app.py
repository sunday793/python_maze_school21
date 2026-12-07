"""Flask application factory for the Maze web interface."""

from flask import Flask

from maze_generator.web.routes import web_bp


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__, template_folder="templates")
    app.register_blueprint(web_bp)
    return app


def main() -> None:
    """Run the web development server."""
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=False)


if __name__ == "__main__":
    main()
