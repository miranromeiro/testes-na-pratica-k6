from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

app = FastAPI()

# inventário inicial: 3 produtos (A, B, C)
inventory = {"A": 100, "B": 50, "C": 20}
orders = []

# Modelo para o request do checkout
class CheckoutRequest(BaseModel):
    item_id: str
    quantity: int = 1

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def home():
    return {"message": "API ativa"}

@app.get("/estoque/{item_id}")
def get_stock(item_id: str):
    # simula latência de leitura
    time.sleep(0.03)
    qty = inventory.get(item_id)
    if qty is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item": item_id, "available": qty}

@app.post("/checkout")
def checkout(request: CheckoutRequest):
    item_id = request.item_id
    quantity = request.quantity

    time.sleep(0.08)  # simula processamento
    if item_id not in inventory:
        raise HTTPException(status_code=404, detail="Item not found")
    if inventory[item_id] < quantity:
        return {"status": "sold_out", "item": item_id, "remaining": inventory[item_id]}
    
    inventory[item_id] -= quantity
    orders.append({"item": item_id, "quantity": quantity})
    return {"status": "ok", "item": item_id, "remaining": inventory[item_id]}

@app.get("/resumo")
def summary():
    total_orders = len(orders)
    total_remaining = sum(inventory.values())
    return {"total_orders": total_orders, "total_remaining": total_remaining, "inventory": inventory}
