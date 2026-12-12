import pytest


@pytest.mark.ac("AC-1")
def test_positive_delta_increases_quantity(client):
    item = client.post("/items", json={"name": "test", "quantity": 10, "price": 1.0}).json()
    response = client.post(f"/items/{item['id']}/adjust", json={"delta": 5})
    assert response.status_code == 200
    assert response.json()["quantity"] == 15


@pytest.mark.ac("AC-2")
def test_negative_delta_decreases_quantity(client):
    item = client.post("/items", json={"name": "test", "quantity": 10, "price": 1.0}).json()
    response = client.post(f"/items/{item['id']}/adjust", json={"delta": -3})
    assert response.status_code == 200
    assert response.json()["quantity"] == 7


@pytest.mark.ac("AC-3")
def test_negative_quantity_returns_409(client):
    item = client.post("/items", json={"name": "test", "quantity": 2, "price": 1.0}).json()
    response = client.post(f"/items/{item['id']}/adjust", json={"delta": -5})
    assert response.status_code == 409
    # Check that quantity was not changed
    item_after = client.get(f"/items/{item['id']}").json()
    assert item_after["quantity"] == 2


@pytest.mark.ac("AC-4")
def test_adjusting_unknown_item_returns_404(client):
    response = client.post("/items/99/adjust", json={"delta": 5})
    assert response.status_code == 404