from src.subjects import SUBJECTS


def display_result(student):
    """Display the student's complete result."""

    print("\n")
    print("=" * 45)
    print("           STUDENT GRADE RESULT")
    print("=" * 45)

    print(f"Student Name : {student['name']}")

    print("\nSubject Marks")
    print("-" * 45)

    for subject, mark in zip(SUBJECTS, student["marks"]):
        print(f"{subject:<20} : {mark}")

    print("-" * 45)

    print(f"Total        : {student['total']} / 500")
    print(f"Percentage   : {student['percentage']:.2f}%")
    print(f"Grade        : {student['grade']}")

    print("=" * 45)