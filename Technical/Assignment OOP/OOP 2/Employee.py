class Employee:
    total_employees = 0

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = float(salary)
        Employee.total_employees += 1

    def display_details(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | "
              f"Department: {self.department} | Salary: {self.salary:.2f}")

    def increase_salary(self, percentage):
        if percentage < 0:
            raise ValueError("Percentage cannot be negative.")
        self.salary += self.salary * percentage / 100

    @classmethod
    def from_string(cls, data):
        emp_id, name, department, salary = data.split("-")
        return cls(emp_id, name, department, float(salary))

emp = Employee()
