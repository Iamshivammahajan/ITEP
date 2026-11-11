class Product:
    def __init__(self):
        self.productId = None
        self.name = None
        self.quantity = 0
        self.price = 0

    def set_product_id(self, product_id):
        self.productId = product_id

    def set_name(self, name):
        self.name = name

    def set_quantity(self, quantity):
        self.quantity = quantity

    def set_price(self, price):
        self.price = price

    def calculate_total(self):
        return self.quantity * self.price


p1 = Product()

p1.set_product_id(101)
p1.set_name("Laptop")
p1.set_quantity(5)
p1.set_price(50000)

print("Product ID:", p1.productId)
print("Name:", p1.name)
print("Total Value:", p1.calculate_total())