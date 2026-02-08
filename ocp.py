class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        raise NotImplementedError()


class PermanentEmployee(Employee):
    def calculate_salary(self):
        return self.base_salary * 1.2


class ContractEmployee(Employee):
    def calculate_salary(self):
        return self.base_salary * 1.1


class Intern(Employee):
    def calculate_salary(self):
        return self.base_salary * 0.8


employee = Intern("Aruzhan", 150000)
print("Salary:", employee.calculate_salary())
