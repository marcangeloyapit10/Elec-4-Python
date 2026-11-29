# Marc Angelo F. Yapit
# IV - BSIT - A
# P3: Student Record Manager
# November 28, 2026

# Collection of student names
students = []
student_names = set()


# Add a student
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    # Convert name to lowercase to prevent duplicates
    if name.lower() in student_names:
        print("Student already exists!")
    else:
        students.append(name)
        student_names.add(name.lower())
        print(f"{name} has been added successfully!")


# Remove a student
def remove_student():
    name = input("Enter student name to remove: ").strip()

    for student in students:
        if student.lower() == name.lower():
            students.remove(student)
            student_names.remove(student.lower())
            print(f"{student} has been removed successfully!")
            return

    print("Student not found!")


# Search for a student
def search_student():
    name = input("Enter name to search: ").strip().lower()

    if not name:
        print("Please enter a name to search.")
        return

    found = []

    for student in students:
        if name in student.lower():
            found.append(student)

    if found:
        print("\nStudent(s) found:")
        for student in found:
            print("-", student)
    else:
        print("No matching student found!")


# Display all students
def display_students():
    if not students:
        print("\nNo students in the record.")
        return

    print("\n===== STUDENT RECORDS =====")

    sorted_students = sorted(students, key=str.lower)

    for number, student in enumerate(sorted_students, start=1):
        print(f"{number}. {student}")

    print("---------------------------")
    print(f"Total Students: {len(students)}")


# Main menu
def main():
    while True:
        print("\n===== STUDENT RECORD MANAGER =====")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            remove_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("Thank you for using Student Record Manager!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


# Run the program
if __name__ == "__main__":
    main()


# Difference between List and Set:
# A list is an ordered collection that allows duplicate values.
# A set is an unordered collection that only stores unique values.
# In this program, I used a list to store and display student names.
# I used a set to check if a student name already exists and prevent duplicates.
