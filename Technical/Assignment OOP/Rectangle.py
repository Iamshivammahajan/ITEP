class Rectangle:
    def __init__(self):
        self.length = 0
        self.width = 0

    def set_length(self, length):
        self.length = length

    def set_width(self, width):
        self.width = width

    def calculate_area(self):
        return self.length * self.width


r1 = Rectangle()

r1.set_length(10)
r1.set_width(5)

print("Length:", r1.length)
print("Width:", r1.width)
print("Area:", r1.calculate_area())