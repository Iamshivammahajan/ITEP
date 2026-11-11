class Mobile:
    def __init__(self):
        self.brand = None
        self.model = None
        self.price = 0

    def set_brand(self, brand):
        self.brand = brand

    def set_model(self, model):
        self.model = model

    def set_price(self, price):
        self.price = price

    def is_affordable(self):
        return self.price < 20000


m1 = Mobile()

m1.set_brand("Samsung")
m1.set_model("Galaxy M15")
m1.set_price(15000)

print("Brand:", m1.brand)
print("Model:", m1.model)
print("Price:", m1.price)
print("Affordable:", m1.is_affordable())