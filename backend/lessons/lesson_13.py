from fastapi import FastAPI, HTTPException

app = FastAPI()

menu = [
    {"name": "Burger", "price": 250, "stock": 5},
    {"name": "Fries",  "price": 120, "stock": 0},
    {"name": "Shake",  "price": 180, "stock": 3},
]

class ItemOutOfStock(Exception):
    pass

class InvalidOrder(Exception):
    pass

@app.post("/order",status_code = 201)
def place_order(name: str ,quantity: int):
    try:
        for item in menu:
            if item['name'].lower() == name.lower():
                if quantity <= 0:
                    raise InvalidOrder("Qunatity must be atlest 1")
                if quantity > item['stock']:
                    raise ItemOutOfStock(f"only {item['stock']} left")
                item['stock'] = item['stock'] - quantity
                return {"ordered": item['name'],"total": item["price"] * quantity, "stock_left": item['stock']}
        raise InvalidOrder(f" {name} is not on the menu")
    except InvalidOrder as e:
        raise HTTPException(422, str(e))
    except ItemOutOfStock as e :
        raise HTTPException(409, str(e))



