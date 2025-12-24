from salary_calculator import SalaryCalculator

class Employee:
    def __init__(self, emp_id, name, role_id, basic, hra, allowance_percentage):
        self.emp_id = emp_id
        self.name = name
        self.role_id = role_id
        self.basic = basic
        self.hra = hra
        self.allowance_percentage = allowance_percentage

    def get_allowance(self):
        return SalaryCalculator.get_allowance(self)

    def get_salary(self):
        return SalaryCalculator.get_salary(self)
