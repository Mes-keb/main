# Let's build a complete python project to demonstrate
# and practice lists, tuples and sets using real-world examples
# python data structures management system
# 1. project overview
# build a student manegment system that allows users to:
# add and remove students.
# store student imformation in lists.
# store fixed student records in tuples.
# use sets to prevent duplicate student IDs and course registrations.
# search for students.
# compare course registrations.
# display reports.
# 2. project structure
# python-data-structures/
# |
# |---main.py
# |---students.py
# |---courses.py
# |---reports.py
# |---README.md
# |---requirements.txt
# 3. Data structures used
# structure
# purpose
# example
# list
# store student records
# students - []
# tuple
# store fixed information
# student = ("Jhon", 20)
# set
# store unique student IDs
# student_ids = set()
# 4. Build the project

from students import add_student, display_students
from students import remove_student
from courses import register_course, display_courses

students = []
student_ids = set()
courses = set()

from students import add_student, display_students
from students import remove_student
from courses import register_course, display_courses

students = []
student_ids = set()
courses = set()

def menu():
    while True:
        print("/n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. add student")
        print("2. display students")
        print("3. remove student")
        print("4. register course")
        print("5. display courses")
        print("6. exit")

        choice = input("choose an option: ")
        if choice == "1":
            add_student(students, student_ids)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            remove_student(students, student_ids)
        elif choice == "4":
            register_course(courses)

        elif choice == "5":
            display_courses(courses)

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalvid option. Try again.")

if __name__ == "__main__":
    menu()
# Create students.py:
def add_student(students, student_ids):
    student_id = input("Student ID: ")
    if student_id in student_ids:
        print("student ID already exists!")
        return
    name = input("student name: ")
    age = int(input("student age: "))
    # Tuple: fixed student information
    student = (student_id, name, age)

    # list: stores student records
    students.append(student)

    # set: prevents duplicate student IDs
    student_ids.add(student_id)
    