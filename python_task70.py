# -----Student & Employee Management system-----
marks = [45,67,89,34,75,92,50,38,81,56]

#---Student marks filtering---
passed_loop = []                                            #Traditional loop
for m in marks:
    if m >= 50:
        passed_loop.append(m)

passed = [m for m in marks if m >= 50]                      #List comprehension               
distinction = [m for m in marks if m >= 75]
squared_passed = [m ** 2 for m in passed]

print("All marks:", marks)
print("Passed students (Loop):", passed_loop)
print("Passed students (List Comprehension):", passed)
print("Distinction students:", distinction)
print("Squared passed marks:", squared_passed)

#---Reusable functions---
def add(a,b):
    return a + b
def calculate_average(mark_list):
    return sum(mark_list) / len(mark_list)
def assign_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "Fail"

print("\nAddition:", add(10,20))
print("Average marks:", calculate_average(marks))
print("Grade for 92:", assign_grade(92))
print("Grade for 80:", assign_grade(80))
print("Grade for 60:", assign_grade(60))
print("Grade for 40:", assign_grade(40))

#---Types of function arguments---
def student_details(name, age, course):                        #positional and keyword arguments
    print(f"\nName: {name}, Age: {age}, Course: {course}")
student_details("Sreelakshmi", 20, course="python")

def calculate_discount(price, discount=10):                    #Default argument
    final_price = price - (price * discount / 100)
    return final_price

print("price after default discount:", calculate_discount(1000))
print("price after 20% discount:", calculate_discount(1000, 20))

def average_marks(*args):                                      # *args
    return sum(args) / len(args)
print("Average using *args:", average_marks(80,90,70,85))

def student_profile(**kwargs):                                 # **kwargs
    print("\nStudent profile:")
    for key, value in kwargs.items():
        print(key, ":", value)

student_profile(name="Sreelakshmi", age=20, course="python", city="kochi")

#---employee class---
class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print(f"\nEmployee ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")
        print(f"Monthly salary: {self.salary}")

    def annual_salary(self):
        return self.salary * 12

    def is_high_earner(self):
        return self.salary >= 50000

emp1 = Employee(101, "Rahul", "IT", 60000)
emp1.display_details()
print("Annual salary:", emp1.annual_salary())
print("High earner:", emp1.is_high_earner())

emp2 = Employee(102, "Anjali", "HR", 35000)
emp2.display_details()
print("Annual salary:", emp2.annual_salary())
print("High earner:", emp2.is_high_earner())

#---Inheritance---
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print(f"\nName: {self.name}")
        print(f"Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, student_id, marks):
        super().__init__(name, age)
        self.student_id = student_id
        self.marks = marks

    def display_student(self):
        self.display_person()
        print(f"Student ID: {self.student_id}")
        print(f"Marks: {self.marks}")
        print(f"Grade: {assign_grade(self.marks)}")

    def is_passed(self):
        return self.marks >= 50

student1 = Student("Sreelakshmi", 20, "S001", 92)
student1.display_student()
print("Passed:", student1.is_passed())

student2 = Student("Arjun", 22, "S002", 42)
student2.display_student()
print("Passed:", student2.is_passed())


