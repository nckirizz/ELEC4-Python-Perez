# Name: Nick Irish Perez
# Section: IV-BSIT A
# Activity: P2 - Custom Module: student_utils
# Date: November 29, 2026

PASSING_AVERAGE = 75


def compute_average(grades):
    """Return the average of the grades."""
    return sum(grades) / len(grades)


def get_highest(grades):
    """Return the highest grade."""
    return max(grades)


def get_lowest(grades):
    """Return the lowest grade."""
    return min(grades)


def get_status(grades):
    """Return 'PASSED' or 'FAILED' based on the average."""
    if compute_average(grades) >= PASSING_AVERAGE:
        return "PASSED"
    return "FAILED"


# This block only runs when this file is run directly (python student_utils.py).
# It does NOT run when another file imports student_utils.
if __name__ == "__main__":
    sample = [80, 90, 70]
    print("Testing student_utils with", sample)
    print("Average:", compute_average(sample))
    print("Highest:", get_highest(sample))
    print("Lowest :", get_lowest(sample))
    print("Status :", get_status(sample))