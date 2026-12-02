from abc import ABC, abstractmethod

class Restaurant(ABC):
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    @abstractmethod
    def prepare_food(self):
        pass


class PizzaRestaurant(Restaurant):
    def prepare_food(self):
        print(self.get_name(), "prepares Pizza")


class BurgerRestaurant(Restaurant):
    def prepare_food(self):
        print(self.get_name(), "prepares Burger")


restaurants = [
    PizzaRestaurant("Dominos"),
    BurgerRestaurant("McDonalds")
]

for r in restaurants:
    r.prepare_food()