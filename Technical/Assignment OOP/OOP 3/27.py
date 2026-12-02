from abc import ABC, abstractmethod

class Transport(ABC):
    def __init__(self, distance):
        self.__distance = distance

    def get_distance(self):
        return self.__distance

    @abstractmethod
    def fare(self):
        pass


class Train(Transport):
    def fare(self):
        return self.get_distance() * 2


class Flight(Transport):
    def fare(self):
        return self.get_distance() * 10


class Bus(Transport):
    def fare(self):
        return self.get_distance() * 3


vehicles = [Train(100), Flight(100), Bus(100)]

for v in vehicles:
    print("Fare:", v.fare())