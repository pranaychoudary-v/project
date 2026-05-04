from student import Student
from marks import Marks
student = Student()
marks = Marks()
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Enter Marks")
    print("7. Exit")
    choice = input("Enter choice: ")
    if choice == '1':
        name = input("Name: ")
        age = int(input("Age: "))
        course = input("Course: ")
        student.add_student(name, age, course)
    elif choice == '2':
        student.view_students()
    elif choice == '3':
        id = int(input("ID: "))
        name = input("New Name: ")
        student.update_student(id, name)
    elif choice == '4':
        id = int(input("ID: "))
        student.delete_student(id)
    elif choice == '5':
        name = input("Search Name: ")
        student.search_student(name)
    elif choice == '6':
        id = int(input("Student ID: "))
        s1 = int(input("Subject1: "))
        s2 = int(input("Subject2: "))
        s3 = int(input("Subject3: "))
        marks.add_marks(id, s1, s2, s3)
    elif choice == '7':
        break
    else:
        print("Invalid Choice")