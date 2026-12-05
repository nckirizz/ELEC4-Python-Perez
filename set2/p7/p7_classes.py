# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026


class Subject:
    """A subject taken in a section."""

    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_info(self):
        print(f"  {self.code} - {self.title}")


class Student:
    """A student with a private grade."""

    passing_grade = 75  # class variable: shared by all students

    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0          # private attribute (two underscores)
        self.set_grade(grade)     # use the setter so the grade is checked

    # --- methods for the private grade ---
    def get_grade(self):
        """Read the private grade."""
        return self.__grade

    def set_grade(self, new_grade):
        """Change the private grade. Rejects anything that is not a number from 0 to 100."""
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print(f"  Invalid grade '{new_grade}' for {self.name}. Grade not changed.")
        return False

    # --- other methods ---
    def get_status(self):
        if self.__grade >= Student.passing_grade:
            return "PASSED"
        return "FAILED"

    def update_info(self, name=None, course=None):
        """Update the name and/or course. Only the values that are given are changed."""
        if name is not None:
            self.name = name
        if course is not None:
            self.course = course

    def display_info(self):
        print(f"  {self.student_id} | {self.name} | {self.course} | "
              f"Grade: {self.__grade} | {self.get_status()}")


class Section:
    """A section that holds many Student objects and many Subject objects."""

    def __init__(self, name):
        self.name = name
        self.students = []   # list of Student objects
        self.subjects = []   # list of Subject objects

    def add_student(self, student):
        self.students.append(student)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def get_average(self):
        """Average of all the students' grades in this section."""
        if len(self.students) == 0:
            return 0
        total = 0
        for student in self.students:
            total += student.get_grade()
        return total / len(self.students)

    def display_section(self):
        print(f"\n===== SECTION {self.name} =====")
        print("Subjects:")
        for subject in self.subjects:
            subject.display_info()
        print("Students:")
        for student in self.students:
            student.display_info()
        print(f"Total students: {len(self.students)}")
        print(f"Section average: {self.get_average():.2f}")


def main():
    # 1. Create the objects
    section = Section("BSED 2B")
    section.add_subject(Subject("MATH 101", "College Algebra"))
    section.add_subject(Subject("HIST 102", "Philippine History"))

    student1 = Student("2025-101", "Carlo Mendoza", "BSED", 85.5)
    student2 = Student("2025-102", "Rafael Dizon", "BSED", 94)
    student3 = Student("2025-103", "Bianca Lopez", "BSED", 68)
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # 2. Display everything before any changes
    print("BEFORE UPDATE")
    section.display_section()

    # 3. Update one student
    print("\n--- Updating Bianca Lopez ---")
    student3.update_info(name="Bianca Marie Lopez", course="BSED 2B")
    student3.set_grade(77.5)   # valid grade: accepted
    student3.set_grade(150)     # invalid grade: rejected
    student3.set_grade("abc")   # invalid grade: rejected
    print("Bianca's grade is now:", student3.get_grade())

    # 4. Show that the grade is really private
    print("\n--- Trying to read the private grade directly ---")
    try:
        print(student1.__grade)
    except AttributeError:
        print("  Error: __grade is private. Use get_grade() instead.")
    print("  Using get_grade():", student1.get_grade())

    # 5. Display everything again
    print("\nAFTER UPDATE")
    section.display_section()


if __name__ == "__main__":
    main()