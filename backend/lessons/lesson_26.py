from datetime import timedelta, date
from abc import ABC, abstractmethod 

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

class Order:
    def __init__(self):
        self.lines = []

    def add(self,item,qty):
        item.sell(qty)
        self.lines.append((item, qty))

    def total(self):
        return sum(item.price * qty for item, qty in self.lines)

class PaymentMethod(ABC):

    @abstractmethod
    def pay(amount):
        print(amount)

class CashPayment(PaymentMethod):
    # def __init__(self, tendered):
    #     self.tendered = tendered

    def pay(self,amount):
        print(f"ABS {amount}")

class UPIPayment(PaymentMethod):
    def pay(self,amount):
        print(amount)


    
cash = UPIPayment()

print(cash.pay(20))

burger = MenuItem("Burger", 150, 20)
pasta = MenuItem("Pasta", 110, 10)
soda = MenuItem("Soda", 20, 0)

milk  = PerishableItem("Milk", 60, 10, 4)
bread = PerishableItem("Bread", 40, 15, 2)


order = Order()

order.add(burger, 2)
order.add(milk, 1) 
print(order.total()) 
