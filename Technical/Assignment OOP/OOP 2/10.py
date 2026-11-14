
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def addEmployee(self, employee):
        self.employees.append(employee)
        print("Employee added")

    def displayEmployees(self):
        print("Department:", self.name)

        for employee in self.employees:
            print("Name:", employee.name)
            print("Salary:", employee.salary)

    def totalSalary(self):
        total = 0

        for employee in self.employees:
            total += employee.salary

        return total


e1 = Employee("Rahul", 30000)
e2 = Employee("Aman", 40000)

d = Department("IT")

d.addEmployee(e1)
d.addEmployee(e2)

d.displayEmployees()

print("Total Department Salary:", d.totalSalary())