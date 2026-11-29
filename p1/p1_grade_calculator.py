# Marc Angelo F. Yapit
# IV - BSIT - A
# P1: Student Grade Calculator
# November 28, 2026

# Function 1: Accept student's grades
def enter_grades():
    grades = []

    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))

            if num_subjects > 0:
                break
            else:
                print("Please enter at least 1 subject.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    for i in range(num_subjects):
        while True:
            try:
                grade = float(input(f"Enter grade for subject {i + 1}: "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Grade must be between 0 and 100.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    return grades


# Function 2: Compute average grade
def compute_average(grades):
    return sum(grades) / len(grades)


# Function 3: Get highest grade
def get_highest(grades):
    return max(grades)


# Function 4: Get lowest grade
def get_lowest(grades):
    return min(grades)


# Function 5: Determine pass or fail
def get_status(grades):
    average = compute_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Function 6: Display results
def display_results(grades):
    if not grades:
        print("\nNo grades available. Please enter grades first.")
        return

    print("\n========== STUDENT GRADE RESULTS ==========")
    print(f"Grades: {grades}")
    print(f"Average Grade: {compute_average(grades):.2f}")
    print(f"Highest Grade: {get_highest(grades):.2f}")
    print(f"Lowest Grade: {get_lowest(grades):.2f}")
    print(f"Status: {get_status(grades)}")
    print("============================================")


# Main Program
student_grades = []

while True:
    print("\n===== STUDENT GRADE CALCULATOR =====")
    print("[1] Enter Grades")
    print("[2] View Results")
    print("[3] Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_grades = enter_grades()
        print("\nGrades successfully saved!")

    elif choice == "2":
        display_results(student_grades)

    elif choice == "3":
        print("\nThank you for using the Student Grade Calculator!")
        break

    else:
        print("\nInvalid choice! Please select 1, 2, or 3.")


# Local and Global Variables:
# A local variable is created inside a function and can only be used within that function.
# For example, the grades variable inside enter_grades() is a local variable.
# A global variable is created outside functions and can be accessed throughout the program.
# In this program, student_grades is a global variable because it is declared outside the functions.
