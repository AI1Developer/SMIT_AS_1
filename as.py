
from datetime import datetime



class Order:
    product_file = "products.csv"
    log_file = "log.txt"
    global_discount = 0

    def __init__(self):
        self.items = []

    @staticmethod
    def log_action(message):
        with open(Order.log_file, "a") as log_file:
            log_file.write(f"[{datetime.now()}] {message}\n")

    def add_item_by_id(self, product_id, quantity):
        with open(self.product_file, "r") as file:
            data = file.readlines()
            data.pop(0)
            for line in data:
                item = line.strip().split(",")
                if item[0] == product_id:
                    self.items.append({"id": item[0], "name": item[1], "price": float(item[2]), "quantity": quantity})
                    self.log_action(f"Added item: {item[1]} (x{quantity}) - Total: {float(item[2]) * quantity}")
                    return

    def calculate_total(self):
        total = sum(item["price"] * item["quantity"] for item in self.items)
        if self.global_discount:
            total *= (1 - self.global_discount)
        self.log_action(f"Calculated total with discount: {total}")
        return total

    @classmethod
    def set_discount(cls, discount_rate):
        cls.log_action(f"Discount set to {cls.global_discount * 100}%")
        cls.global_discount = discount_rate / 100
        
    @staticmethod
    def is_valid_product_id(product_id):
        with open(Order.product_file, "r") as file:
            data = file.readlines()
            data.pop(0)
            for line in data:
                item = line.strip().split(",")
                if item[0] == product_id:
                    return True
        return False

o = Order()
o.add_item_by_id("1", 2)
o.add_item_by_id("2", 1)
o.add_item_by_id("99", 1) 
Order.set_discount(10)
total = o.calculate_total()