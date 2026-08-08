from src.input_handler import get_student_name, get_marks
from src.student import create_student_record
from src.display import display_result


def main():
    """Run the Student Grade Calculator."""

    print("=" * 45)
    print("       STUDENT GRADE CALCULATOR")
    print("=" * 45)

    name = get_student_name()

    marks = get_marks()

    student = create_student_record(name, marks)

    display_result(student)


if __name__ == "__main__":
    main()