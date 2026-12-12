from models import MenuItem

raw_menu = [
    {"item_id":1, "name":"Burger", "price": 300, "stock":5, "category": "Fast Food", "is_available":True},
    {"item_id":2, "name":"Pizza", "price": 250, "stock":15, "category": "Fast Food", "is_available":True},
    {"item_id":3, "name":"Soda", "price": 280, "stock":25, "category": "Beverage", "is_available":True}
]

menu = [MenuItem.from_dict(d) for d in raw_menu]