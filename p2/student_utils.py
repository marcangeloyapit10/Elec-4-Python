
# student_utils.py

def calculate_average(grades):
    return sum(grades) / len(grades)


def determine_pass_fail(average):
    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


def get_highest_grade(grades):
    return max(grades)


def get_lowest_grade(grades):
    return min(grades)


if __name__ == "__main__":
    print("Student Utilities Module")
