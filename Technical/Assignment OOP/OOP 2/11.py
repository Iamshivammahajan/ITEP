
class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    @staticmethod
    def calculateGST(price):
        return price * 0.18

    def categoryDiscount(self):
        if self.category == "Electronics":
            return self.price * 0.10
        elif self.category == "Clothing":
            return self.price * 0.20
        else:
            return 0

    def finalPrice(self):
        discount = self.categoryDiscount()
        price = self.price - discount
        return price + Product.calculateGST(price)

    def display(self):
        print("Product:", self.name)
        print("Category:", self.category)
        print("Original Price:", self.price)
        print("Discount:", self.categoryDiscount())
        print("Final Price:", round(self.finalPrice(), 2))


p = Product("Laptop", 50000, "Electronics")

p.display()