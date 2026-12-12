

class ItemOutOfStock(Exception):
    pass

class InvalidOrder(Exception):
    pass

class MenuItem:
    next_id = 4

    def __init__(self,item_id, name, price, stock, category, is_available):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category
        self.is_available = is_available

    @classmethod
    def from_dict(cls, data):
        return cls(data["item_id"], data["name"], data["price"],
                   data["stock"], data["category"], data["is_available"])

    def to_dict(self):
        return {"item_id": self.item_id, "name": self.name, "price": self.price,
                "stock": self.stock, "category": self.category,
                "is_available": self.is_available}

    def sell(self, qty):
        if qty <= 0:
            raise InvalidOrder("quantity must be at least 1")
        if qty > self.stock:
            raise ItemOutOfStock(f"The item {self.name} has only {self.stock}")
        self.stock -= qty