# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P5 - Student Information File System
# Date: December 5, 2026

FILENAME = "students.txt"  # each line: ID|Full Name|Course/Section|Average


def load_students():
    """Read students.txt and return a list of student records.
    If the file does not exist yet, return an empty list."""
    students = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) != 4:
                    continue  # skip blank or damaged lines
                try:
                    average = float(parts[3])
                except ValueError:
                    continue  # skip a line with a bad average
                students.append({
                    "id": parts[0],
                    "name": parts[1],
                    "course": parts[2],
                    "average": average,
                })
    except FileNotFoundError:
        print(f"{FILENAME} not found. Starting with an empty list.")
    return students


def student_to_line(student):
    """Turn one student record into one line of text for the file."""
    return f"{student['id']}|{student['name']}|{student['course']}|{student['average']:.2f}\n"


def save_all(students):
    """Write ALL students to the file (overwrites the old content)."""
    with open(FILENAME, "w") as file:
        for student in students:
            file.write(student_to_line(student))


def get_text(prompt):
    """Keep asking until the user types something (no empty input, no | symbol)."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Invalid! This cannot be empty.")
        elif "|" in text:
            print("Invalid! The | symbol is not allowed.")
        else:
            return text


def get_valid_average(prompt):
    """Keep asking until the user types a number from 0 to 100."""
    while True:
        try:
            average = float(input(prompt))
            if 0 <= average <= 100:
                return average
            print("Invalid! Average must be from 0 to 100.")
        except ValueError:
            print("Invalid! Please enter a number.")


def find_student(students, student_id):
    """Return the student with this ID, or None if not found."""
    for student in students:
        if student["id"].lower() == student_id.lower():
            return student
    return None


def add_student(students):
    student_id = get_text("Student ID: ")
    if find_student(students, student_id) is not None:
        print("That ID already exists. Not added.")
        return
    name = get_text("Full name: ")
    course = get_text("Course/Section: ")
    average = get_valid_average("General average (0-100): ")

    student = {"id": student_id, "name": name, "course": course, "average": average}
    students.append(student)

    with open(FILENAME, "a") as file:  # "a" adds the new line at the end of the file
        file.write(student_to_line(student))
    print(f"{name} was saved to {FILENAME}.")


def display_students(students):
    if len(students) == 0:
        print("No records yet.")
        return
    print("\n--- STUDENT RECORDS ---")
    print(f"{'ID':<12}{'Name':<22}{'Course/Section':<16}{'Average':>7}")
    for student in students:
        print(f"{student['id']:<12}{student['name']:<22}{student['course']:<16}{student['average']:>7.2f}")
    print("Total students:", len(students))


def search_student(students):
    student_id = get_text("Enter the student ID to search: ")
    student = find_student(students, student_id)
    if student is None:
        print("Student not found.")
    else:
        print("\nStudent found:")
        print("ID            :", student["id"])
        print("Name          :", student["name"])
        print("Course/Section:", student["course"])
        print("Average       :", f"{student['average']:.2f}")


def update_student(students):
    student_id = get_text("Enter the ID of the student to update: ")
    student = find_student(students, student_id)
    if student is None:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")

    name = input(f"New name [{student['name']}]: ").strip()
    if name != "":
        if "|" in name:
            print("The | symbol is not allowed. Name not changed.")
        else:
            student["name"] = name

    course = input(f"New course/section [{student['course']}]: ").strip()
    if course != "":
        if "|" in course:
            print("The | symbol is not allowed. Course not changed.")
        else:
            student["course"] = course

    while True:
        text = input(f"New average [{student['average']:.2f}]: ").strip()
        if text == "":
            break
        try:
            average = float(text)
            if 0 <= average <= 100:
                student["average"] = average
                break
            print("Invalid! Average must be from 0 to 100.")
        except ValueError:
            print("Invalid! Please enter a number.")

    save_all(students)
    print("Record updated and saved.")


def show_menu():
    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search by ID")
    print("4. Update student")
    print("5. Exit")


def main():
    students = load_students()
    print(f"Loaded {len(students)} record(s).")
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()