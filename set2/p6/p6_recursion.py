# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026


# factorial(n)
# Base case: n == 0, return 1 (the factorial of 0 is 1).
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# fibonacci(n)  (1st term = 0, 2nd term = 1, 3rd term = 1, 4th term = 2, ...)
# Base cases: n == 1 returns 0, and n == 2 returns 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# sum_numbers(n)
# Base case: n == 0, return 0 (nothing left to add).
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# search(items, target)
# Base cases: if the list is empty, return False (not found);
#             if the first item equals the target, return True (found).
# Recursive call: search(items[1:], target) - search the rest of the list.
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# ---------- Helper functions (not recursive, so a loop is allowed here) ----------

def show_fibonacci_terms(n):
    """Print the first n terms of the Fibonacci sequence."""
    terms = []
    for i in range(1, n + 1):
        terms.append(str(fibonacci(i)))
    print("First", n, "term(s):", ", ".join(terms))


def get_valid_int(prompt, minimum, maximum):
    """Keep asking until the user enters a whole number from minimum to maximum."""
    while True:
        try:
            number = int(input(prompt))
            if minimum <= number <= maximum:
                return number
            print(f"Invalid! Enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Invalid! Please enter a whole number.")


def get_number_list(prompt):
    """Keep asking until the user enters whole numbers separated by spaces."""
    while True:
        try:
            items = [int(part) for part in input(prompt).split()]
            if len(items) > 0:
                return items
            print("Invalid! Enter at least one number.")
        except ValueError:
            print("Invalid! Use whole numbers separated by spaces.")


def show_menu():
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of numbers from 1 to n")
    print("4. Search a list")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            n = get_valid_int("Enter n (0 to 900): ", 0, 900)
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            n = get_valid_int("Enter n (1 to 30): ", 1, 30)
            show_fibonacci_terms(n)
            print(f"Fibonacci term {n} = {fibonacci(n)}")
        elif choice == "3":
            n = get_valid_int("Enter n (1 to 900): ", 1, 900)
            print(f"Sum of 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            items = get_number_list("Enter numbers separated by spaces: ")
            target = get_valid_int("Enter the number to search for: ", -10**9, 10**9)
            if search(items, target):
                print(f"{target} is in the list. (True)")
            else:
                print(f"{target} is not in the list. (False)")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()