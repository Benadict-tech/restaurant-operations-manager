
class ItemOutOfStock(Exception):
    pass


class MenuItem:
    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, qty):
        if qty > self.stock:
            raise ItemOutOfStock(f"The item {self.name} has only {self.stock}")
        self.stock -= qty
    def __str__(self):
        return f"{self.name} (${self.price}) - {self.stock} left"


burger = MenuItem("Burger", 150, 20)
pasta = MenuItem("Pasta", 110, 10)
soda = MenuItem("Soda", 20, 0)

print(soda.sell(1))