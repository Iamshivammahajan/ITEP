class Course:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class ProgrammingCourse(Course):
    def learn(self):
        print(self.get_name(), "Programming Course")


class PythonCourse(ProgrammingCourse):
    def certificate(self):
        print("Python Course Certificate Generated")


p = PythonCourse("Python")
p.learn()
p.certificate()