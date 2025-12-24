from employee_report import EmployeeReport
from roles import Roles
from employee import Employee

class Program:
    @staticmethod
    def main(args):
        employees = []

        print("Enter employee information")

        for i in range(4):
            print("Employee No : " + str(i + 1))

            emp = Employee()
            emp.set_emp_id(input("Id : "))
            emp.set_name(input("Name : "))
            emp.set_basic(float(input("Basic : ")))
            emp.set_hra(float(input("HRA : ")))
            emp.set_allowance_percentage(float(input("Percentage of Allowance : ")))

            print("Enter Role Id : ")
            for role in Roles:
                print(str(role.value) + ". " + role.name)

            emp.set_role_id(int(input()))
            employees.append(emp)

        report_date = input("Enter the date of the report (dd/mm/yyyy) : ")
        report = EmployeeReport(report_date)
        report.display_employees(employees)

        input()

if __name__ == "__main__":
    import sys
    Program.main(sys.argv[1:])
