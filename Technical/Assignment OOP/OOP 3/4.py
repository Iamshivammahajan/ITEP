class Person:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Student(Person):
    def study(self):
        print(self.get_name(), "is studying")


class Teacher(Person):
    def teach(self):
        print(self.get_name(), "is teaching")


s = Student("Shivam")
t = Teacher("Amit")

s.study()
t.teach()