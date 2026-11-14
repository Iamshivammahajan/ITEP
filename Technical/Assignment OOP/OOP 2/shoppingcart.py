
class ShoppingCart:
    count = 0

    def __init__(self, customer):
        self.customer = customer
        self.products = []
        self.total = 0
        ShoppingCart.count += 1

    def addProduct(self, name, price):
        if price > 0:
            self.products.append((name, price))
            self.total += price
            print(name, "added")

    def removeProduct(self, name):
        for product in self.products:
            if product[0] == name:
                self.products.remove(product)
                self.total -= product[1]
                print(name, "removed")
                return
        print("Product not found")

    @staticmethod
    def discount(amount):
        return amount * 0.10

    def finalAmount(self):
        return self.total - ShoppingCart.discount(self.total)

    def display(self):
        print("Customer:", self.customer)
        print("Products:", self.products)
        print("Total:", self.total)
        print("Discount:", ShoppingCart.discount(self.total))
        print("Final Amount:", self.finalAmount())
        print("Total Carts:", ShoppingCart.count)


c1 = ShoppingCart("Rahul")

c1.addProduct("Laptop", 50000)
c1.addProduct("Mouse", 1000)

c1.removeProduct("Mouse")

c1.display()