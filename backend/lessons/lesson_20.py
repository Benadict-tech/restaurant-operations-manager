import logging


logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")
log = logging.getLogger("deeps-cafe")

menu = [
    {"name": "Burger", "price": 250, "stock": 5},
    {"name": "Fries",  "price": 120, "stock": 0},
    {"name": "Shake",  "price": 180, "stock": 3},
]

def place_order(name: str, quantity: int):
    for item in menu:
        log.debug(f"checking {item['name']}")          # ← log, not print
        if item['name'].lower() == name.lower():
            if quantity <= 0:
                raise InvalidOrder("quantity must be at least 1")
            if quantity > item['stock']:
                raise ItemOutOfStock(f"only {item['stock']} left")
            item['stock'] -= quantity
            if item['stock'] <= 2:
                log.warning(f"low stock: {item['name']} has {item['stock']} left")
            return {"ordered": item['name'], "total": item['price'] * quantity}
    raise InvalidOrder(f"{name} is not on the menu")

class ItemOutOfStock(Exception):
    pass

class InvalidOrder(Exception):
    pass

while True:
    name = input("item (or 'done'): ")
    if name.lower() == "done":
        break
    try:
        quantity = int(input("quantity: "))
        result = place_order(name, quantity)
        log.info(f"order placed: {result}")
    except ValueError:
        log.error("quantity must be a number")
    except (InvalidOrder, ItemOutOfStock) as e:
        log.error(e)


# def place_order(name: str ,quantity: int):
    
#         for item in menu:
#             if item['name'].lower() == name.lower():
#                 if quantity <= 0:
#                     raise InvalidOrder("Qunatity must be atlest 1")
#                 if quantity > item['stock']:
#                     raise ItemOutOfStock(f"only {item['stock']} left")
#                 item['stock'] = item['stock'] - quantity
#                 return {"ordered": item['name'],"total": item["price"] * quantity, "stock_left": item['stock']}
#         raise InvalidOrder(f" {name} is not on the menu")
#     except InvalidOrder as e:
#         raise HTTPException(422, str(e))
#     except ItemOutOfStock as e :
#         raise HTTPException(409, str(e))



