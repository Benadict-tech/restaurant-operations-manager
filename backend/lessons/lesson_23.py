

menu = [
    {"name": "Burger", "price": 250, "stock": 5},
    {"name": "Fries",  "price": 120, "stock": 0},
    {"name": "Shake",  "price": 180, "stock": 3},
]

class ItemOutOfStock(Exception):
    pass


class MenuItem:
    items_created = 0

    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.stock = stock
        MenuItem.items_created += 1

    def sell(self, qty):
        if qty > self.stock:
            raise ItemOutOfStock(f"The item {self.name} has only {self.stock}")
        self.stock -= qty

    
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["price"], data["stock"])   # cls(...) = MenuItem(...)

    @staticmethod
    def price_with_tax(price):
        return price * 1.05

    @classmethod
    def stats(cls):
        print(f"{cls.items_created} items created")



burger = MenuItem("Burger", 150, 20)
pasta = MenuItem("Pasta", 110, 10)
soda = MenuItem("Soda", 20, 0)




items = [MenuItem.from_dict(d) for d in menu]
print(items[0].name, items[0].stock) 
print(items[1].name, items[1].stock)     # Burger 5 — a real object, not a string
MenuItem.stats()                          # 6 items created (3 manual + 3 from_dict)