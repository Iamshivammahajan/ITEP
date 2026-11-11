class Car:
    def __init__(self):
        self.brand = None
        self.model = None
        self.year = None

    def set_brand(self, brand):
        self.brand = brand

    def set_model(self, model):
        self.model = model

    def set_year(self, year):
        self.year = year

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)


c1 = Car()

c1.set_brand("Honda")
c1.set_model("CB350")
c1.set_year(2026)

c1.display()