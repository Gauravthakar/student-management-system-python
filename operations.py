import storage
from student import Student
import validation

def add_student():
    while True:
        try:
            stud_id = int(input("Enter Student ID : "))
        except ValueError:
            print("ID should contain numbers only.")
            continue

        if stud_id < 100 or stud_id > 99999:
            print("ID should be between 100 and 99999.")
            continue

        students = storage.load_students()
        if validation.is_duplicate_id(students, stud_id):
            print("Student ID already exists.")
            continue
        break
        
    while True:
        name = input("Enter Student Name : ").strip().title()

        if validation.validate_name(name):
            break
        print("Name should contain alphabets only.")

    while True:
        course = input("Enter Course : ").strip().title()

        if validation.validate_course(course):
            break
        print("Invalid course name.")

    while True:
        try:
            marks = int(input("Enter Marks (0 - 100) : "))

            if validation.validate_marks(marks):
                break
            print("Marks should be between 0 and 100.")
        except ValueError:
            print("Please enter numeric marks.")

    student = Student(stud_id, name, course, marks)
    
    students = storage.load_students()
    students.append(student.to_Dict())

    storage.save_students(students)

    print("Student added successfully!")


def display_students(students):
    if students is None or (len(students) == 0):
        print("Students not found.")
        return
    
    print("\nStudent List")
    print("-" * 70)
    print(f"{'ID':<10} {'NAME':<20} {'COURSE':<15} {'MARKS':>10} {'GRADE':>10}")
    print("-" * 70)

    for student in students:
        grade = calculate_grade(student['marks'])
        print(
            f"{student['id']:<10}"
            f"{student['name']:<20}"
            f"{student['course']:<15}"
            f"{student['marks']:>10}"
            f"{grade:>10}"
            )

    print("-" * 70)


def view_students():
    students = storage.load_students()
    display_students(students)


def search_student():
    stud_id = int(input("Enter student ID : "))

    students = storage.load_students()
    found_student = None

    for student in students:
        if student['id'] == stud_id:
            found_student = student
            break

    if found_student:
        print("\nStudent Found")
        print("-" * 30)
        print(f"Student ID : {found_student['id']}")
        print(f"Name       : {found_student['name']}")
        print(f"Course     : {found_student['course']}")
        print("-" * 30)
    else:
        print("Student not found.")


def search_student_by_name():
    stud_name = input("Enter NAME to search : ")

    students = storage.load_students()
    found_students = []

    for student in students:
        if stud_name.lower() in student['name'].lower():
            found_students.append(student)

    display_students(found_students)


def search_student_by_course():
    course = input("Enter COURSE to search : ")

    students = storage.load_students()
    found_students = []

    for student in students:
        if course.lower() in student['course'].lower():
            found_students.append(student)

    display_students(found_students)


def update_student():
    stud_id = int(input("Enter student ID : "))

    students = storage.load_students()

    for student in students:
        if student['id'] == stud_id:
            print("\nCurrent Details.")
            print('-' * 30)
            print(f"Name   : {student['name']}")
            print(f"Course : {student['course']}")

            new_name = input(f"Enter New Name ({student['name']}): ")
            new_course = input(f"Enter New Course ({student['course']}): ")

            if new_name:
                student['name'] = new_name

            if new_course:
                student['course'] = new_course

            storage.save_students(students)

            print("Student Updated Successfully!")
            return
    
    print("Student Not Found.")


def delete_student():
    stud_id = int(input("Enter Student ID to delete : "))

    students = storage.load_students()

    for student in students:
       if student['id'] == stud_id:
           confirm = input(
               f"Are you sure you want to delete {student['name']}? (y/n) : ")
           
           if confirm.lower() == 'y':
               students.remove(student)
               storage.save_students(students)
               print("Student deleted successfully!")
           
           else:
               print("Delete cancelled.")

           return

    print("Student not found.")


def calculate_grade(marks):

    marks = marks

    if marks >= 90:
        return "A"
    
    elif marks >= 80:
        return "B"
    
    elif marks >= 70:
        return "C"
    
    elif marks >= 60:
        return "D"
    
    else:
        return "F"
    

def student_statistics():
    
    students = storage.load_students()

    if len(students) == 0:
        print("Students not found.")
        return
    
    total_students = len(students)
    total_marks = 0
    highest_student = students[0]
    lowest_student = students[0]

    for student in students:
        # marks = int(student['marks'])
        marks = student['marks']
        total_marks += marks

        if marks > highest_student['marks']:
            highest_student = student

        if marks < lowest_student['marks']:
            lowest_student = student

    average_marks = total_marks / total_students

    print("\nStudent Statistics")
    print("-" * 30)
    print(f"Total Students : {total_students}")
    print(f"Average Marks : {average_marks:.2f}")
    print(
        f"Highest Marks : "
        f"{highest_student['marks']} "
        f"({highest_student['name']})"
    )
    print(
        f"Lowest Marks : "
        f"{lowest_student['marks']} "
        f"({lowest_student['name']})"
    )
    print("-" * 30)


def sort_students():
    students = storage.load_students()

    if len(students) == 0:
        print("Student not found.")
        return
    
    print("\nSort Students")
    print("1. Sort by ID")
    print("2. Sort by Name")
    print("3. Sort by Marks")

    choice = input("Enter your choice : ")

    if choice == '1':
        students.sort(key= lambda student: student['id'])

    elif choice == '2':
        students.sort(key= lambda student : student['name'].lower())

    elif choice == '3':
        students.sort(key= lambda student : int(student['marks']))

    else:
        print("Invalid choice.")
        return
    
    print("\nStudent List")
    print("-" * 60)
    print(f"{'ID':<10} {'NAME':<20} {'COURSE':<15} {'MARKS':>10}")
    print("-" * 60)

    for student in students:
        print(
            f"{student['id']:<10}"
            f"{student['name']:<20}"
            f"{student['course']:<15}"
            f"{student['marks']:>10}"
            )
        
    print("-" * 60)