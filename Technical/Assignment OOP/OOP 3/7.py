class Product:
    def __init__(self, price):
        self.price = price


class Electronics(Product):
    def discount(self):
        return self.price * 0.10


class Grocery(Product):
    def discount(self):
        return self.price * 0.05


class Clothing(Product):
    def discount(self):
        return self.price * 0.20


e = Electronics(10000)
g = Grocery(1000)
c = Clothing(2000)

print("Electronics discount:", e.discount())
print("Grocery discount:", g.discount())
print("Clothing discount:", c.discount())