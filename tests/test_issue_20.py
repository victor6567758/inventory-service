import pytest


@pytest.mark.ac("AC-1")
def test_min_quantity_filters_items(client):
    # Create test items
    client.post("/items", json={"name": "Item1", "quantity": 10, "price": 1.0})
    client.post("/items", json={"name": "Item2", "quantity": 5, "price": 2.0})
    client.post("/items", json={"name": "Item3", "quantity": 3, "price": 3.0})

    # Test filtering with min_quantity=5
    response = client.get("/items?min_quantity=5")
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 2
    assert all(item["quantity"] >= 5 for item in items)


@pytest.mark.ac("AC-2")
def test_get_items_without_min_quantity_returns_all(client):
    # Create test items
    client.post("/items", json={"name": "Item1", "quantity": 10, "price": 1.0})
    client.post("/items", json={"name": "Item2", "quantity": 5, "price": 2.0})

    # Test without min_quantity query param
    response = client.get("/items")
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 2


@pytest.mark.ac("AC-3")
def test_negative_min_quantity_returns_422(client):
    response = client.get("/items?min_quantity=-1")
    assert response.status_code == 422