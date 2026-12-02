from abc import ABC, abstractmethod

class Drawable(ABC):
    @abstractmethod
    def draw(self):
        pass


class Circle(Drawable):
    def __init__(self, radius):
        self.__radius = radius

    def draw(self):
        print("Drawing Circle")


class Rectangle(Drawable):
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def draw(self):
        print("Drawing Rectangle")


class Line(Drawable):
    def __init__(self, length):
        self.__length = length

    def draw(self):
        print("Drawing Line")


shapes = [Circle(5), Rectangle(4, 6), Line(10)]

for s in shapes:
    s.draw()