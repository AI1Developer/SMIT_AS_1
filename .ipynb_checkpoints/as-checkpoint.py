# Realistic E-Commerce Order System with CSV, Logging, and Time
# You will build a mini E-commerce order management system in Python. This project will help you practice:

# OOP concepts: Instance Methods, Class Methods, Static Methods, Decorators
# File handling: CSV (for products) + TXT (for logs)
# Timestamps in logs using Python’s datetime module
# 1. Prepare a Product CSV File
# Create a file named products.csv in the same folder as your Python script.
# Add some products like this:

# Example product.csv,

# id,name,price

# 1,Laptop,1200

# 2,Phone,800

# 3,Headphones,150

# 4,Mouse,40

# 5,Keyboard,60



# 2. Define the Order Class
# Inside your Python program, create an Order class.



# a. Instance Methods
# add_item_by_id(product_id, quantity)
# Reads from products.csv.
# Finds the product with the given id.
# Adds the product (with its price × quantity) to the order.
# Logs the action into log.txt with the current time.
# Example log:
# [2025-08-19 14:30:12] Added item: Laptop (x2) - Total: 2400

# calculate_total()
# Calculates the order’s total cost.
# Applies any global discount (if set).
# Logs the calculation with time into log.txt.
# Example log:
# [2025-08-19 14:32:05] Calculated total with discount: 2700

# b. Class Method
# set_discount(cls, discount_rate)
# Sets a global discount percentage for all orders.
# Logs with time:
# [2025-08-19 14:35:10] Discount set to 10%



# c. Static Method
# is_valid_product_id(product_id)
# Checks if the given product ID exists in products.csv.
# If invalid, logs with time:
# [2025-08-19 14:36:20] Invalid product ID attempt: 99

# d. Decorator (inside class)
# @log_action
# A decorator that automatically logs "Executed <method_name>" with timestamp into log.txt whenever the method is called.
# Example:
# [2025-08-19 14:40:45] Executed add_item_by_id



# 3. Testing the System
# Do the following in your main code:

# Create an Order object.
# Add items using their ID and a quantity (example: Laptop × 2, Mouse × 3).
# Try adding an invalid product ID.
# Apply a discount (e.g., 10%) using the class method.
# Calculate the total.
# Open log.txt → confirm that every action has a timestamp.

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