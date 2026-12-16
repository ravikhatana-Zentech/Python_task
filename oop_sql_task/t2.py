# init ConstructorCreate an Employee class with name, salary, and department. Initialize them using init().
class Employee:
    def __init__(self,name,salary,dept):
        self.name = name
        self.salary = salary
        self.dept = dept

# instance of Employee class:
emp1 = Employee("Ravi",50000,"IT")
print(f"Employee name is {emp1.name} working in {emp1.dept} department and salary is {emp1.salary}")


        