# -----Student Information & Grading System-----
name = input('Enter full name:')
age = input('Enter age:')
course = input('Enter course:')
employment_status = input('Employment status (Employed/Unemployed):')
monthly_stipend = float(input('Enter monthlystipend:'))

print("\n----- Student Profile -----")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Employment Status: {employment_status}")
print(f"Monthly Stipend: {monthly_stipend}")

print(f"\nFirst 3 letters: {name[:3]}")
print(f"Name in uppercase: {name.upper()}")

student_details = (name, age, course)
print(f"\nStudent details (tuple): {student_details}")

marks = [85,90,78,85,92]
print(f"\nMarks list: {marks}")

marks.append(88)
print(f"After adding 88: {marks}")

marks.remove(78)
print(f"After removing 78: {marks}")

marks.sort()
print(f"Sorted marks: {marks}")

unique_marks = list(set(marks))
print(f"Unique marks: {unique_marks}")

#Dictionary
subject_marks = {"python":85, "SQL":90, "Excel":78}
print(f"\nSubject marks: {subject_marks}")

subject_marks["Excel"] = 82
subject_marks["Power BI"] = 88
print(f"Updated subject marks: {subject_marks}")

#Frozenset
subjects = frozenset(subject_marks.keys())
print(f"\nSubjects (frozenset): {subjects}")

#Set operations
online_students = {"Anjali", "Rahul", "Sneha", "Arun"}
offline_students = {"Rahul", "Priya", "Arun", "Meera"}

print(f"\nCommon students: {online_students & offline_students}")
print(f"All registered students: {online_students | offline_students}")
print(f"Exclusively online students: {online_students - offline_students}")

#Average & Grade
average = sum(subject_marks.values()) / len(subject_marks)
print(f"nAverage marks: {average:.2f}")
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"

print(f"Grade: {grade}")

#Data types
print("\n-----Data Types-----")
print(f"name: {type(name)}")
print(f"agr: {type(age)}")
print(f"monthly_stipend: {type(monthly_stipend)}")
print(f"student_details: {type(student_details)}")
print(f"marks: {type(marks)}")
print(f"subject_marks; {type(subject_marks)}")
print(f"subjects: {type(subjects)}")