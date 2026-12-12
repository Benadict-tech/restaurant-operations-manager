from datetime import timedelta, date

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
        self._stock = stock
        MenuItem.items_created += 1

    def describe(self):
        return f"{self.name} — ₹{self.price}, {self.stock} left"

    @property
    def stock(self):
        return self._stock 

    @property
    def is_available(self):
        return self._stock > 0

    @stock.setter
    def stock(self,value):
        if value < 0:
            raise ValueError("Stock should be a positive number")
        self._stock = value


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

class PerishableItem(MenuItem):
    def __init__(self, name, price, stock, shelf_days):
        super().__init__(name, price, stock);
        self.shelf_days = shelf_days

    def describe(self):
        return f"{self.name} — ₹{self.price}, {self.stock} left and  valid till {self.shelf_days}"

    @property
    def expires_on(self):
        return date.today() + timedelta(days = self.shelf_days)

    def describe(self):
        return f"{self.name} — ₹{self.price}, {self.stock} left and  valid till {self.expires_on}"



burger = MenuItem("Burger", 150, 20)
pasta = MenuItem("Pasta", 110, 10)
soda = MenuItem("Soda", 20, 0)

milk  = PerishableItem("Milk", 60, 10, 4)
bread = PerishableItem("Bread", 40, 15, 2)

for item in [burger, milk, bread]:
    print(item.describe())

print(isinstance(milk, MenuItem), isinstance(milk, PerishableItem))

