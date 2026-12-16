# Instance, Class & Static Methods Add: display_info() as an instance method, 
#                                       change_company() as a class method and 
#                                       is_valid_salary() as a staticmethod to Employee.


class Employee:
    company_name = "Zentech"

    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display_info(self):
        print(f"company name : {self.company_name}")
        print(f"employee name : {self.name}")
        print(f"salary : {self.salary}")
        print(f"age : {self.age}")

    @classmethod
    def change_company(cls,company_name):
        cls.company_name = company_name

    @staticmethod
    def is_valid_salary(salary):
        if salary<=0:
            print("invalid salary")
        else:
            print("valid salary")



emp = Employee("Ravi",21,50000)
emp.display_info()
Employee.change_company("Zentech solution")
print("\nafter change :")
emp.display_info()

Employee.is_valid_salary(emp.salary)
Employee.is_valid_salary(-500)