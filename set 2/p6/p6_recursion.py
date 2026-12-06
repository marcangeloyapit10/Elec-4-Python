
# P6: Recursion Toolkit

# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Base case: If n is 0, return 0; if n is 1, return 1.
# Recursive call: Add the previous two Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to the sum of numbers from 1 to n-1.
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
# Recursive call: Search the remaining list after checking the first item.
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


# Main program
while True:
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Search in List")
    print("5. Exit")

    choice = input("Choose a function (1-5): ")

    if choice == "1":
        n = int(input("Enter a number: "))

        if n < 0:
            print("Please enter a non-negative number.")
        else:
            print("Factorial:", factorial(n))

    elif choice == "2":
        n = int(input("Enter the number of terms: "))

        if n <= 0:
            print("Please enter a positive number.")
        else:
            print("First", n, "Fibonacci terms:")
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()

            print("Nth Fibonacci number:", fibonacci(n - 1))

    elif choice == "3":
        n = int(input("Enter a number: "))

        if n < 0:
            print("Please enter a non-negative number.")
        else:
            print("Sum:", sum_numbers(n))

    elif choice == "4":
        items = input("Enter list items separated by spaces: ").split()
        target = input("Enter the value to search: ")

        result = search(items, target)

        if result:
            print(target, "was found in the list.")
        else:
            print(target, "was not found in the list.")

    elif choice == "5":
        print("Thank you for using the Recursion Toolkit!")
        break

    else:
        print("Invalid choice. Please select 1-5.")
