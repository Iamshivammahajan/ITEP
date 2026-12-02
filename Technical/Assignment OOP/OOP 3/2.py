class Vehicle:
    def __init__(self, brand):
        self.__brand = brand

    def start(self):
        print(self.__brand, "Started")

    def stop(self):
        print(self.__brand, "Stopped")


class Car(Vehicle):
    pass


class Bike(Vehicle):
    pass


class Bus(Vehicle):
    pass


vehicles = [Car("BMW"), Bike("Honda"), Bus("Volvo")]

for v in vehicles:
    v.start()
    v.stop()