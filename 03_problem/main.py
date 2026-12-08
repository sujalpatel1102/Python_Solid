class Employee:
    def __init__(self, name, salary,allowance):
        self.name = name
        self.salary = salary
        self.allowance = allowance

    def calculate_salary(self):
        pass

class Devloper(Employee):
    def calculate_salary(self):
        total_salary = self.salary * self.allowance
        return total_salary

class Manager(Employee):
    def calculate_salary(self):
        total_salary = self.salary * self.allowance
        return total_salary
    
class Intern(Employee):
    def calculate_salary(self):
        total_salary = self.salary * self.allowance
        return total_salary

class Tester(Employee):
    def calculate_salary(self):
        total_salary = self.salary * self.allowance
        return total_salary


class EmployeeReport:

    def generate_report(self, employee):

        print("\n----- EMPLOYEE SALARY REPORT -----")

        print("Employee Name:", employee.name)

        print("Basic Salary:", employee.salary)

        print("Total Salary:", employee.calculate_salary())


emp1=Devloper("Alice", 50000, 1.2)
emp2=Manager("Bob", 60000, 1.5)
emp3=Intern("Charlie", 30000, 1.1)
emp4=Tester("David", 40000, 1.3)


employees = [emp1, emp2, emp3, emp4]

report = EmployeeReport()

for employee in employees:
    report.generate_report(employee)