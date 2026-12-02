class Vehicle:
    def __init__(self, price):
        self.__price = price

    def get_price(self):
        return self.__price


class InsuredVehicle(Vehicle):
    def insurance(self):
        return self.get_price() * 0.05


class Car(InsuredVehicle):
    def show_insurance(self):
        print("Insurance Amount:", self.insurance())


c = Car(500000)
c.show_insurance()