from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.__radius = radius

    def area(self):
        return 3.14 * self.__radius ** 2


class Rectangle(Shape):
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width


class Triangle(Shape):
    def __init__(self, base, height):
        self.__base = base
        self.__height = height

    def area(self):
        return 0.5 * self.__base * self.__height

s = None
print("1 for Circle, 2 for Rectangle and 3 for Triangle")
choice = int(input("Enter choice : "))
if choice == 1:
    s = Circle(5)
elif choice == 2:
    s = Rectangle(2,3)
elif choice == 3:
    s = Triangle(4,5)
else:
    print("Invalid Choice...")
print(s.area())
