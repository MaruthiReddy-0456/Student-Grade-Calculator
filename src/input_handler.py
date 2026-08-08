from src.subjects import SUBJECTS, MAX_MARKS


def get_student_name():
    """Get and return the student's name as a string."""

    while True:
        name = input("Enter student name: ").strip()

        if name:
            return name

        print("Name cannot be empty.")


def get_marks():
    """Get marks for all five subjects and return them as a list."""

    marks = []

    print("\nEnter marks for the following subjects:")

    for subject in SUBJECTS:
        while True:
            mark_input = input(f"Enter marks for {subject}: ").strip()

            # String method used before conversion
            if not mark_input.isdigit():
                print("Please enter a valid number.")
                continue

            mark = int(mark_input)

            if 0 <= mark <= MAX_MARKS:
                marks.append(mark)
                break

            print("Marks must be between 0 and 100.")

    return marks