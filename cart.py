class Cart:
    def __init__(self):
        self.items = []  # each: {"item_id", "name", "price", "qty"}

    def add(self, item_id, name, price, qty):
        for it in self.items:
            if it["item_id"] == item_id:
                it["qty"] += qty
                return
        self.items.append({"item_id": item_id, "name": name, "price": price, "qty": qty})

    def remove(self, item_id):
        self.items = [it for it in self.items if it["item_id"] != item_id]

    def update_qty(self, item_id, qty):
        if qty <= 0:
            self.remove(item_id)
            return
        for it in self.items:
            if it["item_id"] == item_id:
                it["qty"] = qty
                return

    def subtotal(self):
        return sum(it["price"] * it["qty"] for it in self.items)

    def clear(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0
