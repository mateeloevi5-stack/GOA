class Employee:

  def __init__(self, name, salary):
    self.name = name
    self.salary = salary


class Manager(Employee):

  def __init__(self, name, salary, department):
    super().__init__(name, salary)
    self.department = department


mgr = Manager("გიორგი", 3000, "IT")
print(mgr.name, mgr.salary, mgr.department)