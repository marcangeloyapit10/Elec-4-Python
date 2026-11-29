# Marc Angelo F. Yapit
# IV - BSIT - A
# p2_main.py
# November 28, 2026

import student_utils
from student_utils import calculate_average, determine_pass_fail
from datetime import datetime

print("===================================")
print("       STUDENT GRADE REPORT")
print("===================================")

# Ask for student information
student_name = input("Enter student name: ")

# Ask how many grades to enter
num_grades = int(input("How many grades will you enter? "))

grades = []

# Get grades from the user
for i in range(num_grades):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

# Use imported functions
average = calculate_average(grades)
result = determine_pass_fail(average)

highest = student_utils.get_highest_grade(grades)
lowest = student_utils.get_lowest_grade(grades)

# Get current date and time
current_time = datetime.now()

# Display report
print("\n===================================")
print("          GRADE SUMMARY")
print("===================================")

print(f"Student Name: {student_name}")
print(f"Grades: {grades}")
print(f"Average: {average:.2f}")
print(f"Highest Grade: {highest}")
print(f"Lowest Grade: {lowest}")
print(f"Status: {result}")

print("-----------------------------------")
print("Report Generated:", current_time.strftime("%B %d, %Y %I:%M %p"))
print("===================================")
