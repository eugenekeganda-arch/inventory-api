class Item:
    def __init__(self, id, name, quantity=1):
        self.id = id
        self.name = name
        self.quantity = quantity

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "quantity": self.quantity
        }