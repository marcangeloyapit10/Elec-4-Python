
import os

FILE_NAME = "students.txt"

# Load existing student records
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    }
                    students.append(student)

    except FileNotFoundError:
        print("No existing student file found. Starting with an empty list.")

    return students


# Save student records to the file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


# Add a new student
def add_student(students):
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ")

    # Check if ID already exists
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Full Name: ")
    course = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))

        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# Display all students
def display_students(students):
    print("\n--- STUDENT RECORDS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("---------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])


# Search student by ID
def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")


# Update student information
def update_student(students):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            print("Student found! Enter the new information.")

            name = input("Enter New Full Name: ")
            course = input("Enter New Course/Section: ")

            try:
                average = float(input("Enter New General Average: "))

                if not 0 <= average <= 100:
                    print("Average must be between 0 and 100.")
                    return

            except ValueError:
                print("Invalid input! Please enter a valid number.")
                return

            student["name"] = name
            student["course"] = course
            student["average"] = average

            save_students(students)

            print("Student information updated successfully!")
            return

    print("Student not found.")


# Main program
def main():
    students = load_students()

    while True:
        print("\n==============================")
        print("  STUDENT INFORMATION SYSTEM")
        print("==============================")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
