from abc import ABC, abstractmethod

class Ride(ABC):
    def __init__(self, distance):
        self.__distance = distance

    def get_distance(self):
        return self.__distance

    @abstractmethod
    def fare(self):
        pass


class BikeRide(Ride):
    def fare(self):
        return self.get_distance() * 10


class CabRide(Ride):
    def fare(self):
        return self.get_distance() * 20


class AutoRide(Ride):
    def fare(self):
        return self.get_distance() * 15

s = None
print("1 for BikeRide, 2 for CabRide and 3 for AutoRide")
choice = int(input("Enter choice : "))
if choice == 1:
    s = BikeRide(10)
elif choice == 2:
    s = CabRide(7)
elif choice == 3:
    s = AutoRide(8)
else:
    print("Invalid Choice...")
print(s.fare())