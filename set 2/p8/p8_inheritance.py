# Name: Marc Angelo F. Yapit
# IV - BSIT - A
# P8: Inheritance and Polymorphism
# Date: December 05, 2026
# Demonstrates parent classes, child classes, method overriding, and polymorphism.

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi! My name is {self.name} and I am {self.age} years old.")


# Child class: Student inherits from Person
class Student(Person):
    def __init__(self, name, age, course, year_level):
        super().__init__(name, age)
        self.course = course
        self.year_level = year_level

    # Override the introduce() method
    def introduce(self):
        print(
            f"Hi! I am {self.name}, a {self.age}-year-old "
            f"student taking {self.course}. "
            f"I am currently in Year {self.year_level}."
        )


# Child class: Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject, department):
        super().__init__(name, age)
        self.subject = subject
        self.department = department

    # Override the introduce() method
    def introduce(self):
        print(
            f"Hello! I am Teacher {self.name}, "
            f"{self.age} years old. I teach {self.subject} "
            f"under the {self.department} department."
        )


# Create objects from different classes
person1 = Person("Ana", 20)
student1 = Student("Marc Angelo Yapit", 22, "Information Technology", 2)
teacher1 = Teacher("Sir Carl Ferrer", 35, "Python Programming", "Computer Studies")

# Demonstrate polymorphism using one list
people = [person1, student1, teacher1]

print("=== PERSON INTRODUCTIONS ===")

for person in people:
    person.introduce()


# Explanation:
# This program demonstrates inheritance because Student and Teacher
# inherit the common attributes and methods from the Person parent class.
# The super().__init__() function allows the child classes to use the
# constructor of the parent class to initialize the name and age attributes.
# It also demonstrates polymorphism because each child class overrides
# the introduce() method and provides its own implementation.
# By placing different objects in one list and calling introduce(),
# each object produces a different output depending on its class.
