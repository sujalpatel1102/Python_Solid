from abc import ABC, abstractmethod


class Employee:
    def __init__(self, emp_id, name, salary, role="Developer"):
        self.id = emp_id
        self.name = name
        self.salary = salary
        self.role = role


class SalaryService:
    def __init__(self, base_salary, bonus=0, tax_rate=0.1):
        self.base_salary = base_salary
        self.bonus = bonus
        self.tax_rate = tax_rate

    def gross_salary(self):
        return self.base_salary + self.bonus

    def tax_amount(self):
        return self.gross_salary() * self.tax_rate

    def net_salary(self):
        return self.gross_salary() - self.tax_amount()


class ReportService:
    def __init__(self, employee, salary_service):
        self.employee = employee
        self.salary_service = salary_service

    def generate_report(self):
        report = f"Employee ID: {self.employee.id}\n"
        report += f"Employee Name: {self.employee.name}\n"
        report += f"Role: {self.employee.role}\n"
        report += f"Gross Salary: {self.salary_service.gross_salary()}\n"
        report += f"Tax Amount: {self.salary_service.tax_amount()}\n"
        report += f"Net Salary: {self.salary_service.net_salary()}\n"
        return report


class BonusStrategy(ABC):
    @abstractmethod
    def calculate(self, employee: Employee):
        pass


class FixedRoleBonusStrategy(BonusStrategy):
    def __init__(self, role_bonuses: dict[str, float] | None = None):
        self.bonuses: dict[str, float] = role_bonuses or {
            "Manager": 10000.0,
            "Developer": 5000.0,
            "Intern": 2000.0,
            "Designer": 4000.0,
        }

    def add_role(self, role: str, bonus: float) -> None:
        self.bonuses[role] = bonus

    def calculate(self, employee: Employee) -> float:
        return self.bonuses.get(employee.role, 0.0)


class BonusCalculator:
    def __init__(self, strategy: BonusStrategy):
        self.strategy = strategy

    def get_bonus(self, employee: Employee) -> float:
        return self.strategy.calculate(employee)

    def total_bonus(self, employees: list[Employee]) -> float:
        return sum(self.get_bonus(emp) for emp in employees)




emp1 = Employee(1, "Aarav", 60000, "Manager")
emp2 = Employee(2, "Priya", 45000, "Developer")
emp3 = Employee(3, "Rohan", 15000, "Intern")
emp4 = Employee(4, "Neha", 40000, "Designer")

employees = [emp1, emp2, emp3, emp4]

bonus_strategy = FixedRoleBonusStrategy()
bonus_calculator = BonusCalculator(bonus_strategy)

for emp in employees:
    bonus = bonus_calculator.get_bonus(emp)
    salary_service = SalaryService(base_salary=emp.salary, bonus=bonus, tax_rate=0.1)
    report_service = ReportService(emp, salary_service)
    print(report_service.generate_report())

print(f"Total Bonus for All Employees: {bonus_calculator.total_bonus(employees)}")