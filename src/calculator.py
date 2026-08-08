from src.subjects import MAX_MARKS


def calculate_total(marks):
    """Calculate total marks from the marks list."""

    total = sum(marks)

    return total


def calculate_percentage(marks):
    """Calculate percentage from five subject marks."""

    total = calculate_total(marks)

    maximum_total = len(marks) * MAX_MARKS

    percentage = (total / maximum_total) * 100

    return percentage