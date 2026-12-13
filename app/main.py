from fastapi import FastAPI, HTTPException, Path

from app.schemas import Item, ItemAdjust, ItemCreate
from app.store import store

app = FastAPI(title="Inventory Service")


@app.post("/items", response_model=Item, status_code=201)
def create_item(data: ItemCreate) -> Item:
    return store.add(data)


@app.get("/items", response_model=list[Item])
def list_items() -> list[Item]:
    return store.list_all()


@app.get("/items/{id}", response_model=Item)
def get_item(id: int = Path(..., title="Item ID")) -> Item:
    item = store.get(id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items/{id}/adjust", response_model=Item)
def adjust_item_stock(id: int = Path(..., title="Item ID"), delta: ItemAdjust = None) -> Item:
    item = store.get(id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    
    new_quantity = item.quantity + delta.delta
    if new_quantity < 0:
        raise HTTPException(status_code=409, detail="Adjustment would make quantity negative")
    
    updated_item = store.update_quantity(id, new_quantity)
    return updated_item


@app.get("/items/low-stock", response_model=list[Item])
def get_low_stock(threshold: int = 5) -> list[Item]:
    low_stock_items = [item for item in store.list_all() if item.quantity <= threshold]
    return sorted(low_stock_items, key=lambda item: item.quantity)
