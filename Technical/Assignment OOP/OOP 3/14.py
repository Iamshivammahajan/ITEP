class Father:
    def __init__(self, father):
        self.__father = father

    def show_father(self):
        print("Father:", self.__father)


class Mother:
    def __init__(self, mother):
        self.__mother = mother

    def show_mother(self):
        print("Mother:", self.__mother)


class Child(Father, Mother):
    def __init__(self, father, mother, name):
        Father.__init__(self, father)
        Mother.__init__(self, mother)
        self.__name = name

    def show_child(self):
        print("Child:", self.__name)


c = Child("Rahul", "Priya", "Shivam")

c.show_father()
c.show_mother()
c.show_child()