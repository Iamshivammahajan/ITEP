from abc import ABC, abstractmethod

class Navigation(ABC):
    def __init__(self, destination):
        self.__destination = destination

    def get_destination(self):
        return self.__destination

    @abstractmethod
    def navigate(self):
        pass


class GoogleMaps(Navigation):
    def navigate(self):
        print("Google Maps navigating to", self.get_destination())


class AppleMaps(Navigation):
    def navigate(self):
        print("Apple Maps navigating to", self.get_destination())


maps = [GoogleMaps("Indore"), AppleMaps("Bhopal")]

for m in maps:
    m.navigate()