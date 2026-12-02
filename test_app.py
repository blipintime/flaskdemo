import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_index_get(client):
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"


def test_list_items_get(client):
    resp = client.get("/items")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == 1


def test_get_single_item_and_not_found(client):
    resp = client.get("/items/1")
    assert resp.status_code == 200
    assert resp.get_json()["name"] == "Sample Item"

    missing = client.get("/items/999")
    assert missing.status_code == 404


def test_create_item_post(client):
    resp = client.post(
        "/items",
        json={"name": "Notebook", "description": "A ruled notebook"},
    )
    assert resp.status_code == 201
    created = resp.get_json()
    assert created == {
        "id": 2,
        "name": "Notebook",
        "description": "A ruled notebook",
    }

    fetch = client.get("/items/2")
    assert fetch.status_code == 200
    assert fetch.get_json() == created


def test_create_item_post_validation(client):
    resp = client.post("/items", json={"description": "Missing name"})
    assert resp.status_code == 400

    non_json = client.post("/items", data="not json", content_type="text/plain")
    assert non_json.status_code == 400


def test_update_item_put(client):
    resp = client.put(
        "/items/1",
        json={"name": "Updated Item", "description": "Updated description"},
    )
    assert resp.status_code == 200
    updated = resp.get_json()
    assert updated == {
        "id": 1,
        "name": "Updated Item",
        "description": "Updated description",
    }

    fetch = client.get("/items/1")
    assert fetch.status_code == 200
    assert fetch.get_json() == updated


def test_update_item_put_not_found_and_validation(client):
    missing = client.put("/items/999", json={"name": "Ghost"})
    assert missing.status_code == 404

    invalid = client.put("/items/1", json={"name": "   "})
    assert invalid.status_code == 400
