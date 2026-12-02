class Person:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Student(Person):
    def student_details(self):
        print("Student:", self.get_name())


class GraduateStudent(Student):
    def __init__(self, name, thesis):
        super().__init__(name)
        self.__thesis = thesis

    def show_thesis(self):
        print("Thesis:", self.__thesis)


g = GraduateStudent("Shivam", "Artificial Intelligence")

g.student_details()
g.show_thesis()