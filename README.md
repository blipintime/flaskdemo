# Flask Demo Server

A simple Python & Flask REST demo server with `GET`, `POST`, and `PUT` endpoints backed by an in-memory store.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Server

```bash
python app.py
```

The server listens on `http://127.0.0.1:5000`.

## Endpoints

- `GET /` — API overview
- `GET /items` — List all items
- `GET /items/<id>` — Fetch a single item by ID
- `POST /items` — Create a new item
- `PUT /items/<id>` — Update an existing item

### Example `curl` Commands

```bash
# GET all items
curl http://127.0.0.1:5000/items

# GET single item
curl http://127.0.0.1:5000/items/1

# POST create item
curl -X POST http://127.0.0.1:5000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "Keyboard", "description": "Mechanical keyboard"}'

# PUT update item
curl -X PUT http://127.0.0.1:5000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Item", "description": "New description"}'
```

## Run Tests

```bash
pytest
```
