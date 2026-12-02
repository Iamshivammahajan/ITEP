class Employee:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Developer(Employee):
    def salary(self):
        return 50000


class Tester(Employee):
    def salary(self):
        return 40000


class HR(Employee):
    def salary(self):
        return 35000


employees = [Developer("Rahul"), Tester("Amit"), HR("Priya")]

for e in employees:
    print(e.get_name(), e.salary())