# super() : Create Employee → Developer → SeniorDeveloper and use super() to initialize parent attributes.

class Employee:
    def __init__(self,name,age):
        self.name = name 
        self.age = age

class Developer(Employee):
    def __init__(self,name,age,Department):
        super().__init__(name,age)
        self.Dept = Department

class SeniorDeveloper(Developer):
    def __init__(self,name,age,Department,project,salary):
        super().__init__(name,age,Department)
        self.project = project
        self.salary = salary


# instance of SeniorDeveloper
sd = SeniorDeveloper("Ravi Khatana",21,"IT","ERP",50000)

# instance of Developer
d = Developer("Mohit sojitra",22,"IT")

print("Some attributes of Senior Developer class :")
print(sd.name)
print(sd.Dept)
print(sd.project)

print("\nsome attributes of Developer class : ")
print(d.name)
print(d.Dept)
        
        
