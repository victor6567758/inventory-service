from fastapi import FastAPI, HTTPException, Path, Query

from app.schemas import Item, ItemAdjust, ItemCreate
from app.store import store

app = FastAPI(title="Inventory Service")


@app.post("/items", response_model=Item, status_code=201)
def create_item(data: ItemCreate) -> Item:
    return store.add(data)


@app.get("/items", response_model=list[Item])
def list_items(min_quantity: int | None = Query(None, ge=0)) -> list[Item]:
    items = store.list_all()
    if min_quantity is not None:
        items = [item for item in items if item.quantity >= min_quantity]
    return items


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