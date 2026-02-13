
admin_username = "admin"
admin_password = "1234"

students = {}
courses = {}
teachers = {}

def admin_login():
    username = input("Enter username:- ")
    password = input("Enter password:- ")

    if username == admin_username and password == admin_password:
        print("Login successful")
        return True
    else:
        print("Invalid login")
        return False

def add_student():
    student_id = input("Enter student id:- ")

    if student_id in students:
        print("Student already exists")
        return

    name = input("Enter student name:- ")
    age = input("Enter student age:- ")
    course = input("Enter course name:- ")

    students[student_id] = {
        "name": name,
        "age": age,
        "course": course,
        "marks": 0,
        "result":- "Not Assigned"
    }

    print("Student added successfully")


def view_students():
    if len(students) == 0:
        print("No student records found")
        return

    for student_id, data in students.items():
        print("\nStudent ID: - ", student_id)
        print("Name: - ", data["name"])
        print("Age: - ", data["age"])
        print("Course: - ", data["course"])
        print("Marks: - ", data["marks"])
        print("Result: - ", data["result"])


def update_student():
    student_id = input("Enter student id to update:- ")

    if student_id not in students:
        print("Student not found")
        return

    students[student_id]["name"] = input("Enter new name:- ")
    students[student_id]["age"] = input("Enter new age:- ")
    students[student_id]["course"] = input("Enter new course:- ")

    print("Student updated successfully")


def search_student():
    student_id = input("Enter student id to search:- ")

    if student_id in students:
        data = students[student_id]
        print("\nStudent Details")
        print("Name: - ", data["name"])
        print("Age: - ", data["age"])
        print("Course: - ", data["course"])
        print("Marks: - ", data["marks"])
        print("Result: - ", data["result"])
    else:
        print("Student not found")


def delete_student():
    student_id = input("Enter student id to delete:- ")

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully")
    else:
        print("Student not found")


def view_students_by_course():
    course_name = input("Enter course name:- ")
    found = False

    for student_id, data in students.items():
        if data["course"].lower() == course_name.lower():
            print("ID: - ", student_id, "Name: - ", data["name"])
            found = True

    if not found:
        print("No students found in this course")


def add_marks():
    student_id = input("Enter student id:- ")

    if student_id not in students:
        print("Student not found")
        return

    marks = int(input("Enter marks (0-100):- "))
    students[student_id]["marks"] = marks

    if marks >= 35:
        students[student_id]["result"] = "Pass"
    else:
        students[student_id]["result"] = "Fail"

    print("Marks and result updated")

def add_course():
    course_id = input("Enter course id:- ")
    course_name = input("Enter course name:- ")
    duration = input("Enter course duration:- ")

    courses[course_id] = {
        "name": course_name,
        "duration": duration
    }

    print("Course added successfully")


def view_courses():
    if len(courses) == 0:
        print("No courses available")
        return

    for course_id, data in courses.items():
        print("\nCourse ID: - ", course_id)
        print("Name: - ", data["name"])
        print("Duration: - ", data["duration"])

def add_teacher():
    teacher_id = input("Enter teacher id:- ")
    teacher_name = input("Enter teacher name:- ")
    subject = input("Enter subject name:- ")

    teachers[teacher_id] = {
        "name": teacher_name,
        "subject": subject
    }

    print("Teacher added successfully")


def view_teachers():
    if len(teachers) == 0:
        print("No teacher records found")
        return

    for teacher_id, data in teachers.items():
        print("\nTeacher ID: - ", teacher_id)
        print("Name: - ", data["name"])
        print("Subject: - ", data["subject"])



#  This is Main 

if admin_login():

    while True:
        print("\n----- College Management System -----")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Search Student")
        print("5. Delete Student")
        print("6. View Students by Course")
        print("7. Add Marks & Result")
        print("8. Add Course")
        print("9. View Courses")
        print("10. Add Teacher")
        print("11. View Teachers")
        print("12. Exit")

        choice = input("Enter your choice:- ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            search_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            view_students_by_course()
        elif choice == "7":
            add_marks()
        elif choice == "8":
            add_course()
        elif choice == "9":
            view_courses()
        elif choice == "10":
            add_teacher()
        elif choice == "11":
            view_teachers()
        elif choice == "12":
            print("Program terminated")
            break
        else:
            print("Invalid choice")
