# Employee-payroll-system
class Employee:
    def __init__(self, emp_id, name, role, salary):
        self.emp_id = emp_id
        self.name = name
        self.role = role
        self.salary = salary

    def calculate_pay(self, hours_worked):
        # Assuming salary is hourly for simplicity
        return self.salary * hours_worked

    def __str__(self):
        return f"ID: {self.emp_id}, Name: {self.name}, Role: {self.role}, Salary/hr: {self.salary}"


class PayrollSystem:
    def __init__(self):
        self.employees = {}

    def add_employee(self, employee):
        self.employees[employee.emp_id] = employee

    def remove_employee(self, emp_id):
        if emp_id in self.employees:
            del self.employees[emp_id]
            print(f"Employee {emp_id} removed.")
        else:
            print("Employee not found.")

    def generate_payroll(self, emp_id, hours_worked):
        if emp_id in self.employees:
            employee = self.employees[emp_id]
            pay = employee.calculate_pay(hours_worked)
            print(f"Payroll for {employee.name}: ₹{pay}")
        else:
            print("Employee not found.")

    def show_all_employees(self):
        for emp in self.employees.values():
            print(emp)


# Example usage
if __name__ == "__main__":
    payroll = PayrollSystem()

    # Add employees
    emp1 = Employee(101, "Jasleen", "Developer", 500)  # hourly rate
    emp2 = Employee(102, "Arjun", "Designer", 400)

    payroll.add_employee(emp1)
    payroll.add_employee(emp2)

    # Show employees
    payroll.show_all_employees()

    # Generate payroll
    payroll.generate_payroll(101, 40)  # 40 hours worked
    payroll.generate_payroll(102, 35)

    # Remove employee
    payroll.remove_employee(102)
    payroll.show_all_employees()
