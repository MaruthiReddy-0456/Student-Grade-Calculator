from src.calculator import calculate_total, calculate_percentage
from src.grade_checker import calculate_grade


def create_student_record(name, marks):
    """Create and return a dictionary containing student details."""

    total = calculate_total(marks)
    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    return student