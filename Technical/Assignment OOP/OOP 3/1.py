class Animal:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Dog(Animal):
    def sound(self):
        print(self.get_name(), "Barks")


class Cat(Animal):
    def sound(self):
        print(self.get_name(), "Meows")


class Cow(Animal):
    def sound(self):
        print(self.get_name(), "Moos")


animals = [Dog("Tommy"), Cat("Kitty"), Cow("Gauri")]

for a in animals:
    a.sound()