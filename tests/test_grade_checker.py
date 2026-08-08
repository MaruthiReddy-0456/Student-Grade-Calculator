from src.grade_checker import calculate_grade, is_valid_grade


def test_a_plus():
    assert calculate_grade(95) == "A+"


def test_a():
    assert calculate_grade(85) == "A"


def test_b():
    assert calculate_grade(75) == "B"


def test_c():
    assert calculate_grade(65) == "C"


def test_d():
    assert calculate_grade(55) == "D"


def test_f():
    assert calculate_grade(40) == "F"


def test_valid_grade():
    assert is_valid_grade("A") is True


print("Grade checker tests passed.")