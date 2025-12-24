from salary_calculator import SalaryCalculator
from role_builder import RoleBuilder

class Employee:
    def __init__(self):
        self.emp_id = ""
        self.name = ""
        self.role_id = 0
        self.basic = 0.0
        self.hra = 0.0
        self.allowance_percentage = 0.0

    # Setter methods
    def set_emp_id(self, emp_id):
        self.emp_id = emp_id

    def set_name(self, name):
        self.name = name

    def set_role_id(self, role_id):
        self.role_id = role_id

    def set_basic(self, basic):
        self.basic = basic

    def set_hra(self, hra):
        self.hra = hra

    def set_allowance_percentage(self, allowance_percentage):
        self.allowance_percentage = allowance_percentage

    # Delegation methods
    def get_allowance(self):
        return SalaryCalculator.get_allowance(self)

    def get_salary(self):
        return SalaryCalculator.get_salary(self)

    def get_role_description(self):
        return RoleBuilder.get_role_description(self.role_id)
