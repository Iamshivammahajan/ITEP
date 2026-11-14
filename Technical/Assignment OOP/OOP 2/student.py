
class Student:
    count = 0

    def __init__(self, roll, name, m1, m2, m3):
        self.roll = roll
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        Student.count += 1

    def total(self):
        return self.m1 + self.m2 + self.m3

    def percentage(self):
        return self.total() / 3

    def grade(self):
        p = self.percentage()

        if p >= 90:
            return "A"
        elif p >= 75:
            return "B"
        elif p >= 50:
            return "C"
        else:
            return "Fail"

    def display(self):
        print("Roll Number:", self.roll)
        print("Name:", self.name)
        print("Total Marks:", self.total())
        print("Percentage:", round(self.percentage(), 2))
        print("Grade:", self.grade())
        print("Total Students:", Student.count)


s1 = Student(1, "Rahul", 90, 85, 95)
s2 = Student(2, "Aman", 60, 55, 65)

s1.display()
print()
s2.display()