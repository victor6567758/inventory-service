import pytest


@pytest.mark.ac("AC-1")
def test_get_existing_item_returns_200(client):
    # Create an item first
    created = client.post("/items", json={"name": "bolt", "quantity": 10, "price": 0.25})
    assert created.status_code == 201
    item_id = created.json()["id"]

    # Get the item by ID
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "bolt"


@pytest.mark.ac("AC-2")
def test_get_nonexistent_item_returns_404(client):
    response = client.get("/items/999")
    assert response.status_code == 404


@pytest.mark.ac("AC-3")
def test_get_item_with_non_integer_id_returns_422(client):
    response = client.get("/items/abc")
    assert response.status_code == 422