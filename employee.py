from role import Role

class Employee:
    def __init__(self, first_name, last_name, monthly_salary, city, role, email):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__monthly_salary = monthly_salary
        self.__city = city
        self.__role = role
        self.__email = email

    @property
    def first_name(self):
        return self.__first_name
    @property
    def last_name(self):
        return self.__last_name
    @property
    def monthly_salary(self):
        return self.__monthly_salary
    @property
    def city(self):
        return self.__city
    @property
    def role(self):
        return self.__role
    @property
    def email(self):
        return self.__email

    @first_name.setter
    def first_name(self, first_name):
        self.__first_name = first_name
    @last_name.setter
    def last_name(self, last_name):
        self.__last_name = last_name
    @monthly_salary.setter
    def monthly_salary(self, salary):
        self.__monthly_salary = salary
    @city.setter
    def city(self, city):
        self.__city = city
    @role.setter
    def role(self, role):
        self.__role = role
    @email.setter
    def email(self, email):
        self.__email = email

    def __calculate_bonus(self):
        bonus = self.__monthly_salary * self.__role.monthly_salary_factor
        return bonus

    def get_bonus(self):
        bonus = self.__calculate_bonus()
        print(f"{self.__first_name} your bonus is: {bonus}")

    def annual_bonus(self):
        return self.__calculate_bonus()

    def print_employee(self):
        print(f"first name is: {self.first_name}")
        print(f"last name is: {self.last_name}")
        print(f"monthly salary is: {self.monthly_salary}")
        print(f"city is: {self.city}")
        print(f"role name is: {self.role.name}")
        print(f"role description is {self.role.description}")
        print(f"role factor is: {self.role.monthly_salary_factor}")
        print(f"email is: {self.email}")

    def promote(self, role):
        self.role = role



