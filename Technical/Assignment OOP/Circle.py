import math

class Circle:
    def __init__(self):
        self.radius = 0

    def set_radius(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2

    def calculate_circumference(self):
        return 2 * math.pi * self.radius


c1 = Circle()

c1.set_radius(7)

print("Radius:", c1.radius)
print("Area:", c1.calculate_area())
print("Circumference:", c1.calculate_circumference())