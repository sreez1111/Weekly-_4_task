class Employee:
    def __init__(self, employee_name, employee_id, salary):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.salary = salary

    def increase_salary(self, amount):
        if amount > 0:
            self.salary += amount
            print(f"Salary increased by ₹{amount}")
        else:
            print("Invalid amount.")

    def display_details(self):
        print("Employee Name:", self.employee_name)
        print("Employee ID:", self.employee_id)
        print("Salary: ₹", self.salary)


# Creating object
emp1 = Employee("Sree Lakshmi", "EMP101", 30000)

# Testing methods
emp1.increase_salary(5000)
emp1.display_details()