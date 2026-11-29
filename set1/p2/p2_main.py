# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P2 - Custom Module: student_utils
# Date: November 29, 2026

import datetime                                 # built-in module, "import module" style
import student_utils                            # my own module, "import module" style
from student_utils import get_highest, get_lowest   # "from module import name" style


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


def main():
    grades = []
    count = get_valid_count("How many grades? ")
    for i in range(count):
        grades.append(get_valid_grade(f"Grade {i + 1}: "))

    now = datetime.datetime.now()  # built-in module used for the report date and time

    print("\n===== STUDENT GRADE REPORT =====")
    print("Generated on:", now.strftime("%B %d, %Y %I:%M %p"))
    print("Average :", round(student_utils.compute_average(grades), 2))  # module.function
    print("Highest :", get_highest(grades))                              # imported name
    print("Lowest  :", get_lowest(grades))                               # imported name
    print("Status  :", student_utils.get_status(grades))                 # module.function


main()