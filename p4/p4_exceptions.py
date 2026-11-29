# Marc Angelo F. Yapit
# IV - BSIT - A
# p4_exceptions
# November 28, 2026



def show_menu():
    print("\n===== SAFE MENU PROGRAM =====")
    print("1. Division")
    print("2. Open a File")
    print("3. Exit")


def division():
    print("\n--- Division ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        result = num1 / num2

    except ValueError:
        print("Error: Please enter valid numbers.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    else:
        print(f"Result: {result}")

    finally:
        print("Division operation finished.")


def open_file():
    print("\n--- Open a File ---")

    try:
        filename = input("Enter the file name: ")

        with open(filename, "r") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: File not found. Please check the file name.")

    except PermissionError:
        print("Error: You do not have permission to open this file.")

    else:
        print("\nFile Contents:")
        print(content)

    finally:
        print("File operation finished.")


def main():
    while True:
        show_menu()

        try:
            choice = int(input("Enter your choice (1-3): "))

            if choice == 1:
                division()

            elif choice == 2:
                open_file()

            elif choice == 3:
                print("Thank you for using the program!")
                break

            else:
                print("Invalid choice. Please select 1, 2, or 3.")

        except ValueError:
            print("Invalid input. Please enter a number.")

        finally:
            print("Returning to the menu...")


if __name__ == "__main__":
    main()
