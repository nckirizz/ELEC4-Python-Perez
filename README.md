# ELEC4-Python-Perez

**Name:** Nick Irish Perez<br>
**Section:** IV-BSIT A<br>
**Course:** ELEC 4 - Python Programming<br>
**Instructor:** Carl Gustaf Patrik B. Ferrer

## Activities

### Set 1

| Activity | Description | Folder |
|---|---|---|
| P1 | Menu-driven student grade calculator that shows the average, highest, lowest, and pass/fail status. | [set1/p1](set1/p1) |
| P2 | A custom `student_utils` module with the grade functions, used by `p2_main.py`, which prints a report with the date and time. | [set1/p2](set1/p2) |
| P3 | Menu-driven record manager to add, remove, search, and display student names, with duplicate prevention. | [set1/p3](set1/p3) |
| P4 | Menu-driven program that handles bad input, division by zero, and missing files without crashing. | [set1/p4](set1/p4) |

### Set 2

| Activity | Description | Folder |
|---|---|---|
| P5 | Menu-driven student record system that saves records to `students.txt`, loads them on startup, and supports adding, displaying, searching by ID, and updating, with exception handling for bad input. | [set2/p5](set2/p5) |
| P6 | Recursion toolkit with recursive `factorial`, `fibonacci` (with the first n terms displayed), `sum_numbers`, and `search`, run from a menu. | [set2/p6](set2/p6) |
| P7 | School system with `Subject`, `Student`, and `Section` classes, including a private grade that is read and changed through validated methods. | [set2/p7](set2/p7) |
| P8 | `Person` parent class with `Student` and `Teacher` child classes that override `introduce()`, shown through a list of mixed objects. | [set2/p8](set2/p8) |

## How to run

Run each command from the repository root, except P5 (see the note below):

| Activity | Command |
|---|---|
| P1 | `python set1/p1/p1_grade_calculator.py` |
| P2 | `python set1/p2/p2_main.py` |
| P3 | `python set1/p3/p3_record_manager.py` |
| P4 | `python set1/p4/p4_exceptions.py` |
| P5 | `cd set2/p5` then `python p5_file_system.py` |
| P6 | `python set2/p6/p6_recursion.py` |
| P7 | `python set2/p7/p7_classes.py` |
| P8 | `python set2/p8/p8_inheritance.py` |

Note: P5 reads and writes `students.txt` in the folder it is run from, so run it from `set2/p5`.

## Screenshots

### P1 - Student Grade Calculator
![P1 output](set1/p1/screenshots/p1-output-1.png)
![P1 results](set1/p1/screenshots/p1-output-2.png)

### P2 - Custom Module
![P2 output](set1/p2/screenshots/p2-output.png)

### P3 - Student Record Manager
![P3 add and duplicate](set1/p3/screenshots/p3-add-duplicate.png)
![P3 search](set1/p3/screenshots/p3-search.png)
![P3 display](set1/p3/screenshots/p3-display.png)
![P3 remove](set1/p3/screenshots/p3-remove.png)

### P4 - Safe Menu Program
![P4 errors](set1/p4/screenshots/p4-output1.png)
![P4 errors continued](set1/p4/screenshots/p4-output2.png)

### P5 - Student Information File System
![P5 output 1](set2/p5/screenshots/p5-output1.png)
![P5 output 2](set2/p5/screenshots/p5-output2.png)
![P5 output 3](set2/p5/screenshots/p5-output3.png)

### P6 - Recursion Toolkit
![P6 output 1](set2/p6/screenshots/p6-output1.png)
![P6 output 2](set2/p6/screenshots/p6-output2.png)

### P7 - Classes and Objects
![P7 output](set2/p7/screenshots/p7-output.png)

### P8 - Inheritance and Polymorphism
![P8 output](set2/p8/screenshots/p8-output.png)