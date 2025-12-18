# FastAPI & Pydantic Imports
from fastapi import FastAPI 
from pydantic import BaseModel


# FastAPI App Initialization
app = FastAPI()


# Pydantic Model (Request Body)
class Item(BaseModel):
    id: int
    name: str


# In-Memory Data (Dummy Database)
items = [
    {"id": 1, "name": "avi"},
    {"id": 2, "name": "kavi"},
    {"id": 3, "name": "pavi"},
    {"id": 4, "name": "ravi"}
]


# Home API
@app.get("/")
def homel():
    return "this is home page"

# Get All Items
@app.get("/items")
def show_items():
    return items

# Add New Item (POST API)
@app.post("/post_karo")
def add_item(item: Item):
    x = item.dict()
    items.append(x)
    return items

# Get Single Item by ID
@app.get("/items/{item_id}")
def single_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
        return {"error": "Item not found"}


# Update Item by ID (PUT API)
@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for item in items:
        if item["id"] == item_id:
            item["id"] = updated_item.id
            item["name"] = updated_item.name
            return item
    return {"error": "Item not found"}

@app.patch("/items/{item_id}")
def patch_item(item_id: int, item_up: UpdateItem):
    for item in items:
        if item["id"] == item_id:
            if item_up.name is not None:
                item["name"] = item_up.name
            return item
    return {"error": "Item not found"}


# Delete Item by ID (DELETE API)
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            items.remove(item)
            return "successfully deleted"
    return {"error": "Item not found"}
