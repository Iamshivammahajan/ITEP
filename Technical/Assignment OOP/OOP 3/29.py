from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, hours):
        self.__hours = hours

    def get_hours(self):
        return self.__hours

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return self.get_hours() * 200


class PartTimeEmployee(Employee):
    def calculate_salary(self):
        return self.get_hours() * 100


employees = [FullTimeEmployee(160), PartTimeEmployee(80)]

for e in employees:
    print("Salary:", e.calculate_salary())