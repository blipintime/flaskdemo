from flask import Flask, jsonify, request


def create_app() -> Flask:
    """Create and configure the demo Flask application."""
    app = Flask(__name__)

    # In-memory store seeded with sample items for easy testing.
    items: dict[int, dict] = {
        1: {"id": 1, "name": "Sample Item", "description": "Initial demo item"},
    }
    next_id = 2

    def parse_item_payload() -> tuple[dict | None, tuple[dict, int] | None]:
        """Validate that the request body is JSON with a non-empty string 'name'."""
        if not request.is_json:
            return None, ({"error": "Request body must be JSON"}, 400)

        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return None, ({"error": "Invalid JSON payload"}, 400)

        name = data.get("name")
        if not isinstance(name, str) or not name.strip():
            return None, ({"error": "Field 'name' must be a non-empty string"}, 400)

        description = data.get("description", "")
        if not isinstance(description, str):
            return None, ({"error": "Field 'description' must be a string"}, 400)

        return {"name": name.strip(), "description": description.strip()}, None

    @app.get("/")
    def index():
        """Return basic API metadata and available endpoints."""
        return jsonify(
            {
                "service": "flask-demo-server",
                "status": "ok",
                "endpoints": {
                    "GET /": "API info",
                    "GET /items": "List all items",
                    "GET /items/<id>": "Get an item by ID",
                    "POST /items": "Create a new item",
                    "PUT /items/<id>": "Update an existing item",
                },
            }
        )

    @app.get("/items")
    def list_items():
        """Return all stored items."""
        return jsonify({"items": list(items.values())}), 200

    @app.get("/items/<int:item_id>")
    def get_item(item_id: int):
        """Return a single item by ID."""
        item = items.get(item_id)
        if item is None:
            return jsonify({"error": f"Item {item_id} not found"}), 404
        return jsonify(item), 200

    @app.post("/items")
    def create_item():
        """Create a new item from a JSON payload."""
        nonlocal next_id
        payload, error = parse_item_payload()
        if error is not None:
            body, status = error
            return jsonify(body), status

        item = {"id": next_id, **payload}
        items[next_id] = item
        next_id += 1
        return jsonify(item), 201

    @app.put("/items/<int:item_id>")
    def update_item(item_id: int):
        """Update an existing item by ID."""
        if item_id not in items:
            return jsonify({"error": f"Item {item_id} not found"}), 404

        payload, error = parse_item_payload()
        if error is not None:
            body, status = error
            return jsonify(body), status

        updated = {"id": item_id, **payload}
        items[item_id] = updated
        return jsonify(updated), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
