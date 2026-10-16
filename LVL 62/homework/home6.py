class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_salary(self):
        print(f"{self.name}-ის ანაზღაურება: {self.salary}")


class Manager(Employee):
    def bonus_salary(self):
        self.salary = self.salary * 1.2
        print(f"{self.name}-ის ხელფასი ბონუსით: {self.salary}")


emp = Employee("ნინო", 2000)
emp.get_salary()

man = Manager("დავით", 3000)
man.get_salary()
man.bonus_salary()