class Person:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


class Employee(Person):
    def employee_details(self):
        print(self.get_name(), "is an employee")


class Manager(Employee):
    def manager_details(self):
        print(self.get_name(), "is a manager")


m = Manager("Shivam")
m.employee_details()
m.manager_details()
print(Manager.__mro__)

