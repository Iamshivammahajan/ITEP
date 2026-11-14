
class Car:
    def __init__(self, carNumber, model, price):
        self.carNumber = carNumber
        self.model = model
        self.price = price
        self.available = True

    def rentCar(self):
        if self.available:
            self.available = False
            print("Car rented successfully")
        else:
            print("Car is not available")

    def returnCar(self):
        if not self.available:
            self.available = True
            print("Car returned successfully")
        else:
            print("Car is already available")

    def calculateRent(self, days):
        if days > 0:
            return self.price * days
        return 0

    def display(self):
        print("Car Number:", self.carNumber)
        print("Model:", self.model)
        print("Price Per Day:", self.price)
        print("Available:", self.available)


c = Car("MP04AB1234", "Swift", 1500)

c.display()

c.rentCar()

print("Rent for 3 days:", c.calculateRent(3))

c.returnCar()

c.display()