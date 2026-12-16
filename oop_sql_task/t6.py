# InheritanceCreate Person as a parent class with Student and Teacher child classes. 
# Give Person common attributes and let each child have its own method.

class Person:
    school = "ABC school"
    def show_school(self):
        print(f"school name is : {self.school}")

class Student(Person):
    def __init__(self,name,age,roll_no):
        self.name = name
        self.age = age
        self.roll_no = roll_no

    def show_student(self):
        print("Student Details :")
        print(f"student name is : {self.name}")
        print(f"student roll no : {self.roll_no}")
        print(f"student age : {self.age} ")

class Teacher(Person):
    def __init__(self,name,age,subject):
        self.name = name
        self.age = age
        self.subject = subject

    def show_teacher(self):
        print("Teacher details :")
        print(f"teacher name = {self.name}")
        print(f"subject : {self.subject}")
        print(f"age : {self.age}")
        

# student instance 
stu1 = Student("Ravi Khatana", 21, 101)
stu2 = Student("Nitin Khatana", 20, 102)

# Teacher instance
T1 = Teacher("Radhika Bhatiyal",25,"PC")

print("Teachers :")
T1.show_school()
T1.show_teacher()

print("\nStudents :")
stu1.show_school()
stu1.show_student()
stu2.show_school()
stu2.show_student()