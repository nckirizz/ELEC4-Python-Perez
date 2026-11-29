# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P3: Student Record Manager
# Date: November 29, 2026

def clean_name(name):
    """Return the name in lowercase with extra spaces removed, so
    'Juan Cruz' and '  juan   cruz ' are treated as the same name."""
    return " ".join(name.lower().split())


def add_student(students):
    name = clean_name(input("Enter student name to add: "))
    if name == "":
        print("Name cannot be empty.")
    elif name in students:
        print(f"{name.title()} already exists. Not added.")
    else:
        students.add(name)
        print(f"{name.title()} was added.")


def remove_student(students):
    name = clean_name(input("Enter student name to remove: "))
    if name in students:
        students.remove(name)
        print(f"{name.title()} was removed.")
    else:
        print(f"{name.title()} was not found.")


def search_student(students):
    keyword = clean_name(input("Enter name to search (partial is okay): "))
    if keyword == "":
        print("Search cannot be empty.")
        return
    matches = []
    for name in sorted(students):
        if keyword in name:
            matches.append(name)
    if len(matches) == 0:
        print("No student found.")
    else:
        print(f"Found {len(matches)} student(s):")
        for name in matches:
            print(" -", name.title())


def display_students(students):
    if len(students) == 0:
        print("No students yet.")
        return
    print("\n--- STUDENT LIST ---")
    sorted_names = sorted(students)  # sorted() turns the set into an alphabetical list
    for number, name in enumerate(sorted_names, start=1):
        print(f"{number}. {name.title()}")
    print("Total students:", len(sorted_names))


def show_menu():
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add student")
    print("2. Remove student")
    print("3. Search student")
    print("4. Display all students")
    print("5. Exit")


def main():
    students = set()  # a set cannot hold duplicates
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            remove_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_students(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()

# A list keeps items in order and allows duplicates, while a set has no order and
# never keeps duplicates. I used a set for students in main() so that adding the
# same name twice is automatically ignored, and I saved every name in lowercase so
# "Juan Cruz" and "juan cruz" count as one. I used lists when I needed order: sorted()
# turns the set into an alphabetical list for display_students(), and matches in
# search_student() is a list of the names found.