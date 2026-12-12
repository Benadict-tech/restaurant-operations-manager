

class MenuItem:
    default_tax = 0.08
    items_created = 0

    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.stock = stock
        MenuItem.items_created += 1


burger = MenuItem("Burger", 150, 20)
pasta = MenuItem("Pasta", 110, 10)
soda = MenuItem("Soda", 20, 0)


burger.default_tax = 0.99
print(burger.default_tax)
print(pasta.default_tax)
print(MenuItem.default_tax)
print(MenuItem.items_created)