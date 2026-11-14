
class Student:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name


class Classroom:
    def __init__(self, teacher):
        self.students = []
        self.teacher = teacher

    def addStudent(self, student):
        self.students.append(student)
        print("Student added")

    def removeStudent(self, roll):
        for student in self.students:
            if student.roll == roll:
                self.students.remove(student)
                print("Student removed")
                return
        print("Student not found")

    def display(self):
        print("Class Teacher:", self.teacher)
        print("Students:")

        for student in self.students:
            print(student.roll, student.name)

        print("Class Strength:", len(self.students))


s1 = Student(1, "Rahul")
s2 = Student(2, "Aman")
s3 = Student(3, "Rohit")

c = Classroom("Mr. Sharma")

c.addStudent(s1)
c.addStudent(s2)
c.addStudent(s3)

c.display()

c.removeStudent(2)

print("\nAfter Removing Student:")
c.display()