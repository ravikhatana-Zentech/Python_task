# Classes & ObjectsCreate a Student class with name, age, and course. Create 3 objects and display their information.




class Student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course


# instance of class 
s1 = Student("Ravi",21,"MCA")
s2 = Student("Mohit",22,"MCA")
s3 = Student("Pawan",19,"BCA")

#details of first instance :
print(f"name of student : {s1.name}, age : {s1.age}, course : {s1.course}")

#details of Second instance :
print(f"name of student : {s2.name}, age : {s2.age}, course : {s2.course}")

#details of third instance :
print(f"name of student : {s3.name}, age : {s3.age}, course : {s3.course}")