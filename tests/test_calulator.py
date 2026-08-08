from src.calculator import calculate_total, calculate_percentage


def test_total():
    marks = [80, 90, 70, 60, 100]

    total = calculate_total(marks)

    assert total == 400


def test_percentage():
    marks = [80, 90, 70, 60, 100]

    percentage = calculate_percentage(marks)

    assert percentage == 80.0


print("Calculator tests passed.")