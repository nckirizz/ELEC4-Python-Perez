# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 5, 2026


class Person:
    """Parent class: the common attributes and method."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name}. I am {self.age} years old.")


class Student(Person):
    """Child class: a Person who also has a student ID and a course."""

    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)   # let Person set the name and age
        self.student_id = student_id
        self.course = course

    def introduce(self):   # overrides Person.introduce()
        print(f"Hello! I'm {self.name}, {self.age}, a student "
              f"taking {self.course} (ID: {self.student_id}).")


class Teacher(Person):
    """Child class: a Person who also has an employee ID and a subject."""

    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)   # let Person set the name and age
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self):   # overrides Person.introduce()
        print(f"Good day, class. I am Teacher {self.name}, {self.age}. "
              f"I teach {self.subject} (Employee ID: {self.employee_id}).")


def main():
    # one list that holds objects of different classes
    people = [
        Person("Mark Villanueva", 40),
        Student("Elena Torres", 19, "2025-201", "BS Biology"),
        Student("Miguel Ramos", 20, "2025-202", "BS Accountancy"),
        Teacher("Grace Aquino", 38, "T-1001", "Mathematics"),
        Teacher("Roberto Lim", 45, "T-1002", "Physical Education"),
    ]

    print("===== INTRODUCTIONS =====")
    for person in people:
        person.introduce()   # same method name, different output for each class


if __name__ == "__main__":
    main()

# Inheritance is shown by Student and Teacher, which are child classes of Person: they
# reuse the name and age from Person by calling super().__init__(), then add their own
# attributes. Polymorphism is shown in main(), where one list holds Person, Student,
# and Teacher objects, and the same call person.introduce() gives a different output for
# each one. This works because Student and Teacher override introduce(), so Python runs
# the version that belongs to each object's own class.