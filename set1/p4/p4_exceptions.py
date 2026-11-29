# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P4 - Safe Menu Program
# Date: November 29, 2026

def divide_numbers():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        result = num1 / num2
    except ValueError:
        print("Error: please enter numbers only.")
    except ZeroDivisionError:
        print("Error: you cannot divide by zero.")
    else:
        print(f"{num1:g} / {num2:g} = {result:g}")
    finally:
        print("(Division attempt finished.)")


def open_file():
    filename = input("Enter the file name: ")
    try:
        with open(filename, "r") as file:
            contents = file.read()
    except FileNotFoundError:
        print(f"Error: the file '{filename}' was not found.")
    except UnicodeDecodeError:
        print("Error: that file is not a readable text file.")
    except OSError:
        print("Error: the file could not be opened.")
    else:
        print(f"\n--- Contents of {filename} ---")
        print(contents)
        print("--- End of file ---")
    finally:
        print("(File attempt finished.)")


def show_menu():
    print("\n===== SAFE MENU PROGRAM =====")
    print("1. Divide two numbers")
    print("2. Open a file")
    print("3. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose (1-3): ").strip()
        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()