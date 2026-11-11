class Student:
    def __init__(self):
        self.name = None
        self.mathMarks = 0
        self.scienceMarks = 0

    def set_name(self, name):
        self.name = name

    def set_math_marks(self, marks):
        self.mathMarks = marks

    def set_science_marks(self, marks):
        self.scienceMarks = marks

    def getAverage(self):
        return (self.mathMarks + self.scienceMarks) / 2


s1 = Student()

s1.set_name("Shivam")
s1.set_math_marks(85)
s1.set_science_marks(90)

print("Name:", s1.name)
print("Average Marks:", s1.getAverage())