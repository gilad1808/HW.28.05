from employee import Employee

class Company:
    def __init__(self, name):
        self.__name = name
        self.__employees = []

    def add_employee(self, employee):
        if employee not in self.__employees:
            self.__employees.append(employee)
            print(f"employee {employee.first_name} {employee.last_name} added")
        else:
            print(f"employee {employee.first_name} {employee.last_name} already exists")

    def annual_expense(self):
        annual_expense = 0
        for employee in self.__employees:
            annual_expense += (employee.monthly_salary * 12) + (employee.annual_bonus())
        return annual_expense