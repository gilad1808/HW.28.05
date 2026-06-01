from role import Role
from employee import Employee
from company import Company

if __name__ == '__main__':
    role1 = Role("Developer", "Writes code", 3)
    role2 = Role("devops", "development & operations", 1.5)
    role3 = Role("fron end", "graphics", 2)
    role4 = Role("manager", "manage people", 4)

    employee1 = Employee("Gilad", "Levi", 10000, "Tel Aviv", role1, "gilad@gmail.com")
    employee2 = Employee("maya", "zeltser", 12000, "petach tikva", role3, "maya@gmail.com")
    #employee2.print_employee()

    company1 = Company("google")
    company2 = Company("microsoft")

    company1.add_employee(employee1)

    # employee1.promote(role4)
    # employee1.print_employee()
