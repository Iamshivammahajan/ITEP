
class Product:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price

    def addStock(self, quantity):
        if quantity > 0:
            self.quantity += quantity
            print("Stock added")

    def purchase(self, quantity):
        if 0 < quantity <= self.quantity:
            self.quantity -= quantity
            print("Purchase successful")
        else:
            print("Insufficient stock")

    def inventoryValue(self):
        return self.quantity * self.price

    def display(self):
        print("Product ID:", self.product_id)
        print("Product Name:", self.name)
        print("Quantity:", self.quantity)
        print("Price:", self.price)
        print("Inventory Value:", self.inventoryValue())


p = Product(101, "Laptop", 10, 50000)

p.addStock(5)
p.purchase(3)
p.display()