class Employee:
    count = 0

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

        Employee.count += 1

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)

    def increaseSalary(self, percentage):
        self.salary += self.salary * percentage / 100

    # Class method to create object from string
    @classmethod
    def createFromString(cls, data):
        emp_id, name, department, salary = data.split("-")
        return cls(int(emp_id), name, department, float(salary))

    # Class method to display total employees
    @classmethod
    def totalEmployees(cls):
        print("Total Employees:", cls.count)


e1 = Employee(102, "Aman", "HR", 40000)
e2 = Employee.createFromString("101-Rahul-IT-50000")

# Display employee details
print("Employee 1 Details:")
e1.display()
print("\nEmployee 2 Details:")
e2.display()

e2.increaseSalary(10)
print("\nAfter Salary Increase:")
e2.display()

Employee.totalEmployees()