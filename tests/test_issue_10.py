import pytest


def test_get_existing_item(client):
    # Create an item first
    created = client.post("/items", json={"name": "bolt", "quantity": 10, "price": 0.25})
    assert created.status_code == 201
    item_id = created.json()["id"]

    # Get the item by ID
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "bolt"
    assert response.json()["quantity"] == 10
    assert response.json()["price"] == 0.25


@pytest.mark.ac("AC-1")
def test_get_existing_item_ac1(client):
    # Create an item first
    created = client.post("/items", json={"name": "bolt", "quantity": 10, "price": 0.25})
    assert created.status_code == 201
    item_id = created.json()["id"]

    # Get the item by ID
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "bolt"


@pytest.mark.ac("AC-2")
def test_get_nonexistent_item(client):
    response = client.get("/items/999")
    assert response.status_code == 404


@pytest.mark.ac("AC-3")
def test_get_item_with_non_integer_id(client):
    response = client.get("/items/abc")
    assert response.status_code == 422
