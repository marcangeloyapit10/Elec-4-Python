# Name: Marc Angelo F. Yapit
# IV - BSIT - A
# P7: Student Management System with Classes
# Date: December 05, 2026

# Class 1: Student
class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.__grade = grade  # Private attribute

    # Display student information
    def display_info(self):
        print(f"\nStudent ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.__grade}")
        print("-" * 30)

    # Update student information
    def update_info(self, name, age):
        self.name = name
        self.age = age

    # Get private grade
    def get_grade(self):
        return self.__grade

    # Set private grade with validation
    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
            print("Grade successfully updated!")
            return True
        else:
            print("Invalid grade! Enter a grade from 0 to 100.")
            return False


# Class 2: Subject
class Subject:
    def __init__(self, subject_name, teacher):
        self.subject_name = subject_name
        self.teacher = teacher

    def display_subject(self):
        print(f"Subject: {self.subject_name}")
        print(f"Teacher: {self.teacher}")


# Class 3: Section
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Add student to section
    def add_student(self, student):
        self.students.append(student)

    # Display all students
    def display_students(self):
        print("\n========== SECTION INFORMATION ==========")
        print(f"Section: {self.section_name}")
        self.subject.display_subject()

        print("\n========== STUDENT LIST ==========")

        for student in self.students:
            student.display_info()

    # Find student using Student ID
    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None


# MAIN PROGRAM

# Create subject and section
subject1 = Subject("Elec 4", "Mr. Carl")
section1 = Section("BSIT 1A", subject1)

# Create three student objects
student1 = Student("23-LN-5108", "Marc Angelo Yapit", 19, 90)
student2 = Student("23-LN-5109", "Maria Santos", 20, 85)
student3 = Student("23-LN-5110", "Ana Reyes", 18, 88)

# Add students to section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

# Display all students
section1.display_students()

# Select student to update
print("\n========== UPDATE STUDENT GRADE ==========")

print("\nSelect a student:")

for student in section1.students:
    print(f"{student.student_id} - {student.name}")

student_id = input("\nEnter Student ID: ")

# Find selected student
selected_student = section1.find_student(student_id)

if selected_student:
    print(f"\nSelected Student: {selected_student.name}")
    print(f"Current Grade: {selected_student.get_grade()}")

    # Ask for new grade
    while True:
        try:
            new_grade = float(input("Enter new grade (0-100): "))

            if selected_student.set_grade(new_grade):
                break

        except ValueError:
            print("Invalid input! Please enter a number.")

    print("\nStudent grade updated successfully!")

else:
    print("\nStudent ID not found!")

# Display final student list
section1.display_students()
