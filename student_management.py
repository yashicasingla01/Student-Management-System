# Student Management System

students = []

#Function to add a student
def add_student():
    name = input("Enter student name:")
    student_id = input("Enter student ID:") 
    marks = float(input("Enter student marks:"))

    student = {
        "name": name,
        "id": student_id,
        "marks": marks

    }

    students.append(student)
    print("Student added successfully!")

#Function to view all students
def view_students():

    if len(students) == 0:
        print("No student records available.")
        return

    print("\n--- All Students ---")

    for student in students:
        print("Name:", student["name"])
        print("ID:", student["id"])
        print("Marks:", student["marks"])
        print("--------------------")


# Function to search student by ID
def search_student():

    student_id = input("Enter student ID to search: ")

    for student in students:

        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("ID:", student["id"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


# Function to calculate class average
def calculate_average():

    if len(students) == 0:
        print("No student records available.")
        return

    total_marks = 0

    for student in students:
        total_marks += student["marks"]

    average = total_marks / len(students)

    print("Class Average =", average)


# Main program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by ID")
    print("4. Calculate Class Average")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_average()

    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")



















