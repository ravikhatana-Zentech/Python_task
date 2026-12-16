# Instance vs Class Variables : Add a class variable company_name to Employee. 
# Create multiple employees and demonstrate the difference between instance and class variables.

class Company:
    Company_name = "Zentech Solutions"
    def __init__(self,name,salary,age):
        self.name = name
        self.salary = salary
        self.age = age

# first instance of company :
c1 = Company("Ravi",50000,21)

# second instance of company:
c2 = Company("Mohit",55000,22)

#class variable
print(f"company of first instance : {c1.Company_name}")
print(f"company of Second instance : {c2.Company_name}")

#instance variable
print(f"name of first employee is {c1.name} and his salary is {c1.salary}")
print(f"name of second employee is {c2.name} and his salary is {c2.salary}")
