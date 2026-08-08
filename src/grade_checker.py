# Set containing all possible grades
VALID_GRADES = {"A+", "A", "B", "C", "D", "F"}


def calculate_grade(percentage):
    """Return the grade based on percentage."""

    if percentage >= 90:
        grade = "A+"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "F"

    return grade


def is_valid_grade(grade):
    """Check whether a grade exists in the valid grades set."""

    return grade in VALID_GRADES