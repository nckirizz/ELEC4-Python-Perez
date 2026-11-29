# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P1 - Student Grade Calculator
# Date: November 29, 2026

PASSING_AVERAGE = 75  # global variable


def get_valid_grade(prompt):
    """Keep asking until the user enters a number from 0 to 100."""
    while True:
        try:
            grade = float(input(prompt))
            if 0 <= grade <= 100:
                return grade
            print("Invalid! Grade must be from 0 to 100.")
        except ValueError:
            print("Invalid! Please enter a number.")


def get_valid_count(prompt):
    """Keep asking until the user enters a whole number greater than 0."""
    while True:
        try:
            count = int(input(prompt))
            if count > 0:
                return count
            print("Invalid! Enter a number greater than 0.")
        except ValueError:
            print("Invalid! Please enter a whole number.")


def enter_grades():
    """Ask for the grades and return them as a list."""
    grades = []
    count = get_valid_count("How many grades? ")
    for i in range(count):
        grades.append(get_valid_grade(f"Grade {i + 1}: "))
    return grades


def compute_average(grades):
    average = sum(grades) / len(grades)  # local variable
    return average


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def get_status(grades):
    average = compute_average(grades)
    if average >= PASSING_AVERAGE:
        return "PASSED"
    return "FAILED"


def show_results(grades):
    print("\n--- RESULTS ---")
    print("Average:", round(compute_average(grades), 2))
    print("Highest:", get_highest(grades))
    print("Lowest :", get_lowest(grades))
    print("Status :", get_status(grades))


def main():
    grades = []
    while True:
        print("\n1. Enter grades")
        print("2. View results")
        print("3. Exit")
        choice = input("Choose: ")

        if choice == "1":
            grades = enter_grades()
        elif choice == "2":
            if len(grades) == 0:
                print("No grades yet. Choose 1 first.")
            else:
                show_results(grades)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")


main()

# A global variable is created outside of any function, like PASSING_AVERAGE,
# so any function can read it, and get_status() uses it to decide pass or fail.
# A local variable is created inside a function and only exists while that
# function runs, like average in compute_average(). The grades in main() and the
# grades in enter_grades() are two separate local variables, so enter_grades()
# has to return its list for main() to keep it.