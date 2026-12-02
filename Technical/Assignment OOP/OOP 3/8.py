class FoodItem:
    def __init__(self, price):
        self.__price = price

    def calculate_bill(self, charge):
        return self.__price + charge


class Pizza(FoodItem):
    def bill(self):
        return self.calculate_bill(50)


class Burger(FoodItem):
    def bill(self):
        return self.calculate_bill(20)


class Sandwich(FoodItem):
    def bill(self):
        return self.calculate_bill(10)


items = [Pizza(200), Burger(100), Sandwich(80)]

for item in items:
    print("Total Bill:", item.bill())